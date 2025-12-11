"""
Flask backend for QR code door entry system
"""
from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
import json
import os
import sys
from datetime import datetime
from pathlib import Path

# Add zoho_mail_standalone to path for email functionality
sys.path.insert(0, str(Path(__file__).parent / 'zoho_mail_standalone'))

app = Flask(__name__)
CORS(app)

# Configuration
PARTICIPANTS_DB = "participants_db.json"
QR_CODES_DIR = "qr_codes"

def load_participants_db():
    """Load participants database"""
    if os.path.exists(PARTICIPANTS_DB):
        with open(PARTICIPANTS_DB, 'r') as f:
            return json.load(f)
    return {}

def save_participants_db(db):
    """Save participants database"""
    with open(PARTICIPANTS_DB, 'w') as f:
        json.dump(db, f, indent=2)

@app.route('/super-secret')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/api/scan', methods=['POST'])
def scan_qr_code():
    """Handle QR code scan"""
    try:
        data = request.get_json()
        qr_data = data.get('qr_data', '')
        
        if not qr_data:
            return jsonify({
                'success': False,
                'message': 'No QR code data provided',
                'status': 'error'
            }), 400
        
        # Parse QR code data
        try:
            participant_info = json.loads(qr_data)
            participant_id = participant_info.get('id')
        except json.JSONDecodeError:
            return jsonify({
                'success': False,
                'message': 'Invalid QR code format',
                'status': 'error'
            }), 400
        
        # Load database
        db = load_participants_db()
        
        if participant_id not in db:
            return jsonify({
                'success': False,
                'message': 'Participant not found in database',
                'status': 'error',
                'color': 'red'
            }), 404
        
        participant = db[participant_id]
        
        # Check if already checked in
        if participant.get('checked_in', False):
            return jsonify({
                'success': True,
                'message': f"{participant['name']} is already checked in",
                'status': 'already_checked_in',
                'participant': {
                    'name': participant['name'],
                    'email': participant['email'],
                    'check_in_time': participant.get('check_in_time')
                },
                'color': 'yellow'
            }), 200
        
        # Check in participant
        participant['checked_in'] = True
        participant['check_in_time'] = datetime.now().isoformat()
        db[participant_id] = participant
        save_participants_db(db)
        
        return jsonify({
            'success': True,
            'message': f"Welcome {participant['name']}! Check-in successful.",
            'status': 'checked_in',
            'participant': {
                'name': participant['name'],
                'email': participant['email'],
                'check_in_time': participant['check_in_time']
            },
            'color': 'green'
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error processing scan: {str(e)}',
            'status': 'error',
            'color': 'red'
        }), 500

@app.route('/api/participants', methods=['GET'])
def get_participants():
    """Get all participants with their check-in status"""
    try:
        db = load_participants_db()
        
        # Convert to list and add status
        participants = []
        for participant_id, participant in db.items():
            participants.append({
                'id': participant_id,
                'name': participant.get('name', 'Unknown'),
                'email': participant.get('email', ''),
                'checked_in': participant.get('checked_in', False),
                'check_in_time': participant.get('check_in_time')
            })
        
        # Sort by check-in status and name
        participants.sort(key=lambda x: (not x['checked_in'], x['name']))
        
        return jsonify({
            'success': True,
            'participants': participants,
            'total': len(participants),
            'checked_in': sum(1 for p in participants if p['checked_in'])
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error loading participants: {str(e)}'
        }), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get statistics about check-ins"""
    try:
        db = load_participants_db()
        
        total = len(db)
        checked_in = sum(1 for p in db.values() if p.get('checked_in', False))
        not_checked_in = total - checked_in
        
        return jsonify({
            'success': True,
            'total': total,
            'checked_in': checked_in,
            'not_checked_in': not_checked_in,
            'percentage': round((checked_in / total * 100) if total > 0 else 0, 1)
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error loading stats: {str(e)}'
        }), 500

@app.route('/qr_codes/<path:filename>')
def serve_qr_code(filename):
    """Serve QR code images"""
    return send_from_directory(QR_CODES_DIR, filename)

@app.route('/api/send-festive-email/<participant_id>', methods=['POST'])
def send_festive_email(participant_id):
    """Send festive Christmas email to a participant via Zoho Mail"""
    try:
        db = load_participants_db()
        
        if participant_id not in db:
            return jsonify({
                'success': False,
                'message': 'Participant not found'
            }), 404
        
        participant = db[participant_id]
        
        # Only import and use Zoho services if available
        try:
            from zoho_mail_standalone.mail_service import send_mail_with_files
            from zoho_mail_standalone.auth import load_tokens_from_store, get_account_id
            
            # Load tokens
            load_tokens_from_store()
            get_account_id()
            
            # Build festive email
            from send_festive_emails import build_email_content, FLASK_SERVER_URL
            
            name = participant.get('name', 'Participant')
            email = participant.get('email', '')
            
            if not email:
                return jsonify({
                    'success': False,
                    'message': 'Participant has no email address'
                }), 400
            
            # Get QR code URL
            qr_code_url = f"{FLASK_SERVER_URL}/qr_codes/{participant_id}.png"
            
            # Build email content
            subject, body = build_email_content(name, qr_code_url)
            
            # Send via Zoho Mail
            response, _ = send_mail_with_files(
                body=body,
                subject=subject,
                to_address=email,
                attachment_paths=None,
            )
            
            return jsonify({
                'success': True,
                'message': f'Email sent to {email}',
                'participant_name': name
            }), 200
            
        except ImportError:
            return jsonify({
                'success': False,
                'message': 'Zoho Mail service not configured. Set up .env file in zoho_mail_standalone/ folder'
            }), 503
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Error sending email: {str(e)}'
            }), 500
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error: {str(e)}'
        }), 500

if __name__ == '__main__':
    # Ensure directories exist
    Path(QR_CODES_DIR).mkdir(parents=True, exist_ok=True)
    
    print("🚀 Starting Flask server...")
    print("📱 Access the application at http://localhost:5111")
    app.run(debug=True, host='0.0.0.0', port=5111)

