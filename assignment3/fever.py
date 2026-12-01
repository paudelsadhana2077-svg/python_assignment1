

temp_f = float(input("Body temperature (F): "))
platelets = int(input("Platelet count: "))
days = int(input("Days of fever: "))
rash = input("Skin rash (y/n): ").lower()

# Convert Fahrenheit into Celsius
temp_c = (temp_f - 32) * 5 / 9

print("Temperature:", round(temp_c, 1), "C")

# Check patient's condition
if temp_c >= 38 and platelets < 100000:
    print("HIGH risk: go to a hospital today")

elif temp_c >= 38 and (days >= 3 or rash == "y"):
    print("MODERATE risk: get a blood test")

elif temp_c >= 37.5:
    print("Mild fever: rest and drink fluids")

else:
    print("No fever")
