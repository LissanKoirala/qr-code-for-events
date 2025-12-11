#!/usr/bin/env python3
"""
Quick reference examples for sending festive emails via Zoho Mail

Run this script to see all the available options for sending emails.
"""

def show_usage_examples():
    """Show usage examples for sending festive emails"""
    
    examples = """
╔════════════════════════════════════════════════════════════════╗
║       🎄 FESTIVE CHRISTMAS EMAIL - USAGE EXAMPLES 🎄           ║
╚════════════════════════════════════════════════════════════════╝

📧 SETUP (DO THIS FIRST)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Create .env file:
   cp zoho_mail_standalone/.env.example zoho_mail_standalone/.env
   
   Edit zoho_mail_standalone/.env and add your Zoho credentials:
   - ZOHO_CLIENT_ID
   - ZOHO_CLIENT_SECRET
   - ZOHO_FROM_EMAIL

2. Get authorization URL:
   python zoho_mail_standalone/cli.py auth-url
   
   → Copy the printed URL and open in browser
   → Click "Authorize"
   → Copy the 'code' from the redirect URL

3. Exchange code for tokens:
   python zoho_mail_standalone/cli.py exchange --code YOUR_CODE_HERE
   
   ✅ Tokens are now saved to zoho_mail_standalone/zoho_tokens.json


📧 SENDING OPTIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Option A: Send to ALL participants
   python send_festive_emails.py
   
   Reads from participants_db.json and sends festive emails to all

Option B: Test with limited recipients
   python send_festive_emails.py --limit 5
   
   Sends only to first 5 participants (great for testing)

Option C: Send via Flask API (single participant)
   curl -X POST http://localhost:5111/api/send-festive-email/PARTICIPANT_ID
   
   where PARTICIPANT_ID is from participants_db.json


🎨 CUSTOMIZATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Edit send_festive_emails.py to customize:

   FLASK_SERVER_URL = "https://kcl.lissan.dev"
   EVENT_NAME = "Christmas Social - KCL Physics Societies"
   EVENT_DATE = "Friday 12th December 2025"
   EVENT_TIME = "6:15 - 9:30 PM"
   EVENT_LOCATION = "MB2.2 (Macadam Building), King's College London"
   CONTACT_EMAIL = "kclspacesociety@outlook.com"


🎨 COLOR CUSTOMIZATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Edit the gradient in build_email_content():

   Current (Christmas theme):
   linear-gradient(130deg,#0f2438 0%,#c41e3a 50%,#228b22 100%)
   
   Dark Navy: #0a1f2e
   Red:       #c41e3a
   Green:     #228b22
   Cyan:      #7cffea


📧 EMAIL FEATURES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✨ Each email includes:
   • Festive Christmas header with gradient
   • Personalized greeting
   • Event details (date, time, location, dress code)
   • Embedded QR code image
   • Fallback link for QR code
   • Check-in instructions (4 steps)
   • Contact information
   • Professional footer
   • Responsive design (works on mobile/desktop)


🐛 TROUBLESHOOTING
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Issue: "Tokens missing" error
→ Solution: Run the OAuth setup steps above (setup section)

Issue: "Email sending failed"
→ Solution: Check zoho_mail_standalone/zoho.log for details

Issue: "Participant not found"
→ Solution: Run generate_qr_codes.py first to create participants database

Issue: "Images not loading in emails"
→ Solution: Ensure FLASK_SERVER_URL is accessible from outside
           Email clients may block images by default (fallback link provided)


🧪 TESTING
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Test with Zoho CLI:
   python zoho_mail_standalone/cli.py send \\
     --to your-email@example.com \\
     --subject "Test Email" \\
     --body "<h1>Hello</h1><p>This is a test</p>"


Test with Python:
   python send_festive_emails.py --limit 1


💡 WORKFLOW CHECKLIST
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[ ] 1. Set up Zoho credentials in .env
[ ] 2. Run OAuth authorization
[ ] 3. Generate QR codes: python generate_qr_codes.py
[ ] 4. Run Flask server: python app.py
[ ] 5. Test emails: python send_festive_emails.py --limit 1
[ ] 6. Review email in inbox
[ ] 7. Customize content if needed
[ ] 8. Send to all: python send_festive_emails.py


📚 FILES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

NEW FILES:
   • send_festive_emails.py         - Main email sender
   • ZOHO_EMAIL_SETUP.md            - Detailed setup guide
   • zoho_mail_quick_ref.py         - This file

MODIFIED FILES:
   • app.py                         - Added email API endpoint
   • zoho_mail_standalone/.env      - Your Zoho credentials

EXISTING FILES USED:
   • participants_db.json           - Participant list
   • qr_codes/                      - QR code images
   • zoho_mail_standalone/          - Zoho Mail service


🎄 CHRISTMAS COLOR PALETTE 🎄
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Dark Navy:     #0a1f2e  (backgrounds)
Navy 2:        #0f2438  (cards)
Navy 3:        #133c55  (event details box)
Navy 4:        #1a3a47  (instructions box)
Red (Crimson): #c41e3a  (accents, border)
Green (Forest):#228b22  (accents)
Cyan (Accent): #7cffea  (highlights, links)
White:         #ffffff  (text)
Light Gray:    #e5e5f1  (body text)


═══════════════════════════════════════════════════════════════════

Questions? Check ZOHO_EMAIL_SETUP.md for detailed instructions
    """
    
    print(examples)


def show_command_reference():
    """Show quick command reference"""
    
    commands = """
╔════════════════════════════════════════════════════════════════╗
║            COMMAND REFERENCE                                   ║
╚════════════════════════════════════════════════════════════════╝

📋 SETUP COMMANDS
─────────────────────────────────────────────────────────────────

# Copy environment template
cp zoho_mail_standalone/.env.example zoho_mail_standalone/.env

# Get authorization URL
python zoho_mail_standalone/cli.py auth-url

# Exchange code for tokens
python zoho_mail_standalone/cli.py exchange --code AUTH_CODE_HERE


📧 SENDING COMMANDS
─────────────────────────────────────────────────────────────────

# Send to all participants
python send_festive_emails.py

# Test with 5 participants
python send_festive_emails.py --limit 5

# Send via Flask API
curl -X POST http://localhost:5111/api/send-festive-email/PARTICIPANT_ID

# Send test email via Zoho CLI
python zoho_mail_standalone/cli.py send \\
  --to test@example.com \\
  --subject "Test" \\
  --body "<p>Hello</p>"


🚀 START FLASK SERVER
─────────────────────────────────────────────────────────────────

python app.py

Then access: http://localhost:5111


📊 GENERATE QR CODES (if needed)
─────────────────────────────────────────────────────────────────

python generate_qr_codes.py


═══════════════════════════════════════════════════════════════════
    """
    
    print(commands)


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--commands":
        show_command_reference()
    else:
        show_usage_examples()
