# Hotel Reservation System

A comprehensive hotel reservation system built with Object-Oriented Programming (OOP) principles and file-based persistence. The system allows users to search for available rooms, make bookings, manage reservations, and process payments.

## Features

### ✨ Core Features
- **Room Search**: Find available rooms by dates, room type, budget, and occupancy
- **Booking Management**: Create, confirm, and cancel reservations
- **Payment Processing**: Simulate payment transactions with multiple payment methods
- **Guest Management**: View booking history and reservation details
- **Room Categories**: Standard, Deluxe, and Suite rooms with different pricing and amenities
- **Availability Tracking**: Real-time room availability checking
- **Occupancy Reports**: Generate revenue and occupancy reports for date ranges

### 📊 Data Persistence
- File-based database using JSON (no SQL required)
- Automatic data backup and recovery
- Persistent storage of rooms, bookings, and payments

## Project Structure

```
Hotel-Reservation-System-Projects/
├── models.py              # Core data models (Room, Booking, Payment)
├── database.py            # File-based database operations
├── reservation_manager.py # Business logic and reservations
├── main.py               # Interactive CLI interface
├── demo.py               # Demo script with examples
├── tests.py              # Unit tests
├── hotel_data/           # Data files (auto-created)
│   ├── rooms.json
│   ├── bookings.json
│   └── payments.json
└── README.md             # This file
```

## Class Hierarchy

### Models

#### `RoomType` (Enum)
```
RoomType
├── STANDARD    ($79.99/night, 2 guests max)
├── DELUXE      ($129.99/night, 3 guests max)
└── SUITE       ($199.99/night, 4 guests max)
```

#### `Room`
- Represents a hotel room
- Properties: room_id, room_type, price_per_night, max_occupancy, amenities
- Methods: to_dict(), from_dict(), __str__()

#### `Booking`
- Represents a reservation
- Properties: booking_id, guest_name, guest_email, room, check_in_date, check_out_date, num_guests, status, total_cost
- Methods: _calculate_total_cost(), get_duration_days(), to_dict(), from_dict()

#### `BookingStatus` (Enum)
```
BookingStatus
├── CONFIRMED   (Booking is confirmed)
├── CANCELLED   (Booking is cancelled)
└── PENDING     (Awaiting confirmation)
```

#### `Payment`
- Represents a payment transaction
- Properties: payment_id, booking_id, amount, payment_method, status, payment_date, transaction_id
- Methods: to_dict(), from_dict(), __str__()

### Database Layer

#### `HotelDatabase`
Handles all file-based data persistence:
- Room operations: add_room(), get_all_rooms(), get_room_by_id(), get_rooms_by_type()
- Booking operations: add_booking(), get_all_bookings(), get_booking_by_id(), update_booking_status()
- Payment operations: add_payment(), get_all_payments(), get_payment_by_id()
- Availability: is_room_available(), get_available_rooms()

### Business Logic

#### `ReservationManager`
Core reservation and booking management:

**Search Operations:**
- `search_rooms(check_in, check_out, room_type)` - Search available rooms
- `search_rooms_by_budget(check_in, check_out, max_budget)` - Find rooms within budget
- `search_rooms_by_occupancy(check_in, check_out, num_guests)` - Find suitable rooms

**Booking Operations:**
- `make_booking(guest_name, guest_email, room_id, ...)` - Create new booking
- `confirm_booking(booking)` - Confirm and save booking
- `cancel_booking(booking_id)` - Cancel existing booking
- `get_booking_details(booking_id)` - Get booking information

**Payment Operations:**
- `process_payment(booking_id, payment_method)` - Process payment
- `get_payment_details(payment_id)` - Get payment information

**Guest Operations:**
- `get_guest_bookings(guest_email)` - Get all bookings for guest
- `get_guest_reservation_history(guest_email)` - Get complete history

**Reporting:**
- `get_occupancy_report(start_date, end_date)` - Generate occupancy report
- `get_revenue_by_room_type()` - Revenue breakdown by room type

## Usage

### Running the Interactive UI

```bash
python main.py
```

The interactive menu allows you to:
1. Search for available rooms
2. Make a booking
3. View booking details
4. Cancel a booking
5. Process payment
6. View your bookings
7. View all rooms
8. Add new rooms (admin)
9. Generate occupancy reports (admin)

### Running the Demo

```bash
python demo.py
```

Demonstrates all major features:
- Hotel initialization with sample rooms
- Room search and booking
- Payment processing
- Booking cancellation
- Advanced search filters
- Guest reservation history
- Occupancy reporting

### Running Tests

```bash
python tests.py
```

