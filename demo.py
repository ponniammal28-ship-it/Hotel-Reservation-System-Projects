"""
Hotel Reservation System - Demo Script
Initialize hotel with sample rooms and demonstrate functionality
"""

from datetime import datetime, timedelta
from reservation_manager import ReservationManager
from models import RoomType


def initialize_sample_hotel():
    """Initialize hotel with sample rooms"""
    manager = ReservationManager()
    
    # Clear existing data
    import os
    import shutil
    if os.path.exists('hotel_data'):
        shutil.rmtree('hotel_data')
    
    # Create new database
    manager = ReservationManager()
    
    # Add Standard rooms
    for i in range(101, 105):
        manager.add_room(
            room_id=str(i),
            room_type=RoomType.STANDARD,
            price_per_night=79.99,
            max_occupancy=2,
            amenities=["Free WiFi", "TV", "Bathroom"]
        )
    
    # Add Deluxe rooms
    for i in range(201, 204):
        manager.add_room(
            room_id=str(i),
            room_type=RoomType.DELUXE,
            price_per_night=129.99,
            max_occupancy=3,
            amenities=["Free WiFi", "Smart TV", "Mini Bar", "Balcony", "Premium Bathroom"]
        )
    
    # Add Suite rooms
    for i in range(301, 303):
        manager.add_room(
            room_id=str(i),
            room_type=RoomType.SUITE,
            price_per_night=199.99,
            max_occupancy=4,
            amenities=["Free WiFi", "Smart TV", "Full Bar", "Living Room", "Jacuzzi", "Concierge"]
        )
    
    print("✓ Hotel initialized with 9 rooms")
    return manager


def demo_search_and_booking():
    """Demonstrate search and booking functionality"""
    manager = ReservationManager()
    
    print("\n" + "="*60)
    print("DEMO: Search and Booking")
    print("="*60)
    
    # Search for available rooms
    check_in = datetime.now() + timedelta(days=1)
    check_out = check_in + timedelta(days=3)
    
    print(f"\nSearching for rooms from {check_in.date()} to {check_out.date()}...")
    available_rooms = manager.search_rooms(check_in, check_out)
    print(f"Found {len(available_rooms)} available rooms")
    
    # Make a booking
    print("\nMaking a booking...")
    booking = manager.make_booking(
        guest_name="John Doe",
        guest_email="john@example.com",
        room_id="201",
        check_in_date=check_in,
        check_out_date=check_out,
        num_guests=2
    )
    manager.confirm_booking(booking)
    
    print(f"✓ Booking confirmed: {booking.booking_id}")
    print(f"  Room: {booking.room.room_id} ({booking.room.room_type.value})")
    print(f"  Total Cost: ${booking.total_cost:.2f}")


def demo_payment():
    """Demonstrate payment processing"""
    manager = ReservationManager()
    
    print("\n" + "="*60)
    print("DEMO: Payment Processing")
    print("="*60)
    
    # Get first confirmed booking
    bookings = manager.db.get_active_bookings()
    if bookings:
        booking = bookings[0]
        print(f"\nProcessing payment for booking: {booking.booking_id}")
        
        payment = manager.process_payment(booking.booking_id, "Credit Card")
        
        print(f"✓ Payment successful!")
        print(f"  Payment ID: {payment.payment_id}")
        print(f"  Amount: ${payment.amount:.2f}")
        print(f"  Transaction ID: {payment.transaction_id}")


def demo_cancellation():
    """Demonstrate booking cancellation"""
    manager = ReservationManager()
    
    print("\n" + "="*60)
    print("DEMO: Booking Cancellation")
    print("="*60)
    
    # Create a new booking to cancel
    check_in = datetime.now() + timedelta(days=5)
    check_out = check_in + timedelta(days=2)
    
    booking = manager.make_booking(
        guest_name="Jane Smith",
        guest_email="jane@example.com",
        room_id="102",
        check_in_date=check_in,
        check_out_date=check_out,
        num_guests=1
    )
    manager.confirm_booking(booking)
    
    print(f"\nCreated booking: {booking.booking_id}")
    print(f"Status: {booking.status.value}")
    
    # Cancel it
    cancelled_booking = manager.cancel_booking(booking.booking_id)
    print(f"\n✓ Booking cancelled")
    print(f"  Booking ID: {booking.booking_id}")
    print(f"  Refund: ${booking.total_cost:.2f}")


