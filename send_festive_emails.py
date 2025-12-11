"""
Send festive Christmas-themed emails via Zoho Mail with QR code links
"""
import json
import os
import sys
import time
from pathlib import Path
from typing import Dict, Tuple, List, Any

# Add zoho_mail_standalone to path
sys.path.insert(0, str(Path(__file__).parent / 'zoho_mail_standalone'))

# Import and load tokens the same way the CLI does
from auth import load_tokens_from_store
from mail_service import send_mail_with_files

# Load tokens immediately
load_tokens_from_store()

# Configuration
PARTICIPANTS_DB = "participants_db.json"
FLASK_SERVER_URL = "https://kcl.lissan.dev"  # Update with your server URL
EVENT_NAME = "Christmas Social - KCL Physics Societies"
EVENT_DATE = "Friday 12th December 2025"
EVENT_TIME = "6:15 - 9:30 PM"
EVENT_LOCATION = "MB2.2 (Macadam Building), King's College London"
CONTACT_EMAIL = "kclspacesociety@outlook.com"


def build_email_content(name: str, qr_code_url: str) -> Tuple[str, str]:
    """Build festive Christmas email content with QR code"""
    recipient_name = name.split(' ')[0] if name else 'there'
    
    # Christmas color scheme: Dark navy/forest green background, festive reds and greens
    subject = f"🎄 Comfirmed Registration: {EVENT_NAME}"
    
    body = f"""
    <html>
      <body style="margin:0;padding:0;background:linear-gradient(180deg,#072f1f 0%,#7c0b0b 100%);font-family:'IBM Plex Sans','Helvetica Neue',Arial,sans-serif;color:#fff7ee;">
        <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background-color:#0a1f2e;padding:32px 0;">
          <tr>
            <td align="center" style="padding:0 16px;">
              <table role="presentation" width="640" cellspacing="0" cellpadding="0" style="width:640px;max-width:640px;background-color:#173626;border-radius:20px;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,0.45);">
                <!-- Header with gradient -->
                <tr>
                  <td style="background:linear-gradient(130deg,#0f2438 0%,#c41e3a 50%,#228b22 100%);padding:32px 32px 28px;">
                    <table role="presentation" width="100%" cellspacing="0" cellpadding="0">
                      <tr>
                        <td align="center">
                          <h1 style="margin:0 0 12px;font-size:48px;line-height:1.25;font-weight:700;color:#ffffff;letter-spacing:-0.01em;">🎄 Merry Christmas!</h1>
                          <p style="margin:0;font-size:24px;color:#ffffff;">You're invited to the <strong>{EVENT_NAME}</strong></p>
                        </td>
                      </tr>
                    </table>
                  </td>
                </tr>
                <!-- Main content -->
                <tr>
                  <td style="padding:32px 36px 12px;">
                    <p style="margin:0 0 20px;font-size:26px;font-weight:600;color:#ffffff;">Hi {recipient_name},</p>
                    <p style="margin:0 0 22px;font-size:21px;line-height:1.75;color:#e5e5f1;">We're thrilled to have you on board for our festive <strong>{EVENT_NAME}</strong>!</p>
                    
                    <!-- Event Details Box -->
                    <table role="presentation" width="100%" cellspacing="0" cellpadding="20" style="margin:28px 0;border-left:4px solid #c41e3a;background-color:#133c55;">
                      <tr>
                        <td>
                          <p style="margin:0 0 12px;font-size:18px;color:#7cffea;"><strong>📅 Date & Time:</strong></p>
                          <p style="margin:0 0 20px;font-size:18px;line-height:1.8;color:#f5f5ff;">{EVENT_DATE}, {EVENT_TIME}</p>
                          
                          <p style="margin:0 0 12px;font-size:18px;color:#7cffea;"><strong>📍 Location:</strong></p>
                          <p style="margin:0 0 20px;font-size:18px;line-height:1.8;color:#f5f5ff;">{EVENT_LOCATION}</p>
                          
                          <p style="margin:0;font-size:18px;line-height:1.8;color:#f5f5ff;">Please wear your Christmas jumper!</p>
                        </td>
                      </tr>
                    </table>

                    <p style="margin:0 0 22px;font-size:21px;line-height:1.75;color:#e5e5f1;">Your unique <strong>QR code</strong> is ready below. You'll need to present this at the door for check-in:</p>
                    
                    <!-- QR Code Section -->
                    <table role="presentation" cellspacing="0" cellpadding="0" style="margin:28px 0 26px;width:100%;">
                      <tr>
                        <td align="center">
                          <img src="{qr_code_url}" alt="Your QR Code for {EVENT_NAME}" style="max-width:300px;height:auto;border-radius:12px;box-shadow:0 8px 16px rgba(0,0,0,0.3);" />
                        </td>
                      </tr>
                    </table>

                    <p style="margin:0 0 20px;font-size:18px;line-height:1.75;color:#e5e5f1;">Can't display the image? <a href="{qr_code_url}" style="color:#7cffea;text-decoration:none;font-weight:600;">Click here to view your QR code</a></p>


                    <p style="margin:0 0 20px;font-size:19px;line-height:1.75;color:#f5f5ff;">Have any questions? Drop us a text on our socials!</p>
                    
                    <p style="margin:0 0 24px;font-size:19px;line-height:1.75;color:#e5e5f1;">We can't wait to see you and celebrate together!</p>
                    <p style="margin:0 0 24px;font-size:19px;line-height:1.75;color:#e5e5f1;">Happy Holidays! 🎄✨🎅</p>
                  </td>
                </tr>
                <!-- Footer -->
                <tr>
                  <td style="padding:20px 32px 28px;background-color:#0a1f2e;border-top:2px solid #c41e3a;">
                    <p style="margin:0 0 10px;font-size:18px;color:#8b93c1;"><strong>KCL Physics Societies</strong> · King's College London</p>
                    <p style="margin:0;font-size:16px;color:#6b759f;line-height:1.6;">You received this invitation because you registered for {EVENT_NAME}. If you didn't register, please let us know.</p>
                  </td>
                </tr>
              </table>
            </td>
          </tr>
        </table>
      </body>
    </html>
    """
    
    return subject, body


