#The South African Fuel Cost Calculator

#Ask the user how many kilometers they want to drive
kilometers = float(input("Enter number of kilometers you want to drive: "))

# Ask for the current petrol price per liter
petrol_price = float(input("Enter current petrol price per litter : "))

#Calculate the liters of fuel needed
liters_needed = kilometers / 10

# Calculate the total travel cost
total_cost = liters_needed * petrol_price

# Display the results
print(f"\n To travel {kilometers}km you need {round(liters_needed, 2)} liters of petrol which cost R{total_cost}")
