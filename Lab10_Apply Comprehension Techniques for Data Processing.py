#Lab10_Apply Comprehension Techniques for Data Processing

seats = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_seats = [seat for seat in seats if seat % 2 == 0]

print("Available Seats:")
print(seats)

print("\nEven Numbered Seats:")
print(even_seats)

trains = {
    "Rajdhani": 120,
    "Duronto": 95,
    "Garib Rath": 40,
    "Shatabdi": 60
}

# Dictionary comprehension
available_trains = {
    train: seats
    for train, seats in trains.items()
    if seats > 50
}

# Display result
print("Trains With More Than 50 Seats:")
print(available_trains)

#Lab:-11 Develop Booking Functions for Reservation System#

def welcome_message():
   print("===================================")
   print(" Indian Railways Reservation ")
   print("===================================")
   print("Welcome to Railway Reservation System")

welcome_message()

def book_ticket(passenger_name, train_name):
   print("Passenger Name :", passenger_name)
   print("Train Name :", train_name)
   print("Reservation Status : Confirmed")

book_ticket(
   "Rahul Sharma",
   "Rajdhani Express")

def calculate_fare(ticket_price, passengers):
   total_amount = ticket_price * passengers
   return total_amount

final_fare = calculate_fare(2450, 2)
print("Final Fare :", final_fare)

def verify_passenger(age):
   if age >= 18:
       return "Eligible for Reservation"
   else:
       return "Not Eligible"
   
result = verify_passenger(25)
print(result)

def generate_ticket(
   passenger_name,
   train_name,
   seat_number):
   print("===================================")
   print(" Railway Reservation Ticket ")
   print("===================================")
   print("Passenger Name :", passenger_name)
   print("Train Name :", train_name)
   print("Seat Number :", seat_number)

generate_ticket(
   "Priya Singh",
   "Shatabdi Express",
   "B2-21")

def final_booking_system():

   passenger_name = "Rahul Sharma"
   train_name = "Rajdhani Express"
   seat_number = "A1-12"
   ticket_price = 2450

   print("===================================")
   print(" Indian Railways Reservation ")
   print("===================================")
   print("Passenger Name :", passenger_name)
   print("Train Name :", train_name)
   print("Seat Number :", seat_number)
   print("Ticket Price :", ticket_price)
   print("Reservation Confirmed")

final_booking_system()

#Lab 12 :-Implement Advanced Function Techniques#
def greet(name):
    print("Hello,", name)
greet("Alice")

def reservation_status(
   passenger_name,
   ticket_status="Confirmed"):
   print("Passenger Name :", passenger_name)
   print("Ticket Status :", ticket_status)

reservation_status("Rahul Sharma")
reservation_status("Amit Verma", "Waiting")

def passenger_booking(*passengers):
   print("Passenger List:")
   for name in passengers:
       print("Passenger :", name)

passenger_booking(
   "Rahul Sharma",
   "Priya Singh",
   "Amit Verma",
   "Neha Kapoor")

def ticket_details(**details):
   print("Ticket Information:")
   for key, value in details.items():
       print(key, ":", value)

ticket_details(
   passenger_name="Rahul Sharma",
   train_name="Rajdhani Express",
   seat_number="B1-21",
   fare=2500,
   status="Confirmed")

def seat_countdown(seats):
   if seats == 0:
       print("All Seats Booked")
       return
   print("Remaining Seats :", seats)
   seat_countdown(seats - 1)

seat_countdown(5)

def verify_passenger(passenger_number):
   if passenger_number == 0:
       print("Verification Completed")
       return
   print("Verifying Passenger :", passenger_number)
   verify_passenger(passenger_number - 1)

verify_passenger(3)

def final_booking(
   train_name="Rajdhani Express",
   *seat_numbers
):
   print("===================================")
   print(" Railway Reservation ")
   print("===================================")
   print("Train Name :", train_name)
   for seat in seat_numbers:
       print("Allocated Seat :", seat)

final_booking(
   "Rajdhani Express",
   "B1-21",
   "B1-22",
   "B1-23")