def load_participants_db() -> Dict[str, Any]:
    """Load participants database"""
    if not os.path.exists(PARTICIPANTS_DB):
        print(f"❌ Participants database not found: {PARTICIPANTS_DB}")
        return {}
    
    with open(PARTICIPANTS_DB, 'r') as f:
        return json.load(f)


def send_festive_emails(limit: int = None, dry_run: bool = False, preview_dir: str = "email_previews") -> None:
    """Send festive Christmas emails to all participants via Zoho Mail"""
    
    print("📧 Verifying Zoho Mail setup...")
    try:
        # Tokens are already loaded at module import time
        print(f"   ✓ Tokens loaded from disk")
    except Exception as e:
        print(f"❌ Error with Zoho setup: {e}")
        print("\n📝 Setup required:")
        print("   1. Copy zoho_mail_standalone/.env.example to zoho_mail_standalone/.env")
        print("   2. Set ZOHO_CLIENT_ID and ZOHO_CLIENT_SECRET")
        print("   3. Run: python zoho_mail_standalone/cli.py auth-url")
        print("   4. Complete the OAuth flow to get tokens")
        return
    
    # Load participants
    print("📋 Loading participants database...")
    db = load_participants_db()
    if not db:
        print("❌ No participants found")
        return
    
    participants = list(db.values())
    if limit:
        participants = participants[:limit]
    
    print(f"✅ Found {len(participants)} participants")
    
    # Send emails (or write previews in dry-run)
    sent_count = 0
    failed_count = 0

    # Prepare preview directory when dry-running
    if dry_run:
      preview_path = Path(preview_dir)
      preview_path.mkdir(parents=True, exist_ok=True)
      print(f"📁 Dry-run enabled — writing HTML previews to: {preview_path.resolve()}")

    for i, participant in enumerate(participants, 1):
        try:
            name = participant.get('name', 'Participant')
            email = participant.get('email', '')
            participant_id = participant.get('id', '')
            
            if not email:
                print(f"⚠️  [{i}/{len(participants)}] Skipped {name} - no email address")
                continue
            
            # Generate QR code URL
            qr_code_url = f"{FLASK_SERVER_URL}/qr_codes/{participant_id}.png"
            
            # Build email content
            subject, body = build_email_content(name, qr_code_url)

            if dry_run:
              # Write preview HTML file instead of sending
              safe_id = participant_id or f"preview-{i}"
              filename = preview_path / f"{safe_id}.html"
              rendered = f"<!-- Subject: {subject} -->\n" + body
              filename.write_text(rendered, encoding="utf-8")
              sent_count += 1
              print(f"📝 [{i}/{len(participants)}] Preview written: {filename}")
            else:
              # Send via Zoho Mail
              response, _ = send_mail_with_files(
                body=body,
                subject=subject,
                to_address=email,
                attachment_paths=None,
              )
              sent_count += 1
              print(f"✅ [{i}/{len(participants)}] Email sent to {name} ({email})")

              # Wait 1 minute between sends to avoid rate limits
              if i < len(participants):
                  print("⏳ Waiting 60 seconds before next send...")
                  time.sleep(60)
            
        except Exception as e:
            failed_count += 1
            print(f"❌ [{i}/{len(participants)}] Error sending to {name} ({email}): {str(e)}")
    
    # Summary
    print(f"\n{'='*60}")
    print(f"📊 Email Summary:")
    print(f"   - Total participants: {len(participants)}")
    print(f"   - Successfully sent: {sent_count}")
    print(f"   - Failed: {failed_count}")
    print(f"{'='*60}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Send festive Christmas emails via Zoho Mail")
    parser.add_argument("--limit", type=int, help="Limit number of emails to send (for testing)")
    parser.add_argument("--dry-run", action="store_true", help="Write preview HTML files instead of sending emails")
    parser.add_argument("--preview-dir", default="email_previews", help="Directory to write preview HTML files when using --dry-run")

    args = parser.parse_args()

    print("🎄 Festive Christmas Email Sender")
    print(f"📧 Server URL: {FLASK_SERVER_URL}")
    print(f"🎅 Event: {EVENT_NAME}")
    print()

    send_festive_emails(limit=args.limit, dry_run=args.dry_run, preview_dir=args.preview_dir)
