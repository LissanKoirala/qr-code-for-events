import argparse
from pathlib import Path
from typing import Optional, Sequence

import requests

import config
from auth import exchange_authorization_code, get_account_id, load_tokens_from_store, req_zoho
from exceptions import ZohoAuthError
from logging_utils import log_error, log_info
from mail_service import send_mail_with_files


def _load_body(body_text: Optional[str], body_file: Optional[Path]) -> str:
    if body_file:
        try:
            return body_file.read_text(encoding="utf-8").strip()
        except OSError as error:
            raise SystemExit(f"Unable to read body file {body_file}: {error}") from error
    if body_text:
        return body_text
    return "<p>Hello from Zoho Mail.</p>"


def _handle_auth_url(_: argparse.Namespace) -> None:
    if not config.CLIENT_ID or not config.CLIENT_SECRET:
        raise SystemExit("Set ZOHO_CLIENT_ID and ZOHO_CLIENT_SECRET in .env before requesting the auth URL.")
    url = req_zoho()
    print(url)


def _handle_exchange(args: argparse.Namespace) -> None:
    if not args.code:
        raise SystemExit("--code is required to exchange the authorization grant.")
    exchange_authorization_code(args.code, args.state)
    get_account_id(force_refresh=True)
    log_info("Tokens saved. Ready to send mail.")


def _handle_send(args: argparse.Namespace) -> None:
    body = _load_body(args.body, args.body_file)
    cc_addresses: Optional[Sequence[str]] = args.cc
    response, attachments = send_mail_with_files(
        body=body,
        subject=args.subject,
        to_address=args.to,
        attachment_paths=args.attachments,
        from_address=args.from_addr,
        reply_to=args.reply_to,
        cc_addresses=cc_addresses,
        inline_attachments=args.inline_attachments,
    )
    if attachments:
        log_info(f"Uploaded {len(attachments)} attachment(s).")
    log_info(f"Zoho send response: {response}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Standalone Zoho Mail sender.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    auth_url = subparsers.add_parser("auth-url", help="Print the Zoho OAuth consent URL.")
    auth_url.set_defaults(func=_handle_auth_url)

    exchange = subparsers.add_parser("exchange", help="Exchange an auth code for tokens and store them.")
    exchange.add_argument("--code", required=True, help="Authorization code returned by Zoho.")
    exchange.add_argument("--state", help="Optional state param returned by Zoho.")
    exchange.set_defaults(func=_handle_exchange)

    send = subparsers.add_parser("send", help="Send a single email via Zoho.")
    send.add_argument("--to", required=True, help="Recipient email address.")
    send.add_argument("--subject", required=True, help="Email subject line.")
    send.add_argument("--body", help="HTML body string.")
    send.add_argument("--body-file", type=Path, help="Path to an HTML body template.")
    send.add_argument("--attachments", nargs="+", type=Path, help="Attachment file paths.")
    send.add_argument("--inline-attachments", action="store_true", help="Mark attachments as inline.")
    send.add_argument("--reply-to", help="Optional reply-to address.")
    send.add_argument("--cc", nargs="+", help="CC addresses.")
    send.add_argument("--from-addr", help="Override the from address (defaults to ZOHO_FROM_EMAIL).")
    send.set_defaults(func=_handle_send)
    return parser


def main() -> None:
    load_tokens_from_store()
    parser = build_parser()
    args = parser.parse_args()

    try:
        args.func(args)
    except ZohoAuthError as error:
        log_error(f"Zoho auth error: {error}")
        raise SystemExit(1)
    except requests.HTTPError as error:
        log_error(f"HTTP error: {error}")
        raise SystemExit(1)
    except Exception as error:
        log_error(f"Unexpected error: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
