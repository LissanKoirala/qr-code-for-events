"""
Prepare CSV file for Outlook mail merge with participant emails and QR code paths
"""
import json
import os
import csv

# Configuration
PARTICIPANTS_DB = "participants_db.json"
QR_CODES_DIR = "qr_codes"
OUTPUT_CSV = "mailmerge_recipients.csv"
ICS_FILE = "christmas_social_event.ics"  # Calendar file (create with create_event_calendar.py)

# Flask server URL - Update this with your server's public URL or IP
# Examples:
#   - Local testing: "http://localhost:5001"
#   - Public IP: "http://123.456.789.0:5001"
#   - Domain: "https://yourdomain.com"
FLASK_SERVER_URL = "https://kcl.lissan.dev"  # Update this!

def prepare_mailmerge_csv(only_new=False):
    """Generate CSV file ready for Outlook mail merge
    
    Args:
        only_new: If True, only include participants who haven't been checked in yet
    """
    print("📋 Loading participants database...")
    
    if not os.path.exists(PARTICIPANTS_DB):
        print("❌ No participants database found. Please run generate_qr_codes.py first.")
        return
    
    with open(PARTICIPANTS_DB, 'r') as f:
        db = json.load(f)
    
    print(f"✅ Found {len(db)} participants")
    
    # Prepare CSV data
    csv_data = []
    
    for participant_id, participant in db.items():
        # If only_new is True, skip participants who are already checked in
        if only_new and participant.get('checked_in', False):
            continue
            
        qr_filename = f"{participant_id}.png"
        
        # Generate URL for QR code (served by Flask server)
        qr_url = f"{FLASK_SERVER_URL}/qr_codes/{qr_filename}"
        
        csv_data.append({
            'Name': participant.get('name', ''),
            'Email': participant.get('email', ''),
            'QR_Code_URL': qr_url,
            'QR_Code_Filename': qr_filename
        })
    
    # Write to CSV
    with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['Name', 'Email', 'QR_Code_URL', 'QR_Code_Filename']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        writer.writerows(csv_data)
    
    print(f"\n✅ Mail merge CSV created: {OUTPUT_CSV}")
    print(f"   - {len(csv_data)} recipients ready")
    
    # Check if calendar file exists
    ics_path = None
    if os.path.exists(ICS_FILE):
        ics_path = os.path.abspath(ICS_FILE)
        print(f"\n📅 Calendar file found: {ICS_FILE}")
    else:
        print(f"\n⚠️  Calendar file not found. Run 'python3 create_event_calendar.py' to create one.")
    
    print("\n📧 For Outlook Mail Merge:")
    print("   1. Open Outlook > Mailings tab > Start Mail Merge > E-mail Messages")
    print("   2. Select Recipients > Use an Existing List")
    print(f"   3. Choose: {OUTPUT_CSV}")
    print("   4. In your email template, insert:")
    print("      - <<Name>> for participant name")
    print("      - <<Email>> for email address")
    print("      - <<QR_Code_URL>> for the QR code image link")
    print("\n   5. To display QR code image in email:")
    print("      - Insert merge field: <<QR_Code_URL>>")
    print("      - Or use HTML: <img src='<<QR_Code_URL>>' alt='Your QR Code' />")
    print("      - Or just include the link: Click here to view your QR code: <<QR_Code_URL>>")
    if ics_path:
        print(f"\n   6. Attach calendar file: {ics_path} (attach once to all emails)")
    print(f"\n⚠️  IMPORTANT: Make sure your Flask server is running at {FLASK_SERVER_URL}")
    print("   Update FLASK_SERVER_URL in this script if your server URL is different!")

if __name__ == "__main__":
    import sys
    # Check if --new-only flag is passed
    only_new = '--new-only' in sys.argv or '--new' in sys.argv
    if only_new:
        print("📧 Generating mail merge CSV for NEW participants only (not checked in)...\n")
    prepare_mailmerge_csv(only_new=only_new)

