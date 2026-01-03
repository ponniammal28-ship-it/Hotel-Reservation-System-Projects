#!/bin/bash
# Hotel Reservation System - Quick Start Guide

echo "Hotel Reservation System - Setup & Usage"
echo "=========================================="
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "Python 3 is required. Please install Python 3.7 or higher."
    exit 1
fi

echo "Python version:"
python3 --version
echo ""

echo "Available Scripts:"
echo "1. python demo.py     - Run demonstration with sample hotel"
echo "2. python main.py     - Launch interactive user interface"
echo "3. python tests.py    - Run unit tests"
echo ""

echo "Quick Examples:"
echo "=============="
echo ""
echo "Example 1: Run the demo"
echo "  $ python demo.py"
echo ""
echo "Example 2: Launch interactive menu"
echo "  $ python main.py"
echo ""
echo "Example 3: Run tests"
echo "  $ python tests.py"
echo ""

echo "Example 4: Use in Python code"
echo "  $ python3"
echo "  >>> from reservation_manager import ReservationManager"
echo "  >>> from models import RoomType"
echo "  >>> from datetime import datetime, timedelta"
echo "  >>> manager = ReservationManager()"
echo "  >>> manager.add_room('101', RoomType.STANDARD, 79.99, 2)"
echo "  >>> check_in = datetime.now() + timedelta(days=1)"
echo "  >>> check_out = check_in + timedelta(days=3)"
echo "  >>> available = manager.search_rooms(check_in, check_out)"
echo ""

echo "File Structure:"
echo "==============="
echo "models.py              - Data models (Room, Booking, Payment)"
echo "database.py            - JSON-based persistence layer"
echo "reservation_manager.py - Business logic and operations"
echo "main.py               - Interactive CLI interface"
echo "demo.py               - Feature demonstration script"
echo "tests.py              - Unit tests (14 tests)"
echo "hotel_data/           - Auto-created data directory"
echo "  ├── rooms.json"
echo "  ├── bookings.json"
echo "  └── payments.json"
echo ""

echo "Features:"
echo "========="
echo "✓ Search rooms by date, type, budget, occupancy"
echo "✓ Make, confirm, and cancel bookings"
echo "✓ Process payments with multiple methods"
echo "✓ View booking details and history"
echo "✓ Generate occupancy and revenue reports"
echo "✓ Room categories: Standard, Deluxe, Suite"
echo "✓ File-based data persistence with JSON"
echo "✓ Complete OOP design with proper error handling"
echo ""

echo "Requirements:"
echo "============="
echo "✓ Python 3.7+"
echo "✓ No external dependencies (uses standard library)"
echo ""

echo "Setup complete! Run 'python demo.py' to get started."
