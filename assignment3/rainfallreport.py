

temps = [18.5, 21.0, 22.4, 19.8, 24.1, 25.3, 20.2]
rain = [0, 12.5, 70.2, 118.0, 3.4, 0, 66.0]


average = sum(temps) / len(temps)
print("Average temperature:", round(average, 2), "C")


hottest = max(temps)
hottest_day = temps.index(hottest) + 1
print("Hottest:", hottest, "C on day", hottest_day)


sorted_temps = sorted(temps)
print("Sorted:", sorted_temps)


last_3_days = temps[-3:]
print("Last 3 days:", last_3_days)


above_average = [
    i + 1 for i in range(len(temps)) if temps[i] > average
]
print("Days above average:", above_average)


heavy_rain = [
    i + 1 for i in range(len(rain)) if rain[i] >= 64.5
]
print("Heavy rain days (>= 64.5 mm):", heavy_rain)


dry_days = rain.count(0)
total_rain = sum(rain)
print("Dry days:", dry_days, "| total rain:", total_rain, "mm")


temps.append(23.0)
rain.append(80.5)


wettest = max(rain)
wettest_day = rain.index(wettest) + 1

print("After adding day 8:", len(temps),
      "days, wettest:", wettest, "mm")
