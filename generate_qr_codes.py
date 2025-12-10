"""
Script to generate QR codes for participants from Excel file and email them via Outlook
"""
import pandas as pd
import qrcode
import os
import json
import uuid
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
import smtplib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# Configuration
EXCEL_FILE = "Christmas Social hosted by all the KCL Physics societies🎄(1-52).xlsx"
QR_CODES_DIR = "qr_codes"
PARTICIPANTS_DB = "participants_db.json"

def ensure_directory(path):
    """Create directory if it doesn't exist"""
    Path(path).mkdir(parents=True, exist_ok=True)

def generate_unique_id():
    """Generate a unique ID for each participant"""
    return str(uuid.uuid4())

def create_qr_code(data, filename):
    """Create a festive Christmas-themed QR code image"""
    # Standard Christmas color scheme: Red QR on white with green border
    colors = {"fill": "#C41E3A", "back": "#FFFFFF", "border": "#228B22"}
    
    # Create QR code with Christmas colors
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,  # Higher error correction for better scanning
        box_size=5,  # 80% of previous size (6 * 0.8 = 4.8, rounded to 5)
        border=2,  # Border proportionally adjusted
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    # Generate QR code image with festive colors
    qr_img = qr.make_image(fill_color=colors["fill"], back_color=colors["back"])
    
    # Get QR code dimensions (use size tuple to avoid potential width/height property issues)
    qr_width, qr_height = qr_img.size
    
    # Calculate text dimensions first to determine proper canvas size
    font_size = 24
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", font_size)
    except:
        try:
            font = ImageFont.truetype("arial.ttf", font_size)
        except:
            font = ImageFont.load_default()
    
    text = "🎄 Christmas Social 🎄"
    # Create a temporary image to measure text
    temp_img = Image.new('RGB', (100, 100))
    temp_draw = ImageDraw.Draw(temp_img)
    try:
        text_bbox = temp_draw.textbbox((0, 0), text, font=font)
        text_height = text_bbox[3] - text_bbox[1]
        text_width = text_bbox[2] - text_bbox[0]
    except AttributeError:
        text_size = temp_draw.textsize(text, font=font)
        text_width = text_size[0]
        text_height = text_size[1]
    
    # Create a larger canvas with festive border (reduced proportionally for smaller QR code)
    border_width = 16  # 80% of previous size (20 * 0.8 = 16)
    text_padding_top = 12  # Padding above text (80% of 15)
    text_padding_bottom = 12  # Padding below text (80% of 15)
    decoration_size = 10  # Size of bottom decorations (radius * 2) (80% of 12)
    decoration_padding = 8  # Space between text and decorations, and below decorations
    total_width = qr_width + (border_width * 2)
    # Calculate total height: top border + QR code + padding + text + padding + decorations + padding + bottom border
    total_height = (border_width + 
                   qr_height + 
                   text_padding_top + 
                   text_height + 
                   text_padding_bottom + 
                   decoration_size + 
                   decoration_padding + 
                   border_width)
    
    # Create base image with gradient-like background
    final_img = Image.new('RGB', (total_width, total_height), colors["back"])
    draw = ImageDraw.Draw(final_img)
    
    # Draw decorative border (alternating Christmas colors)
    border_color = colors["border"]
    for i in range(0, border_width, 4):
        if i % 8 < 4:
            draw.rectangle([i, i, total_width - i - 1, total_height - i - 1], 
                          outline=border_color, width=2)
    
    # Convert and paste QR code in center
    qr_x = border_width
    qr_y = border_width
    # Ensure QR image is RGB and paste it
    if qr_img.mode == 'RGBA':
        # If RGBA, paste with alpha channel handling
        final_img.paste(qr_img, (qr_x, qr_y), qr_img)
    else:
        # Convert to RGB if needed and paste
        qr_rgb = qr_img.convert('RGB')
        final_img.paste(qr_rgb, (qr_x, qr_y))
    
    # Add festive text at the bottom
    try:
        text_x = (total_width - text_width) // 2
        text_y = border_width + qr_height + text_padding_top
        
        # Draw text with shadow effect
        draw.text((text_x + 2, text_y + 2), text, fill="#000000", font=font)
        draw.text((text_x, text_y), text, fill=border_color, font=font)
        
    except Exception as e:
        # If text rendering fails, just continue without text
        print(f"  Note: Could not add text to QR code: {e}")
    
    # Add decorative corner elements (snowflakes/stars)
    corner_size = 15
    star_color = colors["border"]
    
    # Top-left corner decoration
    draw.ellipse([border_width - 8, border_width - 8, 
                 border_width + 8, border_width + 8], 
                fill=star_color, outline=star_color)
    
    # Top-right corner decoration
    draw.ellipse([total_width - border_width - 8, border_width - 8, 
                 total_width - border_width + 8, border_width + 8], 
                fill=star_color, outline=star_color)
    
    # Bottom-left corner decoration (positioned at bottom with proper spacing)
    # Position: below text with padding, centered vertically in the decoration area
    decoration_y = border_width + qr_height + text_padding_top + text_height + text_padding_bottom + (decoration_size // 2)
    draw.ellipse([border_width - 8, decoration_y - 8, 
                 border_width + 8, decoration_y + 8], 
                fill=star_color, outline=star_color)
    
    # Bottom-right corner decoration
    draw.ellipse([total_width - border_width - 8, decoration_y - 8, 
                 total_width - border_width + 8, decoration_y + 8], 
                fill=star_color, outline=star_color)
    
    # Save the festive QR code - ensure we save the full image
    final_img.save(filename, 'PNG', quality=95, optimize=False)
    
    return filename

def load_existing_db():
    """Load existing participants database"""
    if os.path.exists(PARTICIPANTS_DB):
        with open(PARTICIPANTS_DB, 'r') as f:
            return json.load(f)
    return {}

def find_participant_by_email_or_id(db, email, excel_id):
    """Find existing participant by email or excel_id"""
    for participant_id, participant in db.items():
        if (participant.get('email', '').lower() == email.lower() or 
            participant.get('excel_id') == excel_id):
            return participant_id, participant
    return None, None

def read_participants():
    """Read participants from Excel file and merge with existing database"""
    df = pd.read_excel(EXCEL_FILE)
    
    # Load existing database
    existing_db = load_existing_db()
    
    participants = []
    new_count = 0
    existing_count = 0
    
    for _, row in df.iterrows():
        # Get email - try Email column first, then Email2
        email = row.get('Email', '') or row.get('Email2', '')
        if pd.isna(email) or email == '':
            continue
            
        # Get name
        name = row.get('Name', '') or row.get('Full Name', '')
        if pd.isna(name):
            name = 'Participant'
        
        # Get K-Number if available
        k_number = row.get('K-Number', '')
        if pd.isna(k_number):
            k_number = ''
        
        excel_id = int(row.get('ID', 0))
        
        # Check if participant already exists
        existing_id, existing_participant = find_participant_by_email_or_id(existing_db, email, excel_id)
        
        if existing_id:
            # Participant exists - use existing data but update info
            existing_participant['name'] = str(name)
            existing_participant['email'] = str(email)
            existing_participant['k_number'] = str(k_number) if k_number else ''
            existing_participant['excel_id'] = excel_id
            # Preserve check-in status
            participants.append(existing_participant)
            existing_count += 1
        else:
            # New participant - generate QR code
            qr_id = generate_unique_id()
            qr_data = json.dumps({
                'id': qr_id,
                'name': str(name),
                'email': str(email),
                'k_number': str(k_number) if k_number else None,
                'excel_id': excel_id
            })
            
            participants.append({
                'id': qr_id,
                'name': str(name),
                'email': str(email),
                'k_number': str(k_number) if k_number else '',
                'excel_id': excel_id,
                'qr_data': qr_data,
                'checked_in': False,
                'check_in_time': None
            })
            new_count += 1
    
    if existing_count > 0:
        print(f"   - Found {existing_count} existing participants (preserved)")
    if new_count > 0:
        print(f"   - Found {new_count} new participants (will generate QR codes)")
    
    return participants

def save_participants_db(participants):
    """Save participants database to JSON file"""
    db = {p['id']: p for p in participants}
    with open(PARTICIPANTS_DB, 'w') as f:
        json.dump(db, f, indent=2)

def send_email_outlook(recipient_email, recipient_name, qr_code_path, smtp_server="smtp-mail.outlook.com", smtp_port=587):
    """
    Send email with QR code via Outlook SMTP
    Requires: OUTLOOK_EMAIL and OUTLOOK_PASSWORD environment variables
    """
    sender_email = os.getenv('OUTLOOK_EMAIL')
    sender_password = os.getenv('OUTLOOK_PASSWORD')
    
    if not sender_email or not sender_password:
        print(f"⚠️  Skipping email to {recipient_email}: OUTLOOK_EMAIL and OUTLOOK_PASSWORD not set")
        return False
    
    try:
        # Create message
        msg = MIMEMultipart('alternative')
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = "Your QR Code for Christmas Social Event"
        
        # Create HTML email body
        html_body = f"""
        <html>
          <body>
            <h2>Hello {recipient_name}!</h2>
            <p>Thank you for registering for the Christmas Social hosted by all the KCL Physics societies.</p>
            <p>Please find your QR code attached below. You'll need this QR code to check in at the event.</p>
            <p><strong>Instructions:</strong></p>
            <ul>
              <li>Save this QR code to your phone</li>
              <li>Present it at the door when you arrive</li>
              <li>The QR code will be scanned to check you in</li>
            </ul>
            <p>We look forward to seeing you at the event!</p>
            <br>
            <p>Best regards,<br>KCL Physics Societies</p>
          </body>
        </html>
        """
        
        # Attach HTML body
        msg.attach(MIMEText(html_body, 'html'))
        
        # Attach QR code image
        with open(qr_code_path, 'rb') as f:
            img = MIMEImage(f.read())
            img.add_header('Content-Disposition', 'attachment', filename='qr_code.png')
            msg.attach(img)
        
        # Send email
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, sender_password)
        server.send_message(msg)
        server.quit()
        
        print(f"✅ Email sent to {recipient_email}")
        return True
        
    except Exception as e:
        print(f"❌ Error sending email to {recipient_email}: {str(e)}")
        return False

