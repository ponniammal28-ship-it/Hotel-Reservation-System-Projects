"""
Hotel Reservation System - Unit Tests
Comprehensive test suite for all system components
"""

import unittest
from datetime import datetime, timedelta
from models import Room, Booking, Payment, RoomType, BookingStatus
from database import HotelDatabase
from reservation_manager import ReservationManager
import os
import shutil


class TestRoom(unittest.TestCase):
    """Test Room class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.room = Room(
            room_id="101",
            room_type=RoomType.STANDARD,
            price_per_night=79.99,
            max_occupancy=2,
            amenities=["WiFi", "TV"]
        )
    
    def test_room_creation(self):
        """Test room creation"""
        self.assertEqual(self.room.room_id, "101")
        self.assertEqual(self.room.room_type, RoomType.STANDARD)
        self.assertEqual(self.room.price_per_night, 79.99)
        self.assertEqual(self.room.max_occupancy, 2)
    
    def test_room_to_dict(self):
        """Test room serialization"""
        room_dict = self.room.to_dict()
        self.assertEqual(room_dict['room_id'], "101")
        self.assertEqual(room_dict['room_type'], "Standard")
    
    def test_room_from_dict(self):
        """Test room deserialization"""
        room_dict = self.room.to_dict()
        new_room = Room.from_dict(room_dict)
        self.assertEqual(new_room.room_id, self.room.room_id)
        self.assertEqual(new_room.price_per_night, self.room.price_per_night)


class TestBooking(unittest.TestCase):
    """Test Booking class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.room = Room(
            room_id="101",
            room_type=RoomType.STANDARD,
            price_per_night=100.0,
            max_occupancy=2
        )
        
        self.check_in = datetime(2025, 12, 31)
        self.check_out = datetime(2026, 1, 3)
        
        self.booking = Booking(
            booking_id="BK001",
            guest_name="John Doe",
            guest_email="john@example.com",
            room=self.room,
            check_in_date=self.check_in,
            check_out_date=self.check_out,
            num_guests=2
        )
    
    def test_booking_creation(self):
        """Test booking creation"""
        self.assertEqual(self.booking.booking_id, "BK001")
        self.assertEqual(self.booking.guest_name, "John Doe")
        self.assertEqual(self.booking.status, BookingStatus.PENDING)
    
    def test_booking_cost_calculation(self):
        """Test booking cost calculation"""
        # 3 nights at $100/night = $300
        expected_cost = 3 * 100.0
        self.assertEqual(self.booking.total_cost, expected_cost)
    
    def test_booking_duration(self):
        """Test booking duration calculation"""
        duration = self.booking.get_duration_days()
        self.assertEqual(duration, 3)


