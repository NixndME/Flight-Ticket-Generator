# Flight Ticket Generator

A professional web application that generates realistic flight booking confirmation PDFs for visa application purposes.

## Features

- 🎫 Generate professional-looking flight tickets
- 📝 Complete passenger and flight information forms
- 🔒 Automatically generated booking references, PNRs, and ticket numbers
- 📄 High-quality PDF output suitable for visa applications
- 🐳 Docker-ready for easy deployment
- 📱 Responsive design for mobile and desktop

## Screenshot Preview

The application generates PDFs with:
- Booking confirmation header with reference numbers
- Passenger information (name, email, phone, passport)
- Flight details (departure/arrival cities, airports, times)
- Ticket information (ticket number, status)
- Professional formatting and layout

## Quick Start with Docker

### Option 1: Using Docker Compose (Recommended)

```bash
cd flight-ticket-generator
docker-compose up --build
```

### Option 2: Using Docker directly

```bash
cd flight-ticket-generator
docker build -t flight-ticket-generator .
docker run -p 5000:5000 flight-ticket-generator
```

Access the application at: **http://localhost:5000**

## Manual Installation (Without Docker)

```bash
cd flight-ticket-generator

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

Access the application at: **http://localhost:5000**

## Usage

1. **Fill in Passenger Information:**
   - Full name (as per passport)
   - Email address
   - Phone number
   - Passport number (optional)

2. **Fill in Flight Information:**
   - Departure city and airport
   - Arrival city and airport
   - Departure date and time
   - Arrival time
   - Flight number
   - Travel class (Economy, Premium Economy, Business, First Class)
   - Seat number (optional)

3. **Generate PDF:**
   - Click "Generate Flight Ticket PDF"
   - The PDF will automatically download

## PDF Features

The generated PDF includes:
- Professional header with airline-style branding
- Unique booking reference and PNR codes
- Computer-generated ticket number
- Booking date (automatically set to current date)
- Complete passenger details
- Detailed flight information with visual formatting
- Confirmed status indicator
- Important travel information notes
- Footer with generation timestamp

## Important Notes

⚠️ **Disclaimer**: This tool generates computer-generated flight booking confirmations for visa application purposes only. Always ensure:
- All information matches your actual travel plans
- You have valid bookings with airlines
- You verify all details before submission
- You comply with local laws and visa requirements

## Technical Stack

- **Backend**: Flask (Python)
- **PDF Generation**: ReportLab
- **Frontend**: HTML5, CSS3, JavaScript
- **Deployment**: Docker, Docker Compose

## File Structure

```
flight-ticket-generator/
├── app.py                  # Main Flask application
├── templates/
│   └── index.html         # Web interface
├── requirements.txt        # Python dependencies
├── Dockerfile             # Docker configuration
├── docker-compose.yml     # Docker Compose configuration
└── README.md              # This file
```

## Customization

You can customize the PDF appearance by modifying the `create_flight_ticket_pdf()` function in `app.py`:
- Change colors (header_color, accent_color, etc.)
- Modify layout and spacing
- Add airline logos or additional fields
- Adjust fonts and font sizes

## Stopping the Application

### With Docker Compose:
```bash
docker-compose down
```

### With Docker:
```bash
docker stop flight-ticket-generator
docker rm flight-ticket-generator
```

## Support

For issues or questions, please ensure you're using the latest version of Docker and Python 3.11+.

## License

This tool is provided as-is for educational and legitimate visa application purposes only.
