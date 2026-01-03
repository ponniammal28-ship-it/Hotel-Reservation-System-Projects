"""
Hotel Reservation System - Data Models
Defines core classes for Room, Booking, and User
"""

from datetime import datetime
from enum import Enum
import uuid


class RoomType(Enum):
    """Room category enumeration"""
    STANDARD = "Standard"
    DELUXE = "Deluxe"
    SUITE = "Suite"


class BookingStatus(Enum):
    """Booking status enumeration"""
    CONFIRMED = "Confirmed"
    CANCELLED = "Cancelled"
    PENDING = "Pending"


class Room:
    """Represents a hotel room"""
    
    def __init__(self, room_id, room_type, price_per_night, max_occupancy, amenities=None):
        """
        Initialize a room
        
        Args:
            room_id: Unique room identifier
            room_type: RoomType enum value
            price_per_night: Price per night in dollars
            max_occupancy: Maximum number of guests
            amenities: List of room amenities
        """
        self.room_id = room_id
        self.room_type = room_type
        self.price_per_night = price_per_night
        self.max_occupancy = max_occupancy
        self.amenities = amenities or []
    
    def to_dict(self):
        """Convert room to dictionary"""
        return {
            'room_id': self.room_id,
            'room_type': self.room_type.value,
            'price_per_night': self.price_per_night,
            'max_occupancy': self.max_occupancy,
            'amenities': self.amenities
        }
    
    @staticmethod
    def from_dict(data):
        """Create room from dictionary"""
        return Room(
            room_id=data['room_id'],
            room_type=RoomType(data['room_type']),
            price_per_night=data['price_per_night'],
            max_occupancy=data['max_occupancy'],
            amenities=data.get('amenities', [])
        )
    
    def __str__(self):
        return f"Room {self.room_id} ({self.room_type.value}) - ${self.price_per_night}/night"


class Booking:
    """Represents a hotel room booking"""
    
    def __init__(self, booking_id, guest_name, guest_email, room, 
                 check_in_date, check_out_date, num_guests, status=BookingStatus.PENDING):
        """
        Initialize a booking
        
        Args:
            booking_id: Unique booking identifier
            guest_name: Name of the guest
            guest_email: Email of the guest
            room: Room object
            check_in_date: Check-in date (datetime)
            check_out_date: Check-out date (datetime)
            num_guests: Number of guests
            status: Booking status
        """
        self.booking_id = booking_id
        self.guest_name = guest_name
        self.guest_email = guest_email
        self.room = room
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.num_guests = num_guests
        self.status = status
        self.booking_date = datetime.now()
        self.total_cost = self._calculate_total_cost()
    
    def _calculate_total_cost(self):
        """Calculate total booking cost"""
        nights = (self.check_out_date - self.check_in_date).days
        return round(nights * self.room.price_per_night, 2)
    
    def to_dict(self):
        """Convert booking to dictionary"""
        return {
            'booking_id': self.booking_id,
            'guest_name': self.guest_name,
            'guest_email': self.guest_email,
            'room': self.room.to_dict(),
            'check_in_date': self.check_in_date.isoformat(),
            'check_out_date': self.check_out_date.isoformat(),
            'num_guests': self.num_guests,
            'status': self.status.value,
            'booking_date': self.booking_date.isoformat(),
            'total_cost': self.total_cost
        }
    
    @staticmethod
    def from_dict(data):
        """Create booking from dictionary"""
        booking = Booking(
            booking_id=data['booking_id'],
            guest_name=data['guest_name'],
            guest_email=data['guest_email'],
            room=Room.from_dict(data['room']),
            check_in_date=datetime.fromisoformat(data['check_in_date']),
            check_out_date=datetime.fromisoformat(data['check_out_date']),
            num_guests=data['num_guests'],
            status=BookingStatus(data['status'])
        )
        booking.booking_date = datetime.fromisoformat(data['booking_date'])
        booking.total_cost = data['total_cost']
        return booking
    
    def get_duration_days(self):
        """Get booking duration in days"""
        return (self.check_out_date - self.check_in_date).days
    
    def __str__(self):
        return f"Booking {self.booking_id} - {self.guest_name} in {self.room}"


class Payment:
    """Represents a payment transaction"""
    
    def __init__(self, payment_id, booking_id, amount, payment_method, status="Success"):
        """
        Initialize a payment
        
        Args:
            payment_id: Unique payment identifier
            booking_id: Associated booking ID
            amount: Payment amount in dollars
            payment_method: Payment method (Credit Card, Debit Card, etc.)
            status: Payment status
        """
        self.payment_id = payment_id
        self.booking_id = booking_id
        self.amount = amount
        self.payment_method = payment_method
        self.status = status
        self.payment_date = datetime.now()
        self.transaction_id = str(uuid.uuid4())[:12].upper()
    
    def to_dict(self):
        """Convert payment to dictionary"""
        return {
            'payment_id': self.payment_id,
            'booking_id': self.booking_id,
            'amount': self.amount,
            'payment_method': self.payment_method,
            'status': self.status,
            'payment_date': self.payment_date.isoformat(),
            'transaction_id': self.transaction_id
        }
    
    @staticmethod
    def from_dict(data):
        """Create payment from dictionary"""
        payment = Payment(
            payment_id=data['payment_id'],
            booking_id=data['booking_id'],
            amount=data['amount'],
            payment_method=data['payment_method'],
            status=data['status']
        )
        payment.payment_date = datetime.fromisoformat(data['payment_date'])
        payment.transaction_id = data['transaction_id']
        return payment
    
    def __str__(self):
        return f"Payment {self.payment_id} - ${self.amount} ({self.status})"