class TestPayment(unittest.TestCase):
    """Test Payment class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.payment = Payment(
            payment_id="PAY001",
            booking_id="BK001",
            amount=300.0,
            payment_method="Credit Card"
        )
    
    def test_payment_creation(self):
        """Test payment creation"""
        self.assertEqual(self.payment.payment_id, "PAY001")
        self.assertEqual(self.payment.amount, 300.0)
        self.assertEqual(self.payment.status, "Success")
    
    def test_payment_transaction_id(self):
        """Test payment transaction ID generation"""
        self.assertIsNotNone(self.payment.transaction_id)
        self.assertEqual(len(self.payment.transaction_id), 12)


class TestDatabase(unittest.TestCase):
    """Test HotelDatabase class"""
    
    def setUp(self):
        """Set up test fixtures"""
        # Use test directory
        self.test_dir = 'test_hotel_data'
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)
        
        self.db = HotelDatabase(self.test_dir)
    
    def tearDown(self):
        """Clean up after tests"""
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)
    
    def test_add_and_get_room(self):
        """Test adding and retrieving rooms"""
        room = Room(
            room_id="101",
            room_type=RoomType.STANDARD,
            price_per_night=79.99,
            max_occupancy=2
        )
        
        self.db.add_room(room)
        retrieved_room = self.db.get_room_by_id("101")
        
        self.assertIsNotNone(retrieved_room)
        self.assertEqual(retrieved_room.room_id, "101")
    
    def test_add_and_get_booking(self):
        """Test adding and retrieving bookings"""
        room = Room(
            room_id="101",
            room_type=RoomType.STANDARD,
            price_per_night=100.0,
            max_occupancy=2
        )
        self.db.add_room(room)
        
        check_in = datetime(2025, 12, 31)
        check_out = datetime(2026, 1, 3)
        
        booking = Booking(
            booking_id="BK001",
            guest_name="John Doe",
            guest_email="john@example.com",
            room=room,
            check_in_date=check_in,
            check_out_date=check_out,
            num_guests=2,
            status=BookingStatus.CONFIRMED
        )
        
        self.db.add_booking(booking)
        retrieved_booking = self.db.get_booking_by_id("BK001")
        
        self.assertIsNotNone(retrieved_booking)
        self.assertEqual(retrieved_booking.booking_id, "BK001")
    
    def test_room_availability(self):
        """Test room availability check"""
        room = Room(
            room_id="101",
            room_type=RoomType.STANDARD,
            price_per_night=100.0,
            max_occupancy=2
        )
        self.db.add_room(room)
        
        # Initially available
        check_in = datetime(2025, 12, 31)
        check_out = datetime(2026, 1, 3)
        self.assertTrue(self.db.is_room_available("101", check_in, check_out))
        
        # Add a booking
        booking = Booking(
            booking_id="BK001",
            guest_name="John Doe",
            guest_email="john@example.com",
            room=room,
            check_in_date=check_in,
            check_out_date=check_out,
            num_guests=2,
            status=BookingStatus.CONFIRMED
        )
        self.db.add_booking(booking)
        
        # Same dates should be unavailable
        self.assertFalse(self.db.is_room_available("101", check_in, check_out))
        
        # Different dates should be available
        future_check_in = check_out + timedelta(days=1)
        future_check_out = future_check_in + timedelta(days=2)
        self.assertTrue(self.db.is_room_available("101", future_check_in, future_check_out))


class TestReservationManager(unittest.TestCase):
    """Test ReservationManager class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_dir = 'test_hotel_data_mgr'
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)
    
    def tearDown(self):
        """Clean up after tests"""
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)
    
    def test_make_booking(self):
        """Test making a booking"""
        test_db = HotelDatabase(self.test_dir)
        test_manager = ReservationManager()
        test_manager.db = test_db
        
        test_manager.add_room(
            "101",
            RoomType.STANDARD,
            100.0,
            2,
            ["WiFi"]
        )
        
        check_in = datetime(2025, 12, 31)
        check_out = datetime(2026, 1, 3)
        
        booking = test_manager.make_booking(
            "John Doe",
            "john@example.com",
            "101",
            check_in,
            check_out,
            2
        )
        
        self.assertIsNotNone(booking)
        self.assertEqual(booking.guest_name, "John Doe")
        self.assertEqual(booking.status, BookingStatus.PENDING)
    
    def test_invalid_booking(self):
        """Test invalid booking scenarios"""
        test_db = HotelDatabase(self.test_dir)
        test_manager = ReservationManager()
        test_manager.db = test_db
        
        test_manager.add_room(
            "101",
            RoomType.STANDARD,
            100.0,
            2
        )
        
        check_in = datetime(2025, 12, 31)
        check_out = check_in + timedelta(days=3)
        
        # Too many guests
        with self.assertRaises(ValueError):
            test_manager.make_booking(
                "John Doe",
                "john@example.com",
                "101",
                check_in,
                check_out,
                5
            )
        
        # Invalid date range
        with self.assertRaises(ValueError):
            test_manager.make_booking(
                "John Doe",
                "john@example.com",
                "101",
                check_out,
                check_in,
                2
            )
    
    def test_search_rooms_by_budget(self):
        """Test searching rooms by budget"""
        test_db = HotelDatabase(self.test_dir)
        test_manager = ReservationManager()
        test_manager.db = test_db
        
        test_manager.add_room("101", RoomType.STANDARD, 100.0, 2)
        test_manager.add_room("201", RoomType.DELUXE, 200.0, 3)
        
        check_in = datetime(2025, 12, 31)
        check_out = check_in + timedelta(days=3)
        
        budget_rooms = test_manager.search_rooms_by_budget(check_in, check_out, 350)
        
        room_ids = [r.room_id for r in budget_rooms]
        self.assertIn("101", room_ids)


def run_tests():
    """Run all tests"""
    unittest.main(argv=[''], exit=False, verbosity=2)


if __name__ == "__main__":
    run_tests()
