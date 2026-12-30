
from datetime import datetime

# Available hotel rooms
available_rooms = [101, 102, 103]

# Existing hotel reservations
reservations = [
    {"room": 101, "check_in": "2026-12-20", "check_out": "2026-12-23"},
    {"room": 101, "check_in": "2026-12-25", "check_out": "2026-12-28"},
    {"room": 102, "check_in": "2026-12-21", "check_out": "2026-12-24"}
]


# Function to check room availability
def is_available(room, check_in, check_out):

    # Check whether the room exists
    if room not in available_rooms:
        return "Room does not exist."

    # Check whether the dates are valid
    if check_out <= check_in:
        return "Invalid booking dates."

    # Check existing reservations
    for booking in reservations:

        if booking["room"] == room:

            existing_check_in = datetime.strptime(
                booking["check_in"], "%Y-%m-%d"
            ).date()

            existing_check_out = datetime.strptime(
                booking["check_out"], "%Y-%m-%d"
            ).date()

            # Check for overlapping reservations
            if check_in < existing_check_out and check_out > existing_check_in:
                return "Room is unavailable. Overlapping reservation detected."

    return "Room is available. Reservation can be confirmed."


# Get reservation details
try:
    room_number = int(input("Enter room number: "))

    check_in_input = input("Enter check-in date (YYYY-MM-DD): ")
    check_out_input = input("Enter check-out date (YYYY-MM-DD): ")

    # Convert input into date objects
    check_in = datetime.strptime(check_in_input, "%Y-%m-%d").date()
    check_out = datetime.strptime(check_out_input, "%Y-%m-%d").date()

    # Check room availability
    result = is_available(room_number, check_in, check_out)
    print(result)

except ValueError:
    print("Invalid input. Please enter a valid room number and dates in YYYY-MM-DD format.")
