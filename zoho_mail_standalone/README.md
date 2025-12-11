# Zoho Mail standalone

This folder is a self-contained copy of the Zoho Mail sending code from this project. It handles OAuth, token refresh, attachment upload, and sending HTML emails with a minimal CLI so you can reuse it elsewhere.

## Setup
1) Copy `.env.example` to `.env` and set `ZOHO_CLIENT_ID`, `ZOHO_CLIENT_SECRET`, and `ZOHO_FROM_EMAIL`. Adjust the region URLs if you are not on `*.eu`.
2) Create a virtual env and install deps: `python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`.
3) Get the consent URL: `python cli.py auth-url`. Open it, approve access, and grab the `code` query param from the redirect.
4) Exchange the code for tokens (saved to `zoho_tokens.json`): `python cli.py exchange --code YOUR_CODE_HERE [--state STATE]`.
5) Send an email: `python cli.py send --to you@example.com --subject "Hello" --body "<p>Hi!</p>" [--body-file email.html] [--attachments file1.pdf file2.png] [--reply-to reply@example.com] [--cc cc1@example.com cc2@example.com] [--from-addr from@example.com]`.

## Notes
- Tokens are stored in `zoho_tokens.json` inside this folder. Keep it safe.
- Logging goes to `zoho.log` plus stdout; override with `ZOHO_LOG_PATH`.
- The default scopes only cover sending mail and reading the account id. If you add scopes, also update the consent URL and token exchange.
- No Google Sheets or calendar dependencies are included; this is purely the mail/auth flow.
