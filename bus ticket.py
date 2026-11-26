print("Welcome to red bus")

services = {
    1: "Check Seat Availability",
    2: "book bus ticket",
    3: "View Ticket Details",
    4: "Cancel Bus Ticket",
    5: "View Booking History",
    6: "Exit"
}
print(services)

user_choice = int(input("Please select a service (1-7): "))
print(f"You selected: {user_choice}")


def seats_availability():

    buses = {
        1: {"name": "Chennai Express", "available_seats": 20},
        2: {"name": "Bangalore Express", "available_seats": 15},
        3: {"name": "Coimbatore Express", "available_seats": 0}
    }



    for key, value in buses.items():
        print(f"{key}. {value['name']}")

    choice = int(input("Select a bus: "))

    if choice in buses:
        seats = buses[choice]["available_seats"]

        if seats > 0:
            print(f"Tickets available: {seats}")
        else:
            print("Sorry, no tickets available.")
    else:
        print("Invalid bus selection.")


def book_bus_ticket():
    buses = {
        1: {"name": "Chennai Express", "available_seats": 5, "seat_num": [1, 2, 3, 4, 5]},
        2: {"name": "Bangalore Express", "available_seats": 5, "seat_num": [1, 2, 3, 4, 5]},
        3: {"name": "Coimbatore Express", "available_seats": 0, "seat_num": []}
    }

    for key, value in buses.items():
        print(f"{key}. {value['name']}")

    choice = input("Enter the name of the bus in which you want to book a seat: ")

    for key, value in buses.items():
        if choice == value["name"]:
            if value["available_seats"] > 0:
                seat_num = value["seat_num"]

                print(f"Tickets available: {value['available_seats']}")
                print(f"Available seat numbers: {seat_num}")

                user_input = input("Enter the seat number you want to book: ")

                if user_input.isdigit():
                    user_input = int(user_input)

                    if user_input in seat_num:
                        seat_num.remove(user_input)
                        value["available_seats"] -= 1
                        print(f"Seat number {user_input} booked successfully.")
                    else:
                        print("Invalid seat number or ticket already booked.")
                else:
                    print("Please enter a valid seat number.")

            else:
                print("Sorry, no tickets available.")

            break

    else:
        print("Invalid bus selection.")




def ticket_details():
    chennai_express = {
        "bus_name": "Chennai Express",
        "seat_num": 1,
        "passenger_name": "John Doe",
        "date": "2023-10-15"
    }

    bangalore_express = {
        "bus_name": "Bangalore Express",
        "seat_num": 2,  
        "passenger_name": "Jane Smith",
        "date": "2023-10-16"
    }

    coimbatore_express = {
        "bus_name": "Coimbatore Express",
        "seat_num": 3,  
        "passenger_name": "Alice Johnson",
        "date": "2023-10-17"
    }

    choices = {
        1: chennai_express,
        2: bangalore_express,
        3: coimbatore_express
    }

    for key, value in choices.items():
        print(f"{key}. {value['bus_name']}")

    selected_choice = input(
        "Select a bus to view ticket details (1-3): "
    )

    if selected_choice.isdigit():
        selected_choice = int(selected_choice)

        if selected_choice == 1:
            print(f"Bus Name: {chennai_express['bus_name']}")
            print(f"Seat Number: {chennai_express['seat_num']}")
            print(f"Passenger Name: {chennai_express['passenger_name']}")
            print(f"Date: {chennai_express['date']}")

        elif selected_choice == 2:
            print(f"Bus Name: {bangalore_express['bus_name']}")
            print(f"Seat Number: {bangalore_express['seat_num']}")
            print(f"Passenger Name: {bangalore_express['passenger_name']}")
            print(f"Date: {bangalore_express['date']}")

        elif selected_choice == 3:
            print(f"Bus Name: {coimbatore_express['bus_name']}")
            print(f"Seat Number: {coimbatore_express['seat_num']}")
            print(f"Passenger Name: {coimbatore_express['passenger_name']}")
            print(f"Date: {coimbatore_express['date']}")

        else:
            print("Invalid selection. Please choose a valid bus number (1-3).")

    else:
        print("Invalid selection. Please choose a valid bus number (1-3).")

    


user_choice = int(input("Please select a service (1-7): "))

if user_choice == 1:
   seats_availability() 

elif user_choice == 2:
    book_bus_ticket()

elif user_choice == 3:
    ticket_details()