def demo_guest_history():
    """Demonstrate guest reservation history"""
    manager = ReservationManager()
    
    print("\n" + "="*60)
    print("DEMO: Guest Reservation History")
    print("="*60)
    
    guest_email = "john@example.com"
    print(f"\nRetrieving bookings for: {guest_email}")
    
    bookings = manager.get_guest_bookings(guest_email)
    print(f"Found {len(bookings)} booking(s):\n")
    
    for booking in bookings:
        payments = manager.db.get_payments_by_booking(booking.booking_id)
        print(f"Booking ID: {booking.booking_id}")
        print(f"  Room: {booking.room.room_id} ({booking.room.room_type.value})")
        print(f"  Dates: {booking.check_in_date.date()} to {booking.check_out_date.date()}")
        print(f"  Status: {booking.status.value}")
        print(f"  Cost: ${booking.total_cost:.2f}")
        if payments:
            print(f"  Payments: {len(payments)} processed")
        print()


def demo_search_filters():
    """Demonstrate advanced search filters"""
    manager = ReservationManager()
    
    print("\n" + "="*60)
    print("DEMO: Advanced Search Filters")
    print("="*60)
    
    check_in = datetime.now() + timedelta(days=1)
    check_out = check_in + timedelta(days=3)
    
    # Search by budget
    print(f"\nSearching for rooms within $250 budget...")
    budget_rooms = manager.search_rooms_by_budget(check_in, check_out, 250)
    print(f"Found {len(budget_rooms)} room(s):")
    for room in budget_rooms:
        nights = (check_out - check_in).days
        cost = nights * room.price_per_night
        print(f"  {room.room_id} ({room.room_type.value}): ${cost:.2f}")
    
    # Search by occupancy
    print(f"\nSearching for rooms for 3 guests...")
    occupancy_rooms = manager.search_rooms_by_occupancy(check_in, check_out, 3)
    print(f"Found {len(occupancy_rooms)} room(s):")
    for room in occupancy_rooms:
        print(f"  {room.room_id} ({room.room_type.value}): Max {room.max_occupancy} guests")


def demo_occupancy_report():
    """Demonstrate occupancy reporting"""
    manager = ReservationManager()
    
    print("\n" + "="*60)
    print("DEMO: Occupancy Report")
    print("="*60)
    
    start_date = datetime.now()
    end_date = start_date + timedelta(days=30)
    
    report = manager.get_occupancy_report(start_date, end_date)
    
    print(f"\nOccupancy Report ({start_date.date()} to {end_date.date()})")
    print(f"Total Rooms: {report['total_rooms']}")
    print(f"Bookings: {report['bookings_in_period']}")
    print(f"Total Revenue: ${report['total_revenue']:.2f}")
    
    print("\nRevenue by Room Type:")
    revenue_by_type = manager.get_revenue_by_room_type()
    for room_type, revenue in revenue_by_type.items():
        print(f"  {room_type}: ${revenue:.2f}")


def main():
    """Run all demonstrations"""
    print("\n" + "="*60)
    print("HOTEL RESERVATION SYSTEM - DEMO")
    print("="*60)
    
    # Initialize hotel
    manager = initialize_sample_hotel()
    
    # Run demos
    demo_search_and_booking()
    demo_payment()
    demo_cancellation()
    demo_search_filters()
    demo_guest_history()
    demo_occupancy_report()
    
    print("\n" + "="*60)
    print("✓ DEMO COMPLETED")
    print("="*60)
    print("\nTo run the interactive UI, execute: python main.py")


if __name__ == "__main__":
    main()
