#!/usr/bin/env python3
"""Test script to verify PDF generation functionality"""

import sys
sys.path.insert(0, '/home/claude/flight-ticket-generator')

from app import create_flight_ticket_pdf, generate_pnr, generate_booking_ref, generate_ticket_number
from datetime import datetime

# Sample data
test_data = {
    'passenger_name': 'John Doe',
    'email': 'john.doe@example.com',
    'phone': '+1-555-0123',
    'passport': 'A12345678',
    'from_city': 'New York',
    'from_airport': 'JFK - John F. Kennedy International',
    'to_city': 'London',
    'to_airport': 'LHR - London Heathrow',
    'departure_date': '2025-02-15',
    'departure_time': '14:30',
    'arrival_time': '20:45',
    'flight_number': 'BA117',
    'travel_class': 'Economy',
    'seat': '24A',
    'booking_ref': generate_booking_ref(),
    'pnr': generate_pnr(),
    'ticket_number': generate_ticket_number(),
    'booking_date': datetime.now().strftime('%Y-%m-%d')
}

print("Generating test PDF with the following data:")
for key, value in test_data.items():
    print(f"  {key}: {value}")

try:
    pdf_buffer = create_flight_ticket_pdf(test_data)
    
    # Save to file
    output_path = '/mnt/user-data/outputs/sample_flight_ticket.pdf'
    with open(output_path, 'wb') as f:
        f.write(pdf_buffer.getvalue())
    
    print(f"\n✅ SUCCESS! PDF generated and saved to: {output_path}")
    print(f"   File size: {len(pdf_buffer.getvalue())} bytes")
    
except Exception as e:
    print(f"\n❌ ERROR: {str(e)}")
    import traceback
    traceback.print_exc()
