from pathlib import Path
import mimetypes
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple, Union

import requests

import config
from auth import ZOHO_DATA, get_account_id, zoho_mail_request
from exceptions import ZohoAuthError
from logging_utils import log_error, log_info, log_warning


PathLike = Union[str, Path]
AttachmentRef = Dict[str, str]


def upload_attachments(
    file_paths: Iterable[PathLike],
    *,
    inline: bool = False,
) -> List[AttachmentRef]:
    """Upload attachments to Zoho's file store and return references for sending."""
    paths: List[Path] = [Path(path) for path in file_paths]
    if not paths:
        return []

    missing = [str(path) for path in paths if not path.is_file()]
    if missing:
        raise FileNotFoundError(f"Attachment(s) missing: {', '.join(missing)}")

    if not ZOHO_DATA.get("account_id"):
        get_account_id()

    params = {
        "uploadType": "multipart",
        "isInline": "true" if inline else "false",
    }
    handles = []
    files_payload = []
    for path in paths:
        handle = path.open("rb")
        handles.append(handle)
        mime_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        files_payload.append(("attach", (path.name, handle, mime_type)))

    resp: Optional[requests.Response] = None
    try:
        resp = zoho_mail_request(
            "POST",
            f"accounts/{ZOHO_DATA['account_id']}/messages/attachments",
            params=params,
            files=files_payload,
        )
        payload = resp.json()
    finally:
        for handle in handles:
            handle.close()

    attachment_data: Sequence[Dict[str, Any]]
    raw_data = payload.get("data") if isinstance(payload, dict) else None
    if isinstance(raw_data, dict):
        attachment_data = [raw_data]
    elif isinstance(raw_data, list):
        attachment_data = raw_data
    else:
        attachment_data = []

    references: List[AttachmentRef] = []
    for item in attachment_data:
        store_name = (item or {}).get("storeName")
        attachment_name = (item or {}).get("attachmentName")
        attachment_path = (item or {}).get("attachmentPath")
        if store_name and attachment_name and attachment_path:
            references.append(
                {
                    "storeName": store_name,
                    "attachmentName": attachment_name,
                    "attachmentPath": attachment_path,
                }
            )

    if len(references) != len(paths):
        log_warning(
            f"Attachment upload returned {len(references)} references for {len(paths)} files."
        )
    return references


def send_mail(
    body: str,
    email_address: str,
    subject: str,
    *,
    from_address: Optional[str] = None,
    reply_to: Optional[str] = None,
    attachments: Optional[Sequence[AttachmentRef]] = None,
    cc_addresses: Optional[Union[str, Sequence[str]]] = None,
) -> Dict[str, Any]:
    """Send an HTML email via Zoho."""
    email_address = (email_address or "").strip()
    if not email_address:
        raise ValueError("recipient email address is required")

    from_addr = (from_address or config.FROM_EMAIL_ADDR).strip()
    if not from_addr:
        raise ValueError("from address is required; set ZOHO_FROM_EMAIL or pass from_address")

    if not ZOHO_DATA.get("account_id"):
        get_account_id()

    path = f"accounts/{ZOHO_DATA['account_id']}/messages"
    payload: Dict[str, Any] = {
        "fromAddress": from_addr,
        "toAddress": email_address,
        "subject": subject,
        "content": body,
    }
    if attachments:
        payload["attachments"] = [dict(item) for item in attachments]
    if reply_to:
        payload["replyToAddress"] = reply_to
    if cc_addresses:
        if isinstance(cc_addresses, str):
            payload["ccAddress"] = cc_addresses
        else:
            payload["ccAddress"] = ", ".join(cc_addresses)

    resp: Optional[requests.Response] = None
    try:
        resp = zoho_mail_request("POST", path, json=payload)
    except requests.HTTPError as error:
        resp = error.response or resp
        status = resp.status_code if resp is not None else None
        if status in (401, 403):
            raise ZohoAuthError("Zoho authorization failed while sending email.")
        log_error(f"Zoho send mail HTTP error: {error}")
        if resp is not None and resp.content:
            log_error(f"Zoho response payload: {resp.text}")
        raise
    except requests.RequestException as error:
        log_error(f"Zoho send mail request error: {error}")
        raise

    log_info(f"Sent email via Zoho to {email_address} with subject '{subject}'")
    return resp.json() if resp and resp.content else {}


def send_mail_with_files(
    *,
    body: str,
    subject: str,
    to_address: str,
    attachment_paths: Optional[Iterable[PathLike]] = None,
    from_address: Optional[str] = None,
    reply_to: Optional[str] = None,
    cc_addresses: Optional[Union[str, Sequence[str]]] = None,
    inline_attachments: bool = False,
) -> Tuple[Dict[str, Any], Optional[List[AttachmentRef]]]:
    """Helper that uploads attachments and sends the email in one call."""
    references: Optional[List[AttachmentRef]] = None
    if attachment_paths:
        references = upload_attachments(attachment_paths, inline=inline_attachments)
    response = send_mail(
        body,
        to_address,
        subject,
        from_address=from_address,
        reply_to=reply_to,
        attachments=references,
        cc_addresses=cc_addresses,
    )
    return response, references
