#!/bin/bash

echo "🚀 Setting up QR Code Door Entry System..."
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

# Install dependencies
echo "📦 Installing Python dependencies..."
pip3 install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Set Outlook email credentials:"
echo "   export OUTLOOK_EMAIL='your-email@outlook.com'"
echo "   export OUTLOOK_PASSWORD='your-app-password'"
echo ""
echo "2. Generate QR codes and send emails:"
echo "   python3 generate_qr_codes.py"
echo ""
echo "3. Start the Flask server:"
echo "   python3 app.py"
echo ""
echo "4. Open http://localhost:5000 in your browser"

