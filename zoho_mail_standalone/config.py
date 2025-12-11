import os
from pathlib import Path

from dotenv import load_dotenv


BASE_PATH = Path(__file__).resolve().parent

_ENV_PATHS = [
    BASE_PATH / ".env",
    BASE_PATH.parent / ".env",
]

for env_path in _ENV_PATHS:
    if env_path.exists():
        load_dotenv(env_path, override=True)


FROM_EMAIL_ADDR = os.getenv("ZOHO_FROM_EMAIL", "").strip()
REPLY_TO_ADDR = os.getenv("ZOHO_REPLY_TO", "").strip()
REDIRECT_URL = os.getenv("ZOHO_REDIRECT_URL", "http://127.0.0.1:5000/callback/")
CLIENT_ID = os.getenv("ZOHO_CLIENT_ID", "").strip()
CLIENT_SECRET = os.getenv("ZOHO_CLIENT_SECRET", "").strip()
BASE_OAUTH_API_URL = os.getenv("ZOHO_BASE_OAUTH_API_URL", "https://accounts.zoho.eu/").rstrip("/") + "/"
BASE_MAIL_API_URL = os.getenv("ZOHO_BASE_MAIL_API_URL", "https://mail.zoho.eu/api/").rstrip("/") + "/"

ZOHO_SCOPES = [
    "ZohoMail.messages.CREATE",
    "ZohoMail.accounts.READ",
]

TOKEN_STORE_PATH = Path(os.getenv("ZOHO_TOKEN_STORE", BASE_PATH / "zoho_tokens.json"))
LOG_PATH = Path(os.getenv("ZOHO_LOG_PATH", BASE_PATH / "zoho.log"))