Comprehensive test suite covering:
- Model classes and data serialization
- Database operations
- Reservation manager functionality
- Booking validation
- Room availability checking

## Example Usage (Python)

```python
from reservation_manager import ReservationManager
from models import RoomType
from datetime import datetime, timedelta

# Initialize manager
manager = ReservationManager()

# Add rooms to hotel
manager.add_room(
		room_id="101",
		room_type=RoomType.STANDARD,
		price_per_night=79.99,
		max_occupancy=2,
		amenities=["WiFi", "TV", "Bathroom"]
)

# Search for available rooms
check_in = datetime.now() + timedelta(days=1)
check_out = check_in + timedelta(days=3)
available = manager.search_rooms(check_in, check_out)

# Make a booking
booking = manager.make_booking(
		guest_name="John Doe",
		guest_email="john@example.com",
		room_id="101",
		check_in_date=check_in,
		check_out_date=check_out,
		num_guests=2
)

# Confirm booking
manager.confirm_booking(booking)
print(f"Booking confirmed: {booking.booking_id}")
print(f"Total cost: ${booking.total_cost:.2f}")

# Process payment
payment = manager.process_payment(booking.booking_id, "Credit Card")
print(f"Payment successful: {payment.payment_id}")
print(f"Transaction ID: {payment.transaction_id}")

# Cancel booking if needed
manager.cancel_booking(booking.booking_id)

# Get booking details
details = manager.get_booking_details(booking.booking_id)
print(f"Status: {details.status.value}")
```

## Data Storage

### JSON File Structure

**rooms.json**
```json
[
	{
		"room_id": "101",
		"room_type": "Standard",
		"price_per_night": 79.99,
		"max_occupancy": 2,
		"amenities": ["WiFi", "TV", "Bathroom"]
	}
]
```

**bookings.json**
```json
[
	{
		"booking_id": "BK001",
		"guest_name": "John Doe",
		"guest_email": "john@example.com",
		"room": { ... },
		"check_in_date": "2025-12-31T00:00:00",
		"check_out_date": "2026-01-03T00:00:00",
		"num_guests": 2,
		"status": "Confirmed",
		"booking_date": "2025-12-30T15:30:00.123456",
		"total_cost": 240.0
	}
]
```

**payments.json**
```json
[
	{
		"payment_id": "PAY001",
		"booking_id": "BK001",
		"amount": 240.0,
		"payment_method": "Credit Card",
		"status": "Success",
		"payment_date": "2025-12-30T15:32:00.123456",
		"transaction_id": "A1B2C3D4E5F6"
	}
]
```

## Error Handling

The system includes comprehensive error handling:

- **ValueError**: Invalid booking parameters, room not found, unavailable dates
- **FileNotFoundError**: Database file issues
- **JSONDecodeError**: Corrupted data files

Example:
```python
try:
		manager.make_booking(...)
except ValueError as e:
		print(f"Booking error: {e}")
```

## Room Categories & Pricing

| Room Type | Price/Night | Max Guests | Amenities |
|-----------|------------|-----------|-----------|
| Standard | $79.99 | 2 | WiFi, TV, Bathroom |
| Deluxe | $129.99 | 3 | Standard + Mini Bar, Balcony, Premium Bathroom |
| Suite | $199.99 | 4 | Deluxe + Full Bar, Living Room, Jacuzzi, Concierge |

## Payment Methods

Supported payment methods:
- Credit Card
- Debit Card
- Net Banking
- Digital Wallet

## Advanced Features

### Smart Availability Checking
- Automatic conflict detection
- Prevents double-booking
- Handles date ranges correctly

### Revenue Reporting
- Total revenue calculation
- Revenue by room type breakdown
- Period-based occupancy analysis

### Guest Management
- Complete booking history
- Payment tracking per booking
- Email-based guest identification

## Performance Considerations

- File-based JSON storage suitable for up to 10,000+ bookings
- O(n) search complexity (linear), acceptable for typical hotel operations
- No indexing required for simple queries

## Future Enhancements

Potential improvements:
- Database migration to SQL (SQLite, PostgreSQL)
- Advanced reporting and analytics
- Email notification system
- Multi-property management
- Integration with payment gateways
- Web interface (Flask/Django)
- Mobile app support
- Loyalty program management

## Requirements

- Python 3.7+
- No external dependencies required
- Standard library only: json, os, datetime, enum, uuid

## License

This project is provided as-is for educational and commercial use.

## Contact & Support

For issues, suggestions, or contributions, please refer to the project documentation or create an issue in the repository.
# Hotel-Reservation-System-Projects
