import json
import time
from datetime import datetime, timezone
from typing import Any, Dict, Optional

import requests

import config
from exceptions import ZohoAuthError
from logging_utils import log_error, log_info, log_warning


ZOHO_DATA: Dict[str, Any] = {
    "access_token": "",
    "refresh_token": "",
    "api_domain": "https://www.zohoapis.eu",
    "token_type": "Bearer",
    "expires_in": 3600,
    "expires_at": 0,
    "account_id": "",
}


def _require_client_config() -> None:
    if not config.CLIENT_ID or not config.CLIENT_SECRET:
        raise ZohoAuthError("Zoho client id/secret missing; set ZOHO_CLIENT_ID and ZOHO_CLIENT_SECRET.")


def load_tokens_from_store() -> None:
    if not config.TOKEN_STORE_PATH.exists():
        log_info("No existing Zoho token store found; starting fresh.")
        return
    try:
        stored = json.loads(config.TOKEN_STORE_PATH.read_text())
    except Exception as error:
        log_warning(f"Unable to read Zoho token store: {error}")
        return

    for key in ("access_token", "refresh_token", "api_domain", "token_type", "expires_in", "expires_at", "account_id"):
        if key in stored:
            ZOHO_DATA[key] = stored[key]

    log_info("Loaded Zoho tokens from disk store.")


def save_tokens_to_store() -> None:
    snapshot = {
        key: ZOHO_DATA.get(key)
        for key in ("access_token", "refresh_token", "api_domain", "token_type", "expires_in", "expires_at", "account_id")
    }
    try:
        config.TOKEN_STORE_PATH.parent.mkdir(parents=True, exist_ok=True)
        config.TOKEN_STORE_PATH.write_text(json.dumps(snapshot, indent=2))
    except Exception as error:
        log_warning(f"Unable to persist Zoho tokens: {error}")
    else:
        log_info("Persisted Zoho tokens to disk.")


def update_tokens(data: Dict[str, Any]) -> None:
    if "access_token" in data:
        ZOHO_DATA["access_token"] = data["access_token"]
    if "refresh_token" in data and data["refresh_token"]:
        ZOHO_DATA["refresh_token"] = data["refresh_token"]
    if "api_domain" in data:
        ZOHO_DATA["api_domain"] = data["api_domain"]
    if "token_type" in data:
        ZOHO_DATA["token_type"] = data["token_type"]
    if "expires_in" in data:
        try:
            expires_in = int(data["expires_in"])
        except (TypeError, ValueError):
            expires_in = 3600
        ZOHO_DATA["expires_in"] = expires_in
        ZOHO_DATA["expires_at"] = time.time() + max(60, expires_in)

    save_tokens_to_store()
    expires_at_value = ZOHO_DATA.get("expires_at")
    if expires_at_value:
        expires_dt = datetime.fromtimestamp(expires_at_value, tz=timezone.utc)
        log_info(f"Zoho tokens updated; next refresh at {expires_dt.isoformat()}")


def refresh_access_token() -> None:
    refresh_token = ZOHO_DATA.get("refresh_token")
    if not refresh_token:
        raise ZohoAuthError("No refresh token available; re-authorisation required.")

    _require_client_config()

    token_url = f"{config.BASE_OAUTH_API_URL}oauth/v2/token"
    payload = {
        "refresh_token": refresh_token,
        "grant_type": "refresh_token",
        "client_id": config.CLIENT_ID,
        "client_secret": config.CLIENT_SECRET,
    }

    log_info("Requesting new Zoho access token using refresh token.")
    response = requests.post(token_url, data=payload, timeout=15)
    if response.status_code == 401:
        log_error("Zoho refresh token rejected with 401 response.")
        raise ZohoAuthError("Refresh token rejected by Zoho.")
    response.raise_for_status()

    data = response.json()
    access_token = data.get("access_token")
    if not access_token:
        error_hint = data.get("error_description") or data.get("error") or "missing access token"
        log_error(f"Zoho refresh response missing access token. Raw payload: {response.text}")
        raise ZohoAuthError(f"Zoho refresh failed: {error_hint}")

    update_tokens(data)


