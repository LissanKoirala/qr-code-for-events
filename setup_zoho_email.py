#!/usr/bin/env python3
"""
SETUP HELPER: Interactive guide for Zoho Mail email configuration

Run this script to get step-by-step setup instructions with verification.
"""

import os
import sys
from pathlib import Path


def check_file_exists(filepath):
    """Check if a file exists"""
    return Path(filepath).exists()


def check_env_variable(name):
    """Check if an environment variable is set"""
    return bool(os.getenv(name))


def print_section(title):
    """Print a formatted section header"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")


def step_1_environment_file():
    """Step 1: Create and configure .env file"""
    print_section("STEP 1: Create .env File")
    
    env_path = "zoho_mail_standalone/.env"
    env_example = "zoho_mail_standalone/.env.example"
    
    print(f"📋 Checking for {env_path}...")
    
    if check_file_exists(env_path):
        print(f"✅ {env_path} already exists")
        return True
    
    if not check_file_exists(env_example):
        print(f"❌ {env_example} not found!")
        return False
    
    print(f"⚠️  {env_path} doesn't exist yet")
    print("\nTo create it, run:")
    print(f"\n   cp {env_example} {env_path}\n")
    print("Or manually copy the contents and edit these fields:")
    print("""
    ZOHO_CLIENT_ID=your_client_id_here
    ZOHO_CLIENT_SECRET=your_client_secret_here
    ZOHO_FROM_EMAIL=your-email@zoho.com
    ZOHO_REPLY_TO=your-email@zoho.com
    """)
    
    return False


def step_2_get_zoho_credentials():
    """Step 2: Get Zoho API credentials"""
    print_section("STEP 2: Get Zoho API Credentials")
    
    print("""📌 You need to get credentials from Zoho API Console:

1. Go to: https://api.zoho.eu/develop/console
   
2. Click "Self Client" in the left sidebar
   
3. Create a new client:
   - Client Name: "QR Code Event Mailer"
   - Client Type: "Self Client"
   
4. Copy the credentials:
   - Client ID → ZOHO_CLIENT_ID in .env
   - Client Secret → ZOHO_CLIENT_SECRET in .env
   
5. Go to "Settings" tab and ensure Mail scopes are enabled:
   - ZohoMail.messages.CREATE
   - ZohoMail.accounts.READ

6. Create an Authorized redirect URI:
   - Add: http://127.0.0.1:5000/callback/

💡 Keep these credentials private! Don't commit .env to git.
    """)
    
    return True  # User will complete this manually


def step_3_get_auth_url():
    """Step 3: Get authorization URL"""
    print_section("STEP 3: Get Authorization URL")
    
    # Check if .env exists
    if not check_file_exists("zoho_mail_standalone/.env"):
        print("❌ .env file not created yet. Complete Step 1 first!")
        return False
    
    print("""🔐 To authorize the app:

1. Run this command in terminal:

   python zoho_mail_standalone/cli.py auth-url

2. This will print a URL - copy and open it in your browser

3. Log in with your Zoho account

4. Click "Authorize"

5. You'll be redirected to localhost with a 'code' in the URL:

   http://127.0.0.1:5000/callback/?code=LONG_CODE_HERE&state=...

6. Copy the code value (the long string after code=)

7. Go to Step 4 with this code
    """)
    
    return True


def step_4_exchange_code():
    """Step 4: Exchange code for tokens"""
    print_section("STEP 4: Exchange Authorization Code")
    
    print("""✨ Convert the authorization code to tokens:

1. Run this command with the code from Step 3:

   python zoho_mail_standalone/cli.py exchange --code YOUR_CODE_HERE

2. Replace YOUR_CODE_HERE with the actual code from the previous step

3. If successful, you'll see:
   ✅ Tokens saved. Ready to send mail.

4. Tokens are saved to:
   zoho_mail_standalone/zoho_tokens.json

✅ You're now ready to send emails!
    """)
    
    return True


def step_5_configure_email_settings():
    """Step 5: Configure email content"""
    print_section("STEP 5: Configure Email Settings")
    
    print("""⚙️  Customize your email content:

1. Edit: send_festive_emails.py

2. Update these variables at the top:

   FLASK_SERVER_URL = "https://kcl.lissan.dev"
      → Change to your Flask server URL (or localhost for testing)
   
   EVENT_NAME = "Christmas Social - KCL Physics Societies"
      → Your event name
   
   EVENT_DATE = "Friday 12th December 2025"
      → Event date
   
   EVENT_TIME = "6:15 - 9:30 PM"
      → Event time
   
   EVENT_LOCATION = "MB2.2 (Macadam Building), King's College London"
      → Event venue
   
   CONTACT_EMAIL = "kclspacesociety@outlook.com"
      → Your contact email for attendees

3. Optional: Customize email colors in build_email_content()
   See email_color_templates.py for color palettes
    """)
    
    return True


def step_6_test_email():
    """Step 6: Send test email"""
    print_section("STEP 6: Test with Sample Email")
    
    if not check_file_exists("participants_db.json"):
        print("❌ participants_db.json not found!")
        print("   Run: python generate_qr_codes.py")
        return False
    
    print("""🧪 Send a test email to verify everything works:

