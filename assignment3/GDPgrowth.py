
# Given GDP and inflation data
gdp = {
    2021: 36.9,
    2022: 39.5,
    2023: 40.8,
    2024: 42.9
}

inflation = {
    2022: 7.7,
    2023: 5.4,
    2024: 4.1
}


# Function 1: Calculate future price using a loop
def future_price(price, rate, years):
    for i in range(years):
        price = price + (price * rate / 100)
    return price


# Function 2: Calculate future price using recursion
def future_price_rec(price, rate, years):
    if years == 0:
        return price
    else:
        new_price = price + (price * rate / 100)
        return future_price_rec(new_price, rate, years - 1)


# Function 3: Calculate GDP growth rate
def growth_rate(old, new):
    return ((new - old) / old) * 100


# Calculate future momo price
price = future_price(150, 6.5, 5)
print("Momo plate Rs 150 after 5 years at 6.5%:", round(price, 2))

# Calculate using recursion
price_rec = future_price_rec(150, 6.5, 5)
print("Same answer with recursion:", round(price_rec, 2))


# Calculate GDP growth and real growth
for year in inflation:
    old_gdp = gdp[year - 1]
    new_gdp = gdp[year]

    gdp_growth = growth_rate(old_gdp, new_gdp)
    inflation_rate = inflation[year]

    real_growth = gdp_growth - inflation_rate

    print(year, ": GDP growth", round(gdp_growth, 2),
          "%, inflation", inflation_rate,
          "%, real growth", round(real_growth, 2), "%")
