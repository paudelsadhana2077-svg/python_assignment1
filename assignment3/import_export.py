
trade = [
    ("Carpet", "USA", "export", 12.5),
    ("Petroleum", "India", "import", 210.0),
    ("Tea", "India", "export", 8.2),
    ("Pashmina", "UK", "export", 6.1),
    ("Vehicles", "Japan", "import", 45.3),
    ("Cardamom", "India", "export", 9.7)
]


total_exports = 0
total_imports = 0

for product, country, kind, value in trade:
    if kind == "export":
        total_exports += value
    elif kind == "import":
        total_imports += value

trade_balance = total_exports - total_imports

print("Exports:", total_exports, "M USD, Imports:", total_imports, "M USD")
print("Trade balance:", round(trade_balance, 1), "M USD")


top_product = ""
top_value = 0

for product, country, kind, value in trade:
    if kind == "export" and value > top_value:
        top_product = product
        top_value = value

print("Top export:", top_product, top_value)


partners = set()

for product, country, kind, value in trade:
    partners.add(country)

print("Trading partners:", sorted(partners))


print("First record:", trade[0], "-> product:", trade[0][0])


india_deals = 0

for product, country, kind, value in trade:
    if country == "India":
        india_deals += 1

print("Deals with India:", india_deals)


