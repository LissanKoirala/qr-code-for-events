# Festive Christmas Email Setup with Zoho Mail

This guide shows how to send festive Christmas-themed emails to participants using the Zoho Mail standalone service.

## Features

✨ **Festive Design**: Beautiful Christmas-themed HTML emails with:
- Holiday gradient header (dark navy to red to green)
- Festive red and green accent colors
- Event details clearly displayed
- Direct QR code image embedding
- Professional, responsive design

🎄 **Email Content**:
- Personalized greeting
- Event date, time, and location
- Embedded QR code image
- Instructions for check-in
- Contact information
- Festive signature

## Setup Instructions

### 1. Configure Zoho Mail Credentials

Create a `.env` file in the `zoho_mail_standalone/` folder:

```bash
cp zoho_mail_standalone/.env.example zoho_mail_standalone/.env
```

Edit `zoho_mail_standalone/.env` and add:
```
ZOHO_CLIENT_ID=your_client_id_here
ZOHO_CLIENT_SECRET=your_client_secret_here
ZOHO_FROM_EMAIL=your-email@zoho.com
ZOHO_REPLY_TO=your-email@zoho.com
ZOHO_REDIRECT_URL=http://127.0.0.1:5000/callback/
ZOHO_BASE_OAUTH_API_URL=https://accounts.zoho.eu/
ZOHO_BASE_MAIL_API_URL=https://mail.zoho.eu/api/
```

### 2. Set Up OAuth Authentication

Get the Zoho OAuth authorization URL:

```bash
python zoho_mail_standalone/cli.py auth-url
```

This will print a URL. Open it in your browser, log in with your Zoho account, and authorize the app.

### 3. Exchange Authorization Code for Tokens

After completing the OAuth flow, you'll be redirected with a code. Use it to get tokens:

```bash
python zoho_mail_standalone/cli.py exchange --code YOUR_CODE_HERE
```

The tokens are automatically saved to `zoho_mail_standalone/zoho_tokens.json`.

### 4. Configure Email Settings

Edit `send_festive_emails.py` to customize:

```python
# Update these for your event
FLASK_SERVER_URL = "https://kcl.lissan.dev"  # Your Flask server URL
EVENT_NAME = "Christmas Social - KCL Physics Societies"
EVENT_DATE = "Friday 12th December 2025"
EVENT_TIME = "6:15 - 9:30 PM"
EVENT_LOCATION = "MB2.2 (Macadam Building), King's College London"
CONTACT_EMAIL = "your-contact@email.com"
```

## Sending Emails

### Option 1: Bulk Send (All Participants)

```bash
python send_festive_emails.py
```

### Option 2: Test with Limited Participants

```bash
python send_festive_emails.py --limit 5
```

This sends emails to only the first 5 participants (useful for testing).

### Option 3: Send via Flask API (Single Participant)

The Flask app now has an API endpoint to send emails to individual participants:

```bash
curl -X POST http://localhost:5111/api/send-festive-email/PARTICIPANT_ID
```

Or use JavaScript:

```javascript
fetch('/api/send-festive-email/participant-id', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' }
})
.then(r => r.json())
.then(data => console.log(data));
```

## Email Customization

### Modify Email Colors

Edit `send_festive_emails.py` in the `build_email_content()` function:

```python
# Background colors
style="background-color:#0a1f2e;"   # Dark navy background

# Header gradient
style="background:linear-gradient(130deg,#0f2438 0%,#c41e3a 50%,#228b22 100%);"
```

Christmas color palette included:
- Dark Navy: `#0a1f2e`
- Red: `#c41e3a`
- Green: `#228b22`
- Cyan Accent: `#7cffea`

### Modify Email Text

Change in `build_email_content()`:
- `subject` - Email subject line
- `EVENT_NAME` - Event title
- `recipient_name` - Personalization
- Contact details and instructions

### Add Images/Branding

Embed images in the email body using:

```html
<img src="https://your-domain.com/logo.png" alt="Logo" style="height:100px;width:auto;" />
```

## Troubleshooting

### Zoho Tokens Expired

If you get auth errors, refresh the token:

```bash
python zoho_mail_standalone/cli.py exchange --code YOUR_NEW_CODE
```

### Email Not Sending

1. Verify tokens are saved: Check `zoho_mail_standalone/zoho_tokens.json` exists
2. Check logs: Review `zoho_mail_standalone/zoho.log`
3. Test manually:
   ```bash
   python zoho_mail_standalone/cli.py send \
     --to your-email@example.com \
     --subject "Test" \
     --body "<p>Test email</p>"
   ```

### Flask Server Not Accessible

Ensure the Flask server is running:

```bash
python app.py
```

QR codes are served from `http://localhost:5111/qr_codes/{participant_id}.png`

If sending emails to external users, update `FLASK_SERVER_URL` in `send_festive_emails.py` to your public server URL.

### QR Code Images Not Loading in Emails

Some email clients block images by default. The email includes a fallback link:

```
Can't display the image? Click here to view your QR code
```

Recipients can click the link to view the QR code.

## Email Template Structure

The email includes:

1. **Header** - Festive gradient with event announcement
2. **Greeting** - Personalized message
3. **Event Details Box** - Date, time, location, dress code
4. **QR Code Section** - Large, centered QR code image with fallback link
5. **Instructions** - 4-step check-in process
6. **Contact Info** - Email address for questions
7. **Footer** - Organization name and disclaimer

## Integration with Outlook/Google

If you were using Outlook mail merge before, you can still do that, but Zoho Mail offers:

✅ **Advantages of Zoho Mail**:
- Emails sent directly from Python code
- No need for Outlook/mail merge setup
- Can be automated/scheduled
- Programmatic control over email content
- Better tracking and logging

## Files Modified/Created

- `send_festive_emails.py` - New: Bulk email sender with festive template
- `app.py` - Updated: Added email API endpoint
- `zoho_mail_standalone/.env` - New: Zoho credentials (create from .env.example)

## Next Steps

1. ✅ Complete the OAuth setup (sections 1-3 above)
2. ✅ Test with `--limit 5` to verify emails work
3. ✅ Review email content in recipient inbox
4. ✅ Customize colors/content if desired
5. ✅ Send to all participants: `python send_festive_emails.py`

Enjoy! 🎄✨🎅
