import time

slots = 5
parking = {}
revenue = 0

while True:
    print("\n--- PARKING MANAGEMENT SYSTEM ---")
    print("1. Vehicle Entry")
    print("2. Vehicle Exit")
    print("3. Show Parking Status")
    print("4. Occupancy Report")
    print("5. Revenue Report")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        vehicle = input("Enter vehicle number: ")

        if vehicle in parking:
            print("Vehicle is already parked!")

        elif len(parking) == slots:
            print("Parking is full!")

        else:
            slot = 1

            while slot in [parking[v][0] for v in parking]:
                slot = slot + 1

            entry_time = time.time()
            parking[vehicle] = [slot, entry_time]

            print("Vehicle parked successfully!")
            print("Your parking slot is:", slot)

    elif choice == "2":
        vehicle = input("Enter vehicle number: ")

        if vehicle in parking:
            slot = parking[vehicle][0]
            entry_time = parking[vehicle][1]

            exit_time = time.time()
            duration = (exit_time - entry_time) / 3600

            charge = round(duration * 30, 2)

            print("Vehicle exited successfully!")
            print("Parking duration:", round(duration, 2), "hours")
            print("Parking charge: Rs.", charge)

            revenue = revenue + charge

            del parking[vehicle]

        else:
            print("Vehicle not found!")

    elif choice == "3":
        print("\nAvailable slots:", slots - len(parking))
        print("Occupied slots:", len(parking))

        for vehicle in parking:
            print(vehicle, "is parked in slot", parking[vehicle][0])

    elif choice == "4":
        print("\n--- OCCUPANCY REPORT ---")
        print("Total slots:", slots)
        print("Occupied slots:", len(parking))
        print("Available slots:", slots - len(parking))
        print("Occupancy percentage:", (len(parking) / slots) * 100, "%")

    elif choice == "5":
        print("\n--- REVENUE REPORT ---")
        print("Total revenue: Rs.", revenue)

    elif choice == "6":
        print("Thank you for using Parking Management System!")
        break

    else:
        print("Invalid choice! Please try again.")