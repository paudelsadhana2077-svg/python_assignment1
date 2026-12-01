# Food prices
momo_price = 180
thakali_price = 450
lassi_price = 120

# Food quantities
momo_qty = 2
thakali_qty = 1
lassi_qty = 3

# Other values
friends = 3
service_rate = 10
vat_rate = 13
note = 500

# Calculate subtotal
subtotal = (momo_price * momo_qty) + (thakali_price * thakali_qty) + (lassi_price * lassi_qty)

# Calculate service charge
service = subtotal * service_rate / 100

# Calculate VAT
vat = (subtotal + service) * vat_rate / 100

# Calculate grand total
grand_total = subtotal + service + vat

# Divide bill among friends
each_friend = grand_total / friends

# Calculate Rs 500 notes and remaining amount
notes = int(grand_total // note)
remaining = grand_total % note

# Display results
print(f"Subtotal : Rs {subtotal:.2f}")
print(f"Service (10%) : Rs {service:.2f}")
print(f"VAT (13%) : Rs {vat:.2f}")
print(f"Grand total : Rs {grand_total:.2f}")
print(f"Each friend : Rs {each_friend:.2f}")

print(f"Rs 500 notes needed: {notes} | remaining Rs {remaining:.2f}")

# Display data types
print(type(subtotal))
print(type(grand_total))