def main():
    """Main function to generate QR codes and send emails"""
    print("📋 Reading participants from Excel file...")
    participants = read_participants()
    print(f"✅ Found {len(participants)} participants")
    
    # Create QR codes directory
    ensure_directory(QR_CODES_DIR)
    
    print("\n🔲 Generating QR codes...")
    generated_count = 0
    skipped_count = 0
    
    for i, participant in enumerate(participants, 1):
        qr_filename = os.path.join(QR_CODES_DIR, f"{participant['id']}.png")
        
        # Check if QR code already exists
        if os.path.exists(qr_filename):
            skipped_count += 1
            print(f"  [{i}/{len(participants)}] Skipped {participant['name']} (QR code already exists)")
        else:
            # Only generate QR code if it doesn't exist
            if 'qr_data' in participant:
                create_qr_code(participant['qr_data'], qr_filename)
                generated_count += 1
                print(f"  [{i}/{len(participants)}] Generated QR code for {participant['name']}")
            else:
                skipped_count += 1
                print(f"  [{i}/{len(participants)}] Skipped {participant['name']} (existing participant)")
    
    # Save participants database
    save_participants_db(participants)
    print(f"\n💾 Saved participants database to {PARTICIPANTS_DB}")
    
    # Send emails
    print("\n📧 Sending emails with QR codes...")
    print("⚠️  Note: Set OUTLOOK_EMAIL and OUTLOOK_PASSWORD environment variables to send emails")
    
    email_count = 0
    for participant in participants:
        qr_path = os.path.join(QR_CODES_DIR, f"{participant['id']}.png")
        if send_email_outlook(participant['email'], participant['name'], qr_path):
            email_count += 1
    
    print(f"\n✅ Process complete!")
    print(f"   - Total participants: {len(participants)}")
    print(f"   - New QR codes generated: {generated_count}")
    print(f"   - Existing QR codes preserved: {skipped_count}")
    print(f"   - Sent {email_count} emails")
    print(f"   - QR codes saved in '{QR_CODES_DIR}' directory")
    print(f"   - Database saved to '{PARTICIPANTS_DB}'")

if __name__ == "__main__":
    main()

