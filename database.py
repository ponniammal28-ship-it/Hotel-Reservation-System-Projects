"""
Hotel Reservation System - File-based Database
Handles persistence of rooms, bookings, and payments
"""

import json
import os
from datetime import datetime
from models import Room, Booking, Payment, RoomType, BookingStatus


class HotelDatabase:
    """File-based database for hotel reservations"""
    
    def __init__(self, data_dir='hotel_data'):
        """
        Initialize the database
        
        Args:
            data_dir: Directory to store JSON data files
        """
        self.data_dir = data_dir
        self.rooms_file = os.path.join(data_dir, 'rooms.json')
        self.bookings_file = os.path.join(data_dir, 'bookings.json')
        self.payments_file = os.path.join(data_dir, 'payments.json')
        
        # Create data directory if it doesn't exist
        os.makedirs(data_dir, exist_ok=True)
        
        # Initialize JSON files if they don't exist
        self._initialize_files()
    
    def _initialize_files(self):
        """Initialize empty JSON files if they don't exist"""
        for file_path in [self.rooms_file, self.bookings_file, self.payments_file]:
            if not os.path.exists(file_path):
                with open(file_path, 'w') as f:
                    json.dump([], f)
    
    def _read_json(self, file_path):
        """Read data from JSON file"""
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def _write_json(self, file_path, data):
        """Write data to JSON file"""
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=2)
    
    # ============== ROOM OPERATIONS ==============
    
    def add_room(self, room):
        """Add a new room to the database"""
        rooms = self._read_json(self.rooms_file)
        rooms.append(room.to_dict())
        self._write_json(self.rooms_file, rooms)
    
    def get_all_rooms(self):
        """Get all rooms"""
        rooms_data = self._read_json(self.rooms_file)
        return [Room.from_dict(r) for r in rooms_data]
    
    def get_room_by_id(self, room_id):
        """Get a specific room by ID"""
        rooms = self.get_all_rooms()
        for room in rooms:
            if room.room_id == room_id:
                return room
        return None
    
    def get_rooms_by_type(self, room_type):
        """Get all rooms of a specific type"""
        rooms = self.get_all_rooms()
        return [r for r in rooms if r.room_type == room_type]
    
    # ============== BOOKING OPERATIONS ==============
    
    def add_booking(self, booking):
        """Add a new booking to the database"""
        bookings = self._read_json(self.bookings_file)
        bookings.append(booking.to_dict())
        self._write_json(self.bookings_file, bookings)
    
    def get_all_bookings(self):
        """Get all bookings"""
        bookings_data = self._read_json(self.bookings_file)
        return [Booking.from_dict(b) for b in bookings_data]
    
    def get_booking_by_id(self, booking_id):
        """Get a specific booking by ID"""
        bookings = self.get_all_bookings()
        for booking in bookings:
            if booking.booking_id == booking_id:
                return booking
        return None
    
    def get_bookings_by_guest(self, guest_email):
        """Get all bookings for a specific guest"""
        bookings = self.get_all_bookings()
        return [b for b in bookings if b.guest_email == guest_email]
    
    def get_bookings_by_room(self, room_id):
        """Get all bookings for a specific room"""
        bookings = self.get_all_bookings()
        return [b for b in bookings if b.room.room_id == room_id]
    
    def update_booking_status(self, booking_id, status):
        """Update the status of a booking"""
        bookings = self._read_json(self.bookings_file)
        for booking in bookings:
            if booking['booking_id'] == booking_id:
                booking['status'] = status.value
                break
        self._write_json(self.bookings_file, bookings)
    
    def get_active_bookings(self):
        """Get all confirmed bookings (excluding cancelled)"""
        bookings = self.get_all_bookings()
        return [b for b in bookings if b.status == BookingStatus.CONFIRMED]
    
    # ============== PAYMENT OPERATIONS ==============
    
    def add_payment(self, payment):
        """Add a new payment to the database"""
        payments = self._read_json(self.payments_file)
        payments.append(payment.to_dict())
        self._write_json(self.payments_file, payments)
    
    def get_all_payments(self):
        """Get all payments"""
        payments_data = self._read_json(self.payments_file)
        return [Payment.from_dict(p) for p in payments_data]
    
    def get_payment_by_id(self, payment_id):
        """Get a specific payment by ID"""
        payments = self.get_all_payments()
        for payment in payments:
            if payment.payment_id == payment_id:
                return payment
        return None
    
    def get_payments_by_booking(self, booking_id):
        """Get all payments for a specific booking"""
        payments = self.get_all_payments()
        return [p for p in payments if p.booking_id == booking_id]
    
    # ============== AVAILABILITY CHECK ==============
    
    def is_room_available(self, room_id, check_in, check_out):
        """
        Check if a room is available for the given dates
        
        Args:
            room_id: Room ID to check
            check_in: Check-in date (datetime)
            check_out: Check-out date (datetime)
            
        Returns:
            True if room is available, False otherwise
        """
        bookings = self.get_bookings_by_room(room_id)
        
        for booking in bookings:
            if booking.status != BookingStatus.CONFIRMED:
                continue
            
            # Check for date overlap
            if not (check_out <= booking.check_in_date or check_in >= booking.check_out_date):
                return False
        
        return True
    
    def get_available_rooms(self, check_in, check_out, room_type=None):
        """
        Get available rooms for given dates
        
        Args:
            check_in: Check-in date (datetime)
            check_out: Check-out date (datetime)
            room_type: Optional room type filter
            
        Returns:
            List of available rooms
        """
        available_rooms = []
        
        if room_type:
            rooms = self.get_rooms_by_type(room_type)
        else:
            rooms = self.get_all_rooms()
        
        for room in rooms:
            if self.is_room_available(room.room_id, check_in, check_out):
                available_rooms.append(room)
        
        return available_rooms