1. Run with --limit 1 to send to just one person:

   python send_festive_emails.py --limit 1

2. Expected output:
   ✅ Email sent to participant@email.com
   
   Summary:
   - Total participants: XX
   - Successfully sent: 1
   - Failed: 0

3. Check your email inbox for the test message

4. Review:
   - Does the email look good?
   - Are colors correct?
   - Is the QR code visible?
   - Is all text readable?

5. If satisfied, proceed to Step 7
   If not, adjust settings and test again
    """)
    
    return True


def step_7_send_all():
    """Step 7: Send to all participants"""
    print_section("STEP 7: Send to All Participants")
    
    print("""🚀 Send emails to all participants:

1. When ready, run:

   python send_festive_emails.py

2. The script will:
   - Load all participants from participants_db.json
   - Generate personalized emails
   - Send via Zoho Mail
   - Show progress for each email
   
3. Summary at end:
   📊 Email Summary:
   - Total participants: XX
   - Successfully sent: XX
   - Failed: 0
   
4. Done! 🎉
    """)
    
    return True


def print_checklist():
    """Print setup checklist"""
    print_section("SETUP CHECKLIST")
    
    checklist = """
□ Step 1: Create .env file
    cp zoho_mail_standalone/.env.example zoho_mail_standalone/.env

□ Step 2: Get Zoho API credentials
    Go to https://api.zoho.eu/develop/console
    Copy Client ID and Client Secret to .env

□ Step 3: Get authorization URL
    python zoho_mail_standalone/cli.py auth-url

□ Step 4: Exchange code for tokens
    python zoho_mail_standalone/cli.py exchange --code YOUR_CODE

□ Step 5: Configure email settings
    Edit send_festive_emails.py (event details)
    Edit email_color_templates.py (optional - colors)

□ Step 6: Test with one email
    python send_festive_emails.py --limit 1
    Check inbox and review email

□ Step 7: Send to all participants
    python send_festive_emails.py
    Confirm summary

✅ All done! Participants receive festive emails with QR codes!
    """
    
    print(checklist)


def print_troubleshooting():
    """Print troubleshooting guide"""
    print_section("TROUBLESHOOTING")
    
    troubleshooting = """
❌ "Module not found: zoho_mail_standalone"
   → Make sure you're in the qr-code-for-events directory
   → Check that zoho_mail_standalone/ folder exists

❌ "Tokens missing" or "No tokens found"
   → Run steps 2-4 again to get fresh tokens
   → Check that zoho_mail_standalone/zoho_tokens.json exists

❌ "ZOHO_CLIENT_ID and ZOHO_CLIENT_SECRET missing"
   → Create .env file (Step 1)
   → Add your Zoho credentials (Step 2)

❌ "Email failed to send"
   → Check zoho_mail_standalone/zoho.log for details
   → Verify FLASK_SERVER_URL is accessible
   → Test with Zoho CLI: python zoho_mail_standalone/cli.py send ...

❌ "Participant not found"
   → Run: python generate_qr_codes.py
   → This creates participants_db.json and QR codes

❌ "QR code not showing in email"
   → Ensure Flask server is running: python app.py
   → Update FLASK_SERVER_URL to accessible URL
   → Email has fallback link if image blocks

❌ "Email looks wrong / colors bad"
   → Edit send_festive_emails.py
   → Use email_color_templates.py for color ideas
   → Test again with --limit 1

💡 For more help, see:
   - ZOHO_EMAIL_SETUP.md
   - zoho_mail_quick_ref.py
   - email_color_templates.py
    """
    
    print(troubleshooting)


def main():
    """Main interactive setup guide"""
    
    print("""
╔═══════════════════════════════════════════════════════════════════╗
║                 🎄 ZOHO MAIL EMAIL SETUP GUIDE 🎄                ║
║                   Festive Christmas Invitations                   ║
╚═══════════════════════════════════════════════════════════════════╝
    """)
    
    print("\nChoose an option:")
    print("  1. Show full setup checklist")
    print("  2. Show step-by-step instructions")
    print("  3. Show troubleshooting guide")
    print("  4. Quick command reference")
    print("  5. Exit")
    
    choice = input("\nEnter 1-5: ").strip()
    
    if choice == "1":
        print_checklist()
    elif choice == "2":
        step_1_environment_file()
        step_2_get_zoho_credentials()
        step_3_get_auth_url()
        step_4_exchange_code()
        step_5_configure_email_settings()
        step_6_test_email()
        step_7_send_all()
    elif choice == "3":
        print_troubleshooting()
    elif choice == "4":
        print("""
QUICK COMMANDS:
───────────────

# Create .env
cp zoho_mail_standalone/.env.example zoho_mail_standalone/.env

# Get auth URL
python zoho_mail_standalone/cli.py auth-url

# Exchange code
python zoho_mail_standalone/cli.py exchange --code CODE_HERE

# Test email (1 participant)
python send_festive_emails.py --limit 1

# Send to all
python send_festive_emails.py

# Show help
python zoho_mail_quick_ref.py
        """)
    else:
        print("\nGoodbye! 🎄")
    
    print("\n" + "=" * 70)
    print("For detailed info, see: ZOHO_EMAIL_SETUP.md")
    print("=" * 70)


if __name__ == "__main__":
    main()
