# QR Code Door Entry System

A complete QR code-based door entry system for event check-ins, built with Flask backend and modern web frontend.

## Features

- 📧 **Automated QR Code Generation**: Generate unique QR codes for all participants from Excel file
- 📨 **Email Integration**: Send QR codes via Outlook email
- 📱 **Web-Based Scanner**: Real-time QR code scanning using device camera
- ✅ **Check-In Tracking**: Track participant check-ins with timestamps
- 📊 **Live Statistics**: Real-time dashboard showing check-in statistics
- 🎨 **Modern UI**: Beautiful, responsive interface with color-coded status indicators
- 🔔 **Audio Feedback**: Sound alerts for successful/unsuccessful scans

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Generate QR Codes

Run the QR code generation script:

```bash
python3 generate_qr_codes.py
```

This will:
- Read participants from the Excel file
- Generate unique QR codes for each participant
- Save QR codes to `qr_codes/` directory
- Save participant database to `participants_db.json`

### 3. Prepare Mail Merge (Recommended)

Instead of attaching QR codes manually, host them on your Flask server and send links:

**Step 1:** Update the Flask server URL in `prepare_mailmerge.py`:
```python
FLASK_SERVER_URL = "http://your-server-ip:5001"  # Or your domain
```

**Step 2:** Generate the mail merge CSV:
```bash
python3 prepare_mailmerge.py
```

**Step 3:** Create calendar invite (optional):
```bash
python3 create_event_calendar.py
```

**Step 4:** Use Outlook Mail Merge:
- Open Outlook > Mailings > Start Mail Merge > E-mail Messages
- Select Recipients > Use an Existing List > Choose `mailmerge_recipients.csv`
- In your email template, use:
  - `<<Name>>` for participant name
  - `<<Email>>` for email address  
  - `<<QR_Code_URL>>` for the QR code image link
- See `email_template_example.html` for a template example
- Attach `christmas_social_event.ics` to include calendar invite

**Important:** Make sure your Flask server is running and accessible when sending emails!

### 4. Adding New Participants

If you add more people to the Excel file after the initial setup, simply run the same script again:

```bash
python3 generate_qr_codes.py
```

The script automatically:
- Detects new participants by comparing with existing database
- Generates QR codes only for new participants
- Preserves existing QR codes and check-in status
- Updates participant information if names/emails changed

Then regenerate mail merge CSV (optional - only for new participants):
```bash
python3 prepare_mailmerge.py --new-only
```

This creates a CSV with only participants who haven't been checked in yet.

### 5. Run the Flask Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Usage

### For Event Organizers

1. **Generate QR Codes**: Run `generate_qr_codes.py` to create QR codes and send them to participants
2. **Access Web Interface**: Open `http://localhost:5000` in a browser
3. **Start Scanner**: Click "Start Scanner" button to activate camera
4. **Scan QR Codes**: Participants present their QR codes at the door
5. **Monitor Status**: View real-time statistics and participant list

### Status Indicators

- 🟢 **Green**: Successful check-in
- 🔴 **Red**: Error (invalid QR code or not found)
- 🟡 **Yellow**: Already checked in
- ⚪ **Gray**: Ready to scan

## File Structure

```
qr-code-door/
├── app.py                      # Flask backend application
├── generate_qr_codes.py        # QR code generation and email script
├── participants_db.json        # Participant database (auto-generated)
├── requirements.txt            # Python dependencies
├── templates/
│   └── index.html             # Main web interface
├── static/
│   ├── css/
│   │   └── style.css          # Stylesheet
│   └── js/
│       └── app.js             # Frontend JavaScript
├── qr_codes/                  # Generated QR code images
└── README.md                  # This file
```

## API Endpoints

- `GET /` - Main web interface
- `POST /api/scan` - Scan QR code and check in participant
- `GET /api/participants` - Get all participants with status
- `GET /api/stats` - Get check-in statistics

## Troubleshooting

### Camera Not Working
- Ensure you've granted camera permissions in your browser
- Try using HTTPS (required for camera access in some browsers)
- Use a device with a camera (phone/tablet recommended)

### Email Not Sending
- Verify `OUTLOOK_EMAIL` and `OUTLOOK_PASSWORD` are set correctly
- Use an App Password if two-factor authentication is enabled
- Check firewall/network settings

### QR Codes Not Scanning
- Ensure QR codes were generated successfully
- Check that `participants_db.json` exists and contains participant data
- Verify the QR code format matches expected JSON structure

## Security Notes

- Keep `participants_db.json` secure as it contains participant information
- Use environment variables for email credentials (never commit passwords)
- Consider using HTTPS in production
- Implement authentication for admin functions in production

## License

This project is provided as-is for event management purposes.

