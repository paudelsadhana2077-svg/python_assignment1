

heroes = {
    "Layla": {"role": "Marksman", "matches": 40, "wins": 26},
    "Tigreal": {"role": "Tank", "matches": 25, "wins": 12},
    "Gusion": {"role": "Assassin", "matches": 32, "wins": 21},
    "Miya": {"role": "Marksman", "matches": 18, "wins": 8}
}


best_hero = ""
best_rate = 0

for name, details in heroes.items():
    win_rate = (details["wins"] / details["matches"]) * 100

    print(name, details["role"], "win rate", round(win_rate, 1), "%")

    if win_rate > best_rate:
        best_rate = win_rate
        best_hero = name

print("Best hero:", best_hero, "(", round(best_rate, 1), "%)")


heroes["Layla"]["matches"] += 1
heroes["Layla"]["wins"] += 1


heroes["Franco"] = {
    "role": "Tank",
    "matches": 5,
    "wins": 3
}


role_groups = {}

for name, details in heroes.items():
    role = details["role"]

    role_groups.setdefault(role, []).append(name)


for role, names in role_groups.items():
    print(role + ":", names)


print("Layla now:", heroes["Layla"])
