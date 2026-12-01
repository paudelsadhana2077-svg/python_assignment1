

level = 17.2
rise = 0.3
hour = 0

warning_sent = False

while level < 24:

    hour += 1

    level = level + rise

    print("Hour", hour, ":", round(level, 1), "m")

   
    rise += 0.2

 
    if level >= 20 and warning_sent == False:
        print("WARNING: level crossed 20.0 m - alert villages")
        warning_sent = True

    if hour >= 48:
        print("Stopped: 48-hour safety limit reached")
        break


if level >= 24:
    print("DANGER level reached after", hour, "hours - EVACUATE")
