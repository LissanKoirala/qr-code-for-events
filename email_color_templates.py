"""
Email template examples and color schemes for customization

Edit send_festive_emails.py and replace the build_email_content() function
with one of these templates to customize the email appearance.
"""

# ═══════════════════════════════════════════════════════════════════════════
# TEMPLATE 1: Classic Christmas (Default)
# Colors: Dark Navy + Red + Green gradient
# ═══════════════════════════════════════════════════════════════════════════

CLASSIC_CHRISTMAS = """
def build_email_content(name: str, qr_code_url: str) -> Tuple[str, str]:
    recipient_name = name.split(' ')[0] if name else 'there'
    
    subject = f"🎄 Your Invitation: Christmas Social"
    
    body = '''
    <html>
      <body style="margin:0;padding:0;background-color:#0a1f2e;">
        <table role="presentation" width="100%" cellspacing="0" cellpadding="0">
          <tr>
            <td align="center">
              <table role="presentation" width="640" cellspacing="0" cellpadding="0" style="background-color:#0f2438;border-radius:20px;">
                <!-- Header with Christmas gradient: Navy -> Red -> Green -->
                <tr>
                  <td style="background:linear-gradient(130deg,#0f2438 0%,#c41e3a 50%,#228b22 100%);padding:32px;">
                    <h1 style="color:#ffffff;margin:0 0 12px;font-size:48px;">🎄 Congratulations!</h1>
                    <p style="color:#ffffff;margin:0;font-size:24px;">You're invited to the Christmas Social</p>
                  </td>
                </tr>
              </table>
            </td>
          </tr>
        </table>
      </body>
    </html>
    '''
    
    return subject, body
"""


# ═══════════════════════════════════════════════════════════════════════════
# TEMPLATE 2: Winter Wonderland (Cool Blues)
# Colors: Icy blue theme with white and silver
# ═══════════════════════════════════════════════════════════════════════════

WINTER_WONDERLAND = """
Background colors:
  - #e8f4f8 (light icy blue background)
  - #1e5f7a (dark blue for cards)
  - #00a8cc (bright cyan for accents)
  - #ffffff (snow white text)
  
Gradient header:
  linear-gradient(130deg,#1e5f7a 0%,#00a8cc 50%,#6dd5ed 100%)
  
Use these colors for a cool, winter-themed email
"""


# ═══════════════════════════════════════════════════════════════════════════
# TEMPLATE 3: Warm & Cozy (Burgundy & Gold)
# Colors: Warm burgundy, cream, and gold accents
# ═══════════════════════════════════════════════════════════════════════════

WARM_COZY = """
Background colors:
  - #faf7f2 (cream background)
  - #5d2f23 (warm burgundy for cards)
  - #d4a574 (gold/tan for accents)
  - #2d1810 (dark brown for text)
  
Gradient header:
  linear-gradient(130deg,#5d2f23 0%,#8b3a2d 50%,#d4a574 100%)
  
Use these colors for a warm, cozy Christmas feel
"""


# ═══════════════════════════════════════════════════════════════════════════
# TEMPLATE 4: Modern Minimalist (Black & White)
# Colors: Simple black, white, and single accent color
# ═══════════════════════════════════════════════════════════════════════════

MODERN_MINIMALIST = """
Background colors:
  - #f5f5f5 (light gray background)
  - #ffffff (white cards)
  - #000000 (black text)
  - #ff0000 (red accent - one color only)
  
Gradient header:
  linear-gradient(130deg,#000000 0%,#333333 100%)
  
Use single red color for accents:
  - QR code border: #ff0000
  - Links: #ff0000
  - Important text: #ff0000
"""


# ═══════════════════════════════════════════════════════════════════════════
# TEMPLATE 5: Festive Rainbow (Multicolor)
# Colors: Multiple festive colors - bright and cheerful
# ═══════════════════════════════════════════════════════════════════════════

FESTIVE_RAINBOW = """
Use different colors for different sections:
  - Red: #ff0000 or #c41e3a (dominant)
  - Green: #00b050 or #228b22 (festive green)
  - Gold: #ffc000 (accents)
  - Silver: #c0c0c0 (borders)
  - Blue: #0070c0 (secondary)
  
Gradient header:
  linear-gradient(90deg,#c41e3a 0%,#ffc000 25%,#00b050 50%,#ffc000 75%,#c41e3a 100%)
"""


# ═══════════════════════════════════════════════════════════════════════════
# HOW TO CUSTOMIZE
# ═══════════════════════════════════════════════════════════════════════════

