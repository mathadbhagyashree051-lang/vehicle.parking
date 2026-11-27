vehicle_type = input("Enter vehicle type (two-wheeler/four-wheeler/heavy): ").lower()
vehicle_number = input("Enter vehicle number: ")
hours = float(input("Enter parking duration in hours: "))

if vehicle_type == "two-wheeler":
    rate = 20
elif vehicle_type == "four-wheeler":
    rate = 50
elif vehicle_type == "heavy":
    rate = 100
else:
    print("Invalid vehicle type")
    raise SystemExit

fee = rate * hours
print("\n--- Parking Receipt ---")
print("Vehicle number:", vehicle_number)
print("Vehicle type:", vehicle_type)
print("Hours:", hours)
print("Parking fee: Rs.", fee)
