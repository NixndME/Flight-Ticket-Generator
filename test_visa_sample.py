#!/usr/bin/env python3
"""Generate a realistic visa application sample"""

import sys
sys.path.insert(0, '/home/claude/flight-ticket-generator')

from app import create_flight_ticket_pdf, generate_pnr, generate_booking_ref, generate_ticket_number
from datetime import datetime

# Realistic visa application scenario - India to USA
test_data = {
    'passenger_name': 'Aswath Kumar',
    'email': 'aswath.kumar@example.com',
    'phone': '+91-98765-43210',
    'passport': 'L8765432',
    'from_city': 'Chennai',
    'from_airport': 'MAA - Chennai International Airport',
    'to_city': 'San Francisco',
    'to_airport': 'SFO - San Francisco International',
    'departure_date': '2025-03-20',
    'departure_time': '02:15',
    'arrival_time': '08:45',
    'flight_number': 'AI173',
    'travel_class': 'Economy',
    'seat': '',  # No seat assigned
    'booking_ref': generate_booking_ref(),
    'pnr': generate_pnr(),
    'ticket_number': generate_ticket_number(),
    'booking_date': datetime.now().strftime('%Y-%m-%d')
}

print("Generating realistic VISA application sample...")
print(f"Route: {test_data['from_city']} → {test_data['to_city']}")
print(f"Passenger: {test_data['passenger_name']}")
print(f"Booking Ref: {test_data['booking_ref']}")

try:
    pdf_buffer = create_flight_ticket_pdf(test_data)
    
    output_path = '/mnt/user-data/outputs/visa_sample_ticket.pdf'
    with open(output_path, 'wb') as f:
        f.write(pdf_buffer.getvalue())
    
    print(f"\n✅ Visa sample ticket generated!")
    print(f"   Saved to: {output_path}")
    
except Exception as e:
    print(f"\n❌ ERROR: {str(e)}")
    import traceback
    traceback.print_exc()
