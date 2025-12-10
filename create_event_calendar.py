"""
Create .ics calendar file for the Christmas Social event
"""
import os
from datetime import datetime, timedelta

# Event Configuration - Update these with your event details
EVENT_TITLE = "Christmas Social - KCL Physics Societies"
EVENT_DESCRIPTION = "Join us for the Christmas Social hosted by all the KCL Physics societies. Don't forget to wear your Christmas jumper!"
EVENT_LOCATION = "MB2.2 (Macadam Building), King's College London"  # Update with actual location
EVENT_START_DATE = "2025-12-12"  # Friday, December 12th, 2024
EVENT_START_TIME = "18:15"  # 6:15 PM UK time
EVENT_DURATION_HOURS = 3.25  # Duration: 6:15 PM - 9:30 PM (3 hours 15 minutes)
EVENT_ORGANIZER_EMAIL = "kclspacesociety@outlook.com"  # Update with organizer email

OUTPUT_FILE = "christmas_social_event.ics"

def create_ics_file():
    """Create an .ics calendar file for the event"""
    
    # Parse date and time
    start_datetime = datetime.strptime(f"{EVENT_START_DATE} {EVENT_START_TIME}", "%Y-%m-%d %H:%M")
    # Calculate end time: 6:15 PM + 3 hours 15 minutes = 9:30 PM
    hours = int(EVENT_DURATION_HOURS)
    minutes = int((EVENT_DURATION_HOURS - hours) * 60)
    end_datetime = start_datetime + timedelta(hours=hours, minutes=minutes)
    
    # Format dates for ICS (format: YYYYMMDDTHHMMSS)
    dtstart = start_datetime.strftime("%Y%m%dT%H%M%S")
    dtend = end_datetime.strftime("%Y%m%dT%H%M%S")
    dtstamp = datetime.now().strftime("%Y%m%dT%H%M%S")  # Current timestamp for when file was created
    
    # Create unique ID for the event
    uid = f"christmas-social-{start_datetime.strftime('%Y%m%d')}@kcl-physics"
    
    # Create ICS content
    # METHOD:REQUEST makes it appear as a calendar invitation in email clients
    # Recipients can accept it to automatically add to their calendar
    ics_content = f"""BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//KCL Physics Societies//Christmas Social//EN
CALSCALE:GREGORIAN
METHOD:REQUEST
BEGIN:VEVENT
UID:{uid}
DTSTAMP:{dtstamp}
DTSTART:{dtstart}
DTEND:{dtend}
SUMMARY:{EVENT_TITLE}
DESCRIPTION:{EVENT_DESCRIPTION.replace(chr(10), '\\n')}
LOCATION:{EVENT_LOCATION}
ORGANIZER;CN=KCL Physics Societies:MAILTO:{EVENT_ORGANIZER_EMAIL}
STATUS:CONFIRMED
SEQUENCE:0
BEGIN:VALARM
TRIGGER:-PT1H
ACTION:DISPLAY
DESCRIPTION:Reminder: Christmas Social starts in 1 hour!
END:VALARM
END:VEVENT
END:VCALENDAR"""
    
    # Write to file
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(ics_content)
    
    print(f"✅ Calendar file created: {OUTPUT_FILE}")
    print(f"\n📅 Event Details:")
    print(f"   Title: {EVENT_TITLE}")
    print(f"   Date: {start_datetime.strftime('%A, %B %d, %Y')}")
    print(f"   Time: {start_datetime.strftime('%I:%M %p')} - {end_datetime.strftime('%I:%M %p')}")
    print(f"   Location: {EVENT_LOCATION}")
    print(f"\n💡 You can attach this file to your emails so recipients can add it to their calendar")
    print(f"   File path: {os.path.abspath(OUTPUT_FILE)}")
    
    return OUTPUT_FILE

if __name__ == "__main__":
    print("📅 Creating calendar file for Christmas Social event...")
    print("\n⚠️  Please update the event details in this script before running:")
    print("   - EVENT_START_DATE")
    print("   - EVENT_START_TIME")
    print("   - EVENT_LOCATION")
    print("   - EVENT_DURATION_HOURS")
    print("   - EVENT_ORGANIZER_EMAIL")
    print()
    
    create_ics_file()

