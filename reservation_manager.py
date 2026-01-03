"""
Hotel Reservation System - Reservation Management
Core business logic for booking, cancellation, and search
"""

import uuid
from datetime import datetime
from models import Room, Booking, Payment, RoomType, BookingStatus
from database import HotelDatabase


class ReservationManager:
    """Manages all hotel reservations and bookings"""
    
    def __init__(self):
        """Initialize the reservation manager"""
        self.db = HotelDatabase()
    
    # ============== SEARCH OPERATIONS ==============
    
    def search_rooms(self, check_in_date, check_out_date, room_type=None):
        """
        Search for available rooms
        
        Args:
            check_in_date: Check-in date (datetime)
            check_out_date: Check-out date (datetime)
            room_type: Optional room type (RoomType enum)
            
        Returns:
            List of available Room objects
        """
        if check_out_date <= check_in_date:
            raise ValueError("Check-out date must be after check-in date")
        
        return self.db.get_available_rooms(check_in_date, check_out_date, room_type)
    
    def search_rooms_by_budget(self, check_in_date, check_out_date, max_budget):
        """
        Search for rooms within budget
        
        Args:
            check_in_date: Check-in date (datetime)
            check_out_date: Check-out date (datetime)
            max_budget: Maximum total budget
            
        Returns:
            List of affordable Room objects
        """
        available_rooms = self.search_rooms(check_in_date, check_out_date)
        nights = (check_out_date - check_in_date).days
        
        affordable_rooms = []
        for room in available_rooms:
            total_cost = nights * room.price_per_night
            if total_cost <= max_budget:
                affordable_rooms.append(room)
        
        return affordable_rooms
    
    def search_rooms_by_occupancy(self, check_in_date, check_out_date, num_guests):
        """
        Search for rooms that fit guest count
        
        Args:
            check_in_date: Check-in date (datetime)
            check_out_date: Check-out date (datetime)
            num_guests: Number of guests
            
        Returns:
            List of suitable Room objects
        """
        available_rooms = self.search_rooms(check_in_date, check_out_date)
        return [r for r in available_rooms if r.max_occupancy >= num_guests]
    
    # ============== BOOKING OPERATIONS ==============
    
    def make_booking(self, guest_name, guest_email, room_id, check_in_date, 
                     check_out_date, num_guests):
        """
        Create a new booking
        
        Args:
            guest_name: Name of the guest
            guest_email: Email of the guest
            room_id: ID of the room to book
            check_in_date: Check-in date (datetime)
            check_out_date: Check-out date (datetime)
            num_guests: Number of guests
            
        Returns:
            Booking object if successful
            
        Raises:
            ValueError: If booking details are invalid
        """
        # Validate booking details
        if num_guests <= 0:
            raise ValueError("Number of guests must be greater than 0")
        
        if check_out_date <= check_in_date:
            raise ValueError("Check-out date must be after check-in date")
        
        # Check room availability
        room = self.db.get_room_by_id(room_id)
        if not room:
            raise ValueError(f"Room {room_id} not found")
        
        if not self.db.is_room_available(room_id, check_in_date, check_out_date):
            raise ValueError(f"Room {room_id} is not available for selected dates")
        
        if num_guests > room.max_occupancy:
            raise ValueError(f"Room capacity is {room.max_occupancy}, but {num_guests} guests requested")
        
        # Create booking
        booking_id = str(uuid.uuid4())[:8].upper()
        booking = Booking(
            booking_id=booking_id,
            guest_name=guest_name,
            guest_email=guest_email,
            room=room,
            check_in_date=check_in_date,
            check_out_date=check_out_date,
            num_guests=num_guests,
            status=BookingStatus.PENDING
        )
        
        return booking
    
    def confirm_booking(self, booking):
        """
        Confirm a booking and save to database
        
        Args:
            booking: Booking object to confirm
        """
        booking.status = BookingStatus.CONFIRMED
        self.db.add_booking(booking)
    
    def cancel_booking(self, booking_id):
        """
        Cancel an existing booking
        
        Args:
            booking_id: ID of booking to cancel
            
        Returns:
            Booking object if found and cancelled
            
        Raises:
            ValueError: If booking not found or already cancelled
        """
        booking = self.db.get_booking_by_id(booking_id)
        
        if not booking:
            raise ValueError(f"Booking {booking_id} not found")
        
        if booking.status == BookingStatus.CANCELLED:
            raise ValueError(f"Booking {booking_id} is already cancelled")
        
        self.db.update_booking_status(booking_id, BookingStatus.CANCELLED)
        return booking
    
    def get_booking_details(self, booking_id):
        """
        Get detailed information about a booking
        
        Args:
            booking_id: ID of the booking
            
        Returns:
            Booking object with all details
            
        Raises:
            ValueError: If booking not found
        """
        booking = self.db.get_booking_by_id(booking_id)
        
        if not booking:
            raise ValueError(f"Booking {booking_id} not found")
        
        return booking
    
    # ============== PAYMENT OPERATIONS ==============
    
    def process_payment(self, booking_id, payment_method):
        """
        Process payment for a booking
        
        Args:
            booking_id: ID of the booking
            payment_method: Payment method (Credit Card, Debit Card, etc.)
            
        Returns:
            Payment object if successful
            
        Raises:
            ValueError: If booking not found or payment fails
        """
        booking = self.db.get_booking_by_id(booking_id)
        
        if not booking:
            raise ValueError(f"Booking {booking_id} not found")
        
        # Simulate payment processing
        payment_id = str(uuid.uuid4())[:8].upper()
        payment = Payment(
            payment_id=payment_id,
            booking_id=booking_id,
            amount=booking.total_cost,
            payment_method=payment_method,
            status="Success"
        )
        
        self.db.add_payment(payment)
        return payment
    
    def get_payment_details(self, payment_id):
        """
        Get payment details
        
        Args:
            payment_id: ID of the payment
            
        Returns:
            Payment object
            
        Raises:
            ValueError: If payment not found
        """
        payment = self.db.get_payment_by_id(payment_id)
        
        if not payment:
            raise ValueError(f"Payment {payment_id} not found")
        
        return payment
    
    # ============== GUEST OPERATIONS ==============
    
    def get_guest_bookings(self, guest_email):
        """
        Get all bookings for a guest
        
        Args:
            guest_email: Email of the guest
            
        Returns:
            List of Booking objects
        """
        return self.db.get_bookings_by_guest(guest_email)
    
    def get_guest_reservation_history(self, guest_email):
        """
        Get complete reservation history with payment info for a guest
        
        Args:
            guest_email: Email of the guest
            
        Returns:
            List of dictionaries with booking and payment details
        """
        bookings = self.get_guest_bookings(guest_email)
        history = []
        
        for booking in bookings:
            payments = self.db.get_payments_by_booking(booking.booking_id)
            history.append({
                'booking': booking,
                'payments': payments
            })
        
        return history
    
    # ============== ROOM MANAGEMENT ==============
    
    def add_room(self, room_id, room_type, price_per_night, max_occupancy, amenities=None):
        """
        Add a new room to the hotel
        
        Args:
            room_id: Unique room identifier
            room_type: RoomType enum value
            price_per_night: Price per night
            max_occupancy: Maximum guests
            amenities: List of amenities
        """
        room = Room(room_id, room_type, price_per_night, max_occupancy, amenities)
        self.db.add_room(room)
    
    def get_all_rooms(self):
        """Get all available rooms in the hotel"""
        return self.db.get_all_rooms()
    
    def get_room_details(self, room_id):
        """
        Get details of a specific room
        
        Args:
            room_id: ID of the room
            
        Returns:
            Room object
        """
        return self.db.get_room_by_id(room_id)
    
    # ============== REPORTING ==============
    
    def get_occupancy_report(self, start_date, end_date):
        """
        Get occupancy report for a date range
        
        Args:
            start_date: Start date (datetime)
            end_date: End date (datetime)
            
        Returns:
            Dictionary with occupancy statistics
        """
        all_bookings = self.db.get_active_bookings()
        report = {
            'total_rooms': len(self.db.get_all_rooms()),
            'bookings_in_period': 0,
            'total_revenue': 0,
            'booking_details': []
        }
        
        for booking in all_bookings:
            # Check if booking overlaps with date range
            if booking.check_out_date > start_date and booking.check_in_date < end_date:
                report['bookings_in_period'] += 1
                report['total_revenue'] += booking.total_cost
                report['booking_details'].append({
                    'booking_id': booking.booking_id,
                    'guest': booking.guest_name,
                    'room': booking.room.room_id,
                    'check_in': booking.check_in_date.date(),
                    'check_out': booking.check_out_date.date(),
                    'revenue': booking.total_cost
                })
        
        return report
    
    def get_revenue_by_room_type(self):
        """
        Get revenue breakdown by room type
        
        Returns:
            Dictionary with revenue by room type
        """
        revenue_report = {}
        active_bookings = self.db.get_active_bookings()
        
        for room_type in RoomType:
            revenue_report[room_type.value] = 0
        
        for booking in active_bookings:
            room_type = booking.room.room_type.value
            revenue_report[room_type] += booking.total_cost
        
        return revenue_report