def seconds_until_refresh() -> int:
    expires_at = ZOHO_DATA.get("expires_at") or 0
    if not expires_at:
        return 0
    refresh_at = expires_at - 300
    delta = int(refresh_at - time.time())
    return max(0, delta)


def ensure_authenticated() -> None:
    """Refresh the access token if it is missing or close to expiring."""
    if seconds_until_refresh() <= 0:
        log_info("Zoho access token nearing expiry; attempting refresh.")
        refresh_access_token()


def _authorized_headers(headers: Optional[Dict[str, str]] = None) -> Dict[str, str]:
    merged = {
        "Authorization": f"Zoho-oauthtoken {ZOHO_DATA['access_token']}"
    }
    if headers:
        merged.update(headers)
    return merged


def zoho_mail_request(
    method: str,
    path: str,
    *,
    json: Optional[Dict[str, Any]] = None,
    params: Optional[Dict[str, Any]] = None,
    headers: Optional[Dict[str, str]] = None,
    data: Optional[Dict[str, Any]] = None,
    files: Optional[Dict[str, Any]] = None,
    timeout: int = 15,
) -> requests.Response:
    ensure_authenticated()

    url = f"{config.BASE_MAIL_API_URL.rstrip('/')}/{path.lstrip('/')}"
    merged_headers = _authorized_headers(headers)

    resp = requests.request(
        method,
        url,
        json=json,
        data=data,
        params=params,
        headers=merged_headers,
        files=files,
        timeout=timeout,
    )

    if resp.status_code in (401, 403):
        log_warning(f"Zoho returned {resp.status_code} for {path}; refreshing token and retrying once.")
        refresh_access_token()
        merged_headers = _authorized_headers(headers)
        resp = requests.request(
            method,
            url,
            json=json,
            data=data,
            params=params,
            headers=merged_headers,
            files=files,
            timeout=timeout,
        )

    try:
        resp.raise_for_status()
    except requests.HTTPError as error:
        detail = (resp.text or "").strip()
        if detail:
            raise requests.HTTPError(f"{error}. Response body: {detail}", response=resp) from error
        raise
    return resp


def req_zoho() -> str:
    url = (
        f"{config.BASE_OAUTH_API_URL}oauth/v2/auth?"
        f"scope={','.join(config.ZOHO_SCOPES)}&"
        f"client_id={config.CLIENT_ID}&"
        "response_type=code&"
        "access_type=offline&"
        "prompt=consent&"
        f"redirect_uri={config.REDIRECT_URL}"
    )
    log_info(f"Generated Zoho authorization URL: {url}")
    return url


def exchange_authorization_code(code: str, state: Optional[str]) -> None:
    _require_client_config()
    url = f"{config.BASE_OAUTH_API_URL}oauth/v2/token"
    data = {
        "code": code,
        "client_id": config.CLIENT_ID,
        "client_secret": config.CLIENT_SECRET,
        "redirect_uri": config.REDIRECT_URL,
        "scope": ",".join(config.ZOHO_SCOPES),
        "grant_type": "authorization_code",
        "state": state,
    }
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    response = requests.post(url, data=data, headers=headers, timeout=15)
    response.raise_for_status()
    payload = response.json()
    if "access_token" not in payload:
        raise ZohoAuthError("Authorization response missing access token")
    update_tokens(payload)


def get_account_id(force_refresh: bool = False) -> str:
    """Return the cached Zoho Mail account id, refreshing from the API if required."""
    account_id = (ZOHO_DATA.get("account_id") or "").strip()
    if account_id and not force_refresh:
        return account_id

    resp = zoho_mail_request("GET", "accounts")
    data = resp.json()
    try:
        account_id = data["data"][0]["accountId"]
    except (KeyError, IndexError, TypeError) as error:
        raise ZohoAuthError("Zoho account response missing accountId") from error

    ZOHO_DATA["account_id"] = account_id
    save_tokens_to_store()
    log_info(f"Retrieved Zoho account id {account_id}")
    return account_id
