from flask import Flask, render_template, request, send_file, jsonify, make_response
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, black, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime, timedelta
import io
import random
import string

app = Flask(__name__)

# Add CORS headers to all responses
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

def generate_pnr():
    """Generate a random PNR code"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))

def generate_booking_ref():
    """Generate a booking reference"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

def generate_ticket_number():
    """Generate a ticket number"""
    return ''.join(random.choices(string.digits, k=13))

def create_flight_ticket_pdf(data):
    """Generate a professional, production-ready flight ticket PDF"""
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    
    # Professional color scheme
    primary_blue = HexColor('#003580')      # Deep professional blue
    accent_blue = HexColor('#0071c2')       # Lighter blue
    success_green = HexColor('#008009')     # Confirmation green
    bg_light = HexColor('#f8f9fa')          # Very light gray
    text_dark = HexColor('#1a1a1a')         # Near black
    text_medium = HexColor('#4a4a4a')       # Medium gray
    border_gray = HexColor('#d1d5db')       # Light border
    
    margin = 40
    content_width = width - (2 * margin)
    
    # ==================== HEADER SECTION ====================
    # Main header bar
    c.setFillColor(primary_blue)
    c.rect(0, height - 85, width, 85, fill=True, stroke=False)
    
    # Title
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 28)
    c.drawCentredString(width/2, height - 40, "E-TICKET ITINERARY")
    c.setFont("Helvetica", 11)
    c.drawCentredString(width/2, height - 60, "Electronic Ticket Confirmation")
    
    # ==================== BOOKING REFERENCE SECTION ====================
    y = height - 110
    
    # Reference box with border
    box_height = 75
    c.setStrokeColor(border_gray)
    c.setLineWidth(1.5)
    c.setFillColor(bg_light)
    c.roundRect(margin, y - box_height, content_width, box_height, 5, fill=True, stroke=True)
    
    # Content in three columns
    col1_x = margin + 20
    col2_x = margin + (content_width / 3)
    col3_x = margin + (2 * content_width / 3)
    
    label_y = y - 25
    value_y = y - 50
    
    # Column 1: Booking Reference
    c.setFillColor(text_medium)
    c.setFont("Helvetica", 9)
    c.drawString(col1_x, label_y, "BOOKING REFERENCE")
    c.setFillColor(text_dark)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(col1_x, value_y, data['booking_ref'])
    
    # Column 2: PNR
    c.setFillColor(text_medium)
    c.setFont("Helvetica", 9)
    c.drawString(col2_x, label_y, "PNR NUMBER")
    c.setFillColor(text_dark)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(col2_x, value_y, data['pnr'])
    
    # Column 3: Issue Date
    c.setFillColor(text_medium)
    c.setFont("Helvetica", 9)
    c.drawString(col3_x, label_y, "ISSUE DATE")
    c.setFillColor(text_dark)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(col3_x, value_y, data['booking_date'])
    
    # ==================== PASSENGER DETAILS SECTION ====================
    y = y - box_height - 25
    
    # Section header
    c.setFillColor(primary_blue)
    c.setFont("Helvetica-Bold", 13)
    c.drawString(margin, y, "PASSENGER DETAILS")
    
    y -= 8
    c.setLineWidth(2)
    c.setStrokeColor(primary_blue)
    c.line(margin, y, margin + 150, y)
    
    y -= 25
    
    # Passenger info box
    box_height = 90 if data.get('passport') else 75
    c.setStrokeColor(border_gray)
    c.setLineWidth(1)
    c.setFillColor(white)
    c.roundRect(margin, y - box_height, content_width, box_height, 5, fill=True, stroke=True)
    
    # Passenger details with clean layout
    detail_y = y - 22
    left_x = margin + 20
    
    c.setFillColor(text_medium)
    c.setFont("Helvetica", 10)
    c.drawString(left_x, detail_y, "Passenger Name:")
    c.setFillColor(text_dark)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(left_x + 120, detail_y, data['passenger_name'].upper())
    
    detail_y -= 20
    c.setFillColor(text_medium)
    c.setFont("Helvetica", 10)
    c.drawString(left_x, detail_y, "Email Address:")
    c.setFillColor(text_dark)
    c.setFont("Helvetica", 11)
    c.drawString(left_x + 120, detail_y, data['email'])
    
    detail_y -= 20
    c.setFillColor(text_medium)
    c.setFont("Helvetica", 10)
    c.drawString(left_x, detail_y, "Contact Number:")
    c.setFillColor(text_dark)
    c.setFont("Helvetica", 11)
    c.drawString(left_x + 120, detail_y, data['phone'])
    
    if data.get('passport'):
        detail_y -= 20
        c.setFillColor(text_medium)
        c.setFont("Helvetica", 10)
        c.drawString(left_x, detail_y, "Passport Number:")
        c.setFillColor(text_dark)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(left_x + 120, detail_y, data['passport'])
    
    # ==================== FLIGHT ITINERARY SECTION ====================
    y = y - box_height - 25
    
    # Section header
    c.setFillColor(primary_blue)
    c.setFont("Helvetica-Bold", 13)
    c.drawString(margin, y, "FLIGHT ITINERARY")
    
    y -= 8
    c.setLineWidth(2)
    c.setStrokeColor(primary_blue)
    c.line(margin, y, margin + 150, y)
    
    y -= 25
    
    # Flight info box
    box_height = 140
    c.setStrokeColor(border_gray)
    c.setLineWidth(1.5)
    c.setFillColor(white)
    c.roundRect(margin, y - box_height, content_width, box_height, 5, fill=True, stroke=True)
    
    # Flight route - centered visual
    route_y = y - 35
    center_x = width / 2
    
    # Departure city
    c.setFillColor(text_dark)
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(center_x - 150, route_y, data['from_city'].upper())
    c.setFont("Helvetica", 9)
    c.setFillColor(text_medium)
    c.drawCentredString(center_x - 150, route_y - 15, data['from_airport'])
    
    # Arrow with plane icon
    c.setFillColor(accent_blue)
    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(center_x, route_y - 5, "✈")
    c.setStrokeColor(accent_blue)
    c.setLineWidth(2)
    c.line(center_x - 80, route_y - 5, center_x - 15, route_y - 5)
    c.line(center_x + 15, route_y - 5, center_x + 80, route_y - 5)
    
    # Arrival city
    c.setFillColor(text_dark)
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(center_x + 150, route_y, data['to_city'].upper())
    c.setFont("Helvetica", 9)
    c.setFillColor(text_medium)
    c.drawCentredString(center_x + 150, route_y - 15, data['to_airport'])
    
    # Flight details grid
    detail_y = y - 75
    
    # Row 1: Date and Times
    c.setFillColor(text_medium)
    c.setFont("Helvetica", 9)
    c.drawString(margin + 20, detail_y, "DEPARTURE DATE")
    c.drawString(margin + 180, detail_y, "DEPARTURE TIME")
    c.drawString(margin + 340, detail_y, "ARRIVAL TIME")
    
    detail_y -= 18
    c.setFillColor(text_dark)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(margin + 20, detail_y, data['departure_date'])
    c.drawString(margin + 180, detail_y, data['departure_time'])
    c.drawString(margin + 340, detail_y, data['arrival_time'])
    
    # Row 2: Flight details
    detail_y -= 30
    c.setFillColor(text_medium)
    c.setFont("Helvetica", 9)
    c.drawString(margin + 20, detail_y, "FLIGHT NUMBER")
    c.drawString(margin + 180, detail_y, "CLASS")
    c.drawString(margin + 340, detail_y, "SEAT")
    
    detail_y -= 18
    c.setFillColor(text_dark)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(margin + 20, detail_y, data['flight_number'])
    c.drawString(margin + 180, detail_y, data['travel_class'].upper())
    seat_text = data.get('seat', 'To be assigned')
    c.drawString(margin + 340, detail_y, seat_text)
    
    # ==================== TICKET INFORMATION SECTION ====================
    y = y - box_height - 25
    
    # Section header
    c.setFillColor(primary_blue)
    c.setFont("Helvetica-Bold", 13)
    c.drawString(margin, y, "TICKET INFORMATION")
    
    y -= 8
    c.setLineWidth(2)
    c.setStrokeColor(primary_blue)
    c.line(margin, y, margin + 150, y)
    
    y -= 25
    
    # Ticket box
    box_height = 60
    c.setStrokeColor(success_green)
    c.setLineWidth(1.5)
    c.setFillColor(HexColor('#f0f9f0'))
    c.roundRect(margin, y - box_height, content_width, box_height, 5, fill=True, stroke=True)
    
    # Ticket details
    detail_y = y - 25
    
    c.setFillColor(text_medium)
    c.setFont("Helvetica", 10)
    c.drawString(margin + 20, detail_y, "E-Ticket Number:")
    c.setFillColor(text_dark)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(margin + 140, detail_y, data['ticket_number'])
    
    # Status badge
    c.setFillColor(success_green)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(margin + 380, detail_y, "STATUS: CONFIRMED")
    
    # ==================== IMPORTANT NOTES SECTION ====================
    y = y - box_height - 25
    
    # Section header
    c.setFillColor(primary_blue)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(margin, y, "IMPORTANT INFORMATION")
    
    y -= 5
    c.setLineWidth(1)
    c.setStrokeColor(primary_blue)
    c.line(margin, y, margin + 130, y)
    
    y -= 18
    
    # Notes
    c.setFillColor(text_dark)
    c.setFont("Helvetica", 9)
    notes = [
        "• Please arrive at the airport at least 3 hours before international departure.",
        "• Valid passport and visa (if required) must be presented at check-in counter.",
        "• Baggage allowance and restrictions apply as per airline policy.",
        "• This is an electronic ticket. Please carry a printed or digital copy for reference.",
        "• Verify all flight details with your airline before departure."
    ]
    
    for note in notes:
        c.drawString(margin + 5, y, note)
        y -= 14
    
    # ==================== FOOTER ====================
    footer_height = 50
    c.setFillColor(bg_light)
    c.rect(0, 0, width, footer_height, fill=True, stroke=False)
    
    c.setFillColor(text_medium)
    c.setFont("Helvetica", 8)
    c.drawCentredString(width/2, 30, f"Document Generated: {datetime.now().strftime('%d %B %Y at %H:%M:%S UTC')}")
    c.setFont("Helvetica-Bold", 8)
    c.drawCentredString(width/2, 18, "This is a computer-generated e-ticket for visa application purposes.")
    c.setFont("Helvetica", 7)
    c.drawCentredString(width/2, 8, "Please confirm all travel arrangements with your airline prior to departure.")
    
    c.save()
    buffer.seek(0)
    return buffer

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    try:
        data = request.json
        
        # Validate required fields
        required_fields = ['passenger_name', 'email', 'phone', 'from_city', 'from_airport', 
                          'to_city', 'to_airport', 'departure_date', 'departure_time', 
                          'arrival_time', 'flight_number', 'travel_class']
        
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Generate random codes
        data['booking_ref'] = generate_booking_ref()
        data['pnr'] = generate_pnr()
        data['ticket_number'] = generate_ticket_number()
        data['booking_date'] = datetime.now().strftime('%Y-%m-%d')
        
        # Generate PDF
        pdf_buffer = create_flight_ticket_pdf(data)
        
        # Create filename
        filename = f'flight_ticket_{data["pnr"]}.pdf'
        
        # Return PDF with proper headers
        response = send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=filename
        )
        
        # Add CORS headers if needed
        response.headers['Access-Control-Allow-Origin'] = '*'
        response.headers['Content-Disposition'] = f'attachment; filename={filename}'
        
        return response
        
    except Exception as e:
        import traceback
        error_detail = traceback.format_exc()
        print(f"Error generating PDF: {error_detail}")
        return jsonify({'error': str(e), 'detail': error_detail}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