CUSTOMIZATION_GUIDE = """
STEP 1: Choose a color palette from above

STEP 2: Open send_festive_emails.py

STEP 3: Find the build_email_content() function

STEP 4: Replace color values:
  Example:
  OLD: background-color:#0a1f2e;
  NEW: background-color:#e8f4f8;

STEP 5: Test with --limit 1:
  python send_festive_emails.py --limit 1

STEP 6: Review the email and adjust colors if needed

STEP 7: Send to all participants when happy with design


KEY COLORS TO CHANGE:
─────────────────────

1. Main background:
   style="background-color:#0a1f2e;"
   
2. Card background:
   style="background-color:#0f2438;"
   
3. Header gradient:
   style="background:linear-gradient(130deg,#0f2438 0%,#c41e3a 50%,#228b22 100%);"
   
4. Event details box:
   style="background-color:#133c55;"
   
5. Instructions box:
   style="background-color:#1a3a47;"
   
6. Accent colors (text, borders, links):
   color:#7cffea;     (cyan accents)
   color:#c41e3a;     (red accents)
   color:#228b22;     (green accents)


TESTING COLORS:
───────────────

1. Create a test email:
   python send_festive_emails.py --limit 1

2. Check colors in your email client:
   - Background too dark?
   - Text readable?
   - Gradient looks good?
   - Accent colors pop?

3. Adjust and try again

4. When satisfied, send to all:
   python send_festive_emails.py
"""


# ═══════════════════════════════════════════════════════════════════════════
# QUICK COLOR REFERENCE
# ═══════════════════════════════════════════════════════════════════════════

COLOR_REFERENCE = """
COMMON CHRISTMAS COLORS:
────────────────────────

Reds:
  - #c41e3a (Crimson - Default)
  - #ff0000 (Pure Red)
  - #8b0000 (Dark Red)
  - #dc143c (Crimson alternative)

Greens:
  - #228b22 (Forest Green - Default)
  - #00b050 (Bright Green)
  - #006400 (Dark Green)
  - #32cd32 (Lime Green)

Golds/Yellows:
  - #ffc000 (Gold)
  - #ffd700 (Gold alternative)
  - #ffa500 (Orange)
  - #ffcc00 (Yellow-Gold)

Blues/Cyans:
  - #7cffea (Cyan - Default accent)
  - #00a8cc (Bright Cyan)
  - #0070c0 (Blue)
  - #4b8dff (Light Blue)

Whites/Silvers:
  - #ffffff (Pure White)
  - #f5f5ff (Off-white)
  - #e5e5e5 (Light Gray)
  - #c0c0c0 (Silver)

Dark Neutrals:
  - #0a1f2e (Dark Navy - Default)
  - #0f2438 (Navy - Default)
  - #000000 (Pure Black)
  - #1a1a1a (Almost Black)


COLOR COMBINATION IDEAS:
────────────────────────

Classic Christmas:
  Header:     Crimson (#c41e3a) + Forest Green (#228b22)
  Accents:    Gold (#ffc000)
  
Winter Snow:
  Header:     Dark Blue (#1e5f7a) + Cyan (#00a8cc)
  Accents:    White (#ffffff)
  
Warm & Cozy:
  Header:     Burgundy (#5d2f23) + Gold (#d4a574)
  Accents:    Tan (#c4a57b)
  
Festive Fun:
  Header:     Rainbow gradient
  Accents:    Multiple colors for different sections
"""


if __name__ == "__main__":
    print("Email Template Examples and Color Schemes")
    print("=" * 70)
    print("\n1. CHRISTMAS COLOR PALETTES:")
    print("-" * 70)
    print("\nCLASSIC CHRISTMAS (Default):")
    print("- Navy + Crimson Red + Forest Green")
    print("\nWINTER WONDERLAND:")
    print("- Icy blues and white")
    print("\nWARM & COZY:")
    print("- Burgundy and gold")
    print("\nMODERN MINIMALIST:")
    print("- Black and white with red accents")
    print("\nFESTIVE RAINBOW:")
    print("- Multiple festive colors")
    
    print("\n2. CUSTOMIZATION STEPS:")
    print("-" * 70)
    print("""
1. Choose a template above
2. Open send_festive_emails.py
3. Find build_email_content() function
4. Replace color values
5. Test with: python send_festive_emails.py --limit 1
6. Review email and adjust
7. Send to all when happy
    """)
    
    print("\n3. KEY COLORS TO CHANGE:")
    print("-" * 70)
    print("""
- background-color:  (main background)
- background:        (gradients)
- color:             (text, accents)
- border:            (lines, borders)
    """)
