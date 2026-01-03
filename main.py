"""
Hotel Reservation System - User Interface
Interactive command-line interface for users
"""

from datetime import datetime, timedelta
from reservation_manager import ReservationManager
from models import RoomType


class HotelUI:
    """User Interface for Hotel Reservation System"""
    
    def __init__(self):
        """Initialize the UI"""
        self.manager = ReservationManager()
        self.current_user = None
    
    def display_header(self):
        """Display application header"""
        print("\n" + "="*60)
        print(" "*15 + "HOTEL RESERVATION SYSTEM")
        print("="*60)
    
    def display_menu(self):
        """Display main menu"""
        print("\n--- MAIN MENU ---")
        print("1. Search Available Rooms")
        print("2. Make a Booking")
        print("3. View Booking Details")
        print("4. Cancel Booking")
        print("5. Process Payment")
        print("6. View My Bookings")
        print("7. View All Rooms")
        print("8. Admin: Add Room")
        print("9. Admin: Occupancy Report")
        print("10. Exit")
        print("-" * 40)
    
    def get_date_input(self, prompt):
        """Get date input from user"""
        while True:
            try:
                date_str = input(prompt)
                return datetime.strptime(date_str, "%Y-%m-%d")
            except ValueError:
                print("Invalid date format. Please use YYYY-MM-DD")
    
    def search_rooms_menu(self):
        """Search for available rooms"""
        print("\n--- SEARCH ROOMS ---")
        
        check_in = self.get_date_input("Enter check-in date (YYYY-MM-DD): ")
        check_out = self.get_date_input("Enter check-out date (YYYY-MM-DD): ")
        
        print("\nRoom Types:")
        for i, room_type in enumerate(RoomType, 1):
            print(f"{i}. {room_type.value}")
        print("0. All room types")
        
        choice = input("\nSelect room type (0-3): ").strip()
        room_type = None
        if choice in ['1', '2', '3']:
            room_type = list(RoomType)[int(choice) - 1]
        
        try:
            available_rooms = self.manager.search_rooms(check_in, check_out, room_type)
            
            if not available_rooms:
                print("\nNo rooms available for selected dates.")
                return
            
            print(f"\n--- AVAILABLE ROOMS ({len(available_rooms)} found) ---")
            for i, room in enumerate(available_rooms, 1):
                nights = (check_out - check_in).days
                total_cost = nights * room.price_per_night
                print(f"\n{i}. {room}")
                print(f"   Max occupancy: {room.max_occupancy} guests")
                print(f"   Amenities: {', '.join(room.amenities) if room.amenities else 'None'}")
                print(f"   Total cost for {nights} nights: ${total_cost:.2f}")
        
        except ValueError as e:
            print(f"Error: {e}")
    
    def make_booking_menu(self):
        """Make a new booking"""
        print("\n--- MAKE BOOKING ---")
        
        guest_name = input("Enter your name: ").strip()
        guest_email = input("Enter your email: ").strip()
        
        if not guest_name or not guest_email:
            print("Name and email are required!")
            return
        
        # Store current user
        self.current_user = guest_email
        
        check_in = self.get_date_input("Enter check-in date (YYYY-MM-DD): ")
        check_out = self.get_date_input("Enter check-out date (YYYY-MM-DD): ")
        
        num_guests = int(input("Number of guests: ").strip())
        
        # Show available rooms
        try:
            available_rooms = self.manager.search_rooms_by_occupancy(check_in, check_out, num_guests)
            
            if not available_rooms:
                print("No rooms available for your requirements.")
                return
            
            print("\n--- AVAILABLE ROOMS ---")
            for i, room in enumerate(available_rooms, 1):
                nights = (check_out - check_in).days
                total_cost = nights * room.price_per_night
                print(f"{i}. Room {room.room_id} - {room.room_type.value} - ${total_cost:.2f} total")
            
            room_choice = int(input("\nSelect room (enter number): ").strip()) - 1
            
            if room_choice < 0 or room_choice >= len(available_rooms):
                print("Invalid selection!")
                return
            
            selected_room = available_rooms[room_choice]
            
            # Create booking
            booking = self.manager.make_booking(
                guest_name, guest_email, selected_room.room_id,
                check_in, check_out, num_guests
            )
            
            # Confirm booking
            self.manager.confirm_booking(booking)
            
            print("\n✓ BOOKING CONFIRMED!")
            print(f"Booking ID: {booking.booking_id}")
            print(f"Room: {selected_room.room_id} ({selected_room.room_type.value})")
            print(f"Guest: {guest_name}")
            print(f"Check-in: {check_in.date()}")
            print(f"Check-out: {check_out.date()}")
            print(f"Total Cost: ${booking.total_cost:.2f}")
            
        except ValueError as e:
            print(f"Error: {e}")
    
    def view_booking_details_menu(self):
        """View details of a booking"""
        print("\n--- VIEW BOOKING DETAILS ---")
        
        booking_id = input("Enter booking ID: ").strip()
        
        try:
            booking = self.manager.get_booking_details(booking_id)
            
            print("\n--- BOOKING INFORMATION ---")
            print(f"Booking ID: {booking.booking_id}")
            print(f"Status: {booking.status.value}")
            print(f"Guest: {booking.guest_name} ({booking.guest_email})")
            print(f"Room: {booking.room.room_id} ({booking.room.room_type.value})")
            print(f"Check-in: {booking.check_in_date.date()}")
            print(f"Check-out: {booking.check_out_date.date()}")
            print(f"Duration: {booking.get_duration_days()} nights")
            print(f"Number of Guests: {booking.num_guests}")
            print(f"Total Cost: ${booking.total_cost:.2f}")
            print(f"Booking Date: {booking.booking_date.strftime('%Y-%m-%d %H:%M:%S')}")
            
            # Show payment info if available
            payments = self.manager.db.get_payments_by_booking(booking_id)
            if payments:
                print("\n--- PAYMENT INFORMATION ---")
                for payment in payments:
                    print(f"Payment ID: {payment.payment_id}")
                    print(f"Amount: ${payment.amount:.2f}")
                    print(f"Method: {payment.payment_method}")
                    print(f"Status: {payment.status}")
                    print(f"Transaction ID: {payment.transaction_id}")
            else:
                print("\nNo payments processed yet.")
        
        except ValueError as e:
            print(f"Error: {e}")
    
    def cancel_booking_menu(self):
        """Cancel an existing booking"""
        print("\n--- CANCEL BOOKING ---")
        
        booking_id = input("Enter booking ID to cancel: ").strip()
        
        confirm = input("Are you sure? (yes/no): ").strip().lower()
        if confirm != 'yes':
            print("Cancellation cancelled.")
            return
        
        try:
            booking = self.manager.cancel_booking(booking_id)
            print(f"✓ Booking {booking_id} has been cancelled.")
            print(f"Refund amount: ${booking.total_cost:.2f}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def process_payment_menu(self):
        """Process payment for a booking"""
        print("\n--- PROCESS PAYMENT ---")
        
        booking_id = input("Enter booking ID: ").strip()
        
        try:
            booking = self.manager.get_booking_details(booking_id)
            
            print(f"\n--- PAYMENT SUMMARY ---")
            print(f"Booking ID: {booking_id}")
            print(f"Guest: {booking.guest_name}")
            print(f"Room: {booking.room.room_id}")
            print(f"Amount Due: ${booking.total_cost:.2f}")
            
            print("\nPayment Methods:")
            methods = ["Credit Card", "Debit Card", "Net Banking", "Digital Wallet"]
            for i, method in enumerate(methods, 1):
                print(f"{i}. {method}")
            
            method_choice = int(input("\nSelect payment method (1-4): ").strip()) - 1
            
            if method_choice < 0 or method_choice >= len(methods):
                print("Invalid selection!")
                return
            
            payment_method = methods[method_choice]
            
            # Simulate payment processing
            print("\nProcessing payment...")
            import time
            time.sleep(2)
            
            payment = self.manager.process_payment(booking_id, payment_method)
            
            print("\n✓ PAYMENT SUCCESSFUL!")
            print(f"Payment ID: {payment.payment_id}")
            print(f"Transaction ID: {payment.transaction_id}")
            print(f"Amount: ${payment.amount:.2f}")
            print(f"Method: {payment.payment_method}")
            print(f"Timestamp: {payment.payment_date.strftime('%Y-%m-%d %H:%M:%S')}")
        
        except ValueError as e:
            print(f"Error: {e}")
    
    def view_my_bookings_menu(self):
        """View all bookings for current user"""
        print("\n--- MY BOOKINGS ---")
        
        guest_email = input("Enter your email: ").strip()
        
        bookings = self.manager.get_guest_bookings(guest_email)
        
        if not bookings:
            print(f"No bookings found for {guest_email}")
            return
        
        print(f"\nFound {len(bookings)} booking(s):\n")
        for booking in bookings:
            print(f"Booking ID: {booking.booking_id}")
            print(f"  Room: {booking.room.room_id} ({booking.room.room_type.value})")
            print(f"  Check-in: {booking.check_in_date.date()}")
            print(f"  Check-out: {booking.check_out_date.date()}")
            print(f"  Status: {booking.status.value}")
            print(f"  Total Cost: ${booking.total_cost:.2f}")
            print()
    
    def view_all_rooms_menu(self):
        """Display all rooms in the hotel"""
        print("\n--- ALL ROOMS ---")
        
        rooms = self.manager.get_all_rooms()
        
        if not rooms:
            print("No rooms available.")
            return
        
        # Group by type
        rooms_by_type = {}
        for room in rooms:
            room_type = room.room_type.value
            if room_type not in rooms_by_type:
                rooms_by_type[room_type] = []
            rooms_by_type[room_type].append(room)
        
        for room_type in RoomType:
            room_type_str = room_type.value
            if room_type_str in rooms_by_type:
                print(f"\n{room_type_str} Rooms:")
                for room in rooms_by_type[room_type_str]:
                    print(f"  Room {room.room_id}: ${room.price_per_night}/night, " +
                          f"Max {room.max_occupancy} guests")
                    if room.amenities:
                        print(f"    Amenities: {', '.join(room.amenities)}")
    
    def add_room_menu(self):
        """Admin: Add a new room"""
        print("\n--- ADD ROOM (ADMIN) ---")
        
        room_id = input("Enter room ID (e.g., 101): ").strip()
        
        print("Room Types:")
        for i, room_type in enumerate(RoomType, 1):
            print(f"{i}. {room_type.value}")
        
        type_choice = int(input("Select room type: ").strip()) - 1
        if type_choice < 0 or type_choice >= len(RoomType):
            print("Invalid selection!")
            return
        
        room_type = list(RoomType)[type_choice]
        price = float(input("Price per night: $").strip())
        occupancy = int(input("Max occupancy: ").strip())
        
        amenities_str = input("Amenities (comma-separated, or press Enter for none): ").strip()
        amenities = [a.strip() for a in amenities_str.split(',')] if amenities_str else None
        
        try:
            self.manager.add_room(room_id, room_type, price, occupancy, amenities)
            print(f"✓ Room {room_id} added successfully!")
        except Exception as e:
            print(f"Error: {e}")
    
    def occupancy_report_menu(self):
        """Admin: View occupancy report"""
        print("\n--- OCCUPANCY REPORT (ADMIN) ---")
        
        start_date = self.get_date_input("Enter start date (YYYY-MM-DD): ")
        end_date = self.get_date_input("Enter end date (YYYY-MM-DD): ")
        
        report = self.manager.get_occupancy_report(start_date, end_date)
        
        print(f"\n--- REPORT ({start_date.date()} to {end_date.date()}) ---")
        print(f"Total Rooms: {report['total_rooms']}")
        print(f"Bookings: {report['bookings_in_period']}")
        print(f"Total Revenue: ${report['total_revenue']:.2f}")
        
        if report['booking_details']:
            print("\nBooking Details:")
            for detail in report['booking_details']:
                print(f"  {detail['booking_id']}: {detail['guest']} - " +
                      f"Room {detail['room']} ({detail['check_in']} to {detail['check_out']}) - " +
                      f"${detail['revenue']:.2f}")
        
        # Revenue by type
        revenue_by_type = self.manager.get_revenue_by_room_type()
        print("\nRevenue by Room Type:")
        for room_type, revenue in revenue_by_type.items():
            print(f"  {room_type}: ${revenue:.2f}")
    
    def run(self):
        """Run the application"""
        self.display_header()
        
        while True:
            self.display_menu()
            choice = input("Select option (1-10): ").strip()
            
            if choice == '1':
                self.search_rooms_menu()
            elif choice == '2':
                self.make_booking_menu()
            elif choice == '3':
                self.view_booking_details_menu()
            elif choice == '4':
                self.cancel_booking_menu()
            elif choice == '5':
                self.process_payment_menu()
            elif choice == '6':
                self.view_my_bookings_menu()
            elif choice == '7':
                self.view_all_rooms_menu()
            elif choice == '8':
                self.add_room_menu()
            elif choice == '9':
                self.occupancy_report_menu()
            elif choice == '10':
                print("\nThank you for using Hotel Reservation System!")
                break
            else:
                print("Invalid option. Please try again.")


if __name__ == "__main__":
    ui = HotelUI()
    ui.run()
