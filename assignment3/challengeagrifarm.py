
import json

# Function 1: Load old farm records from the JSON file
def load_data():
    try:
        with open("farm_data.json", "r", encoding="utf-8") as file:
            activities = json.load(file)
            return activities

    except FileNotFoundError:
        print("No previous records found. Starting a new farm record.")
        return []

    except json.JSONDecodeError:
        print("The JSON file is invalid. Starting with empty records.")
        return []


# Function 2: Save farm records into the JSON file
def save_data(activities):
    try:
        with open("farm_data.json", "w", encoding="utf-8") as file:
            json.dump(activities, file, indent=4)

        print("Farm records saved successfully.")

    except OSError:
        print("Error: Unable to save the farm records.")


# Function 3: Add a new farm activity
def add_activity(activities):
    print("\n--- Add Farm Activity ---")

    date = input("Enter date (YYYY-MM-DD): ")
    crop = input("Enter crop name: ")
    activity = input("Enter activity (Watering/Harvest/Weeding): ")

    try:
        hours = int(input("Enter working hours: "))

        if hours <= 0:
            print("Hours must be greater than zero.")
            return

        new_activity = {
            "date": date,
            "crop": crop,
            "activity": activity,
            "hours": hours
        }

        activities.append(new_activity)
        save_data(activities)

        print("Farm activity added successfully.")

    except ValueError:
        print("Invalid input! Please enter hours as a number.")


# Function 4: View all farm activities
def view_activities(activities):
    print("\n--- Farm Activity Records ---")

    if len(activities) == 0:
        print("No farm activities found.")
    else:
        for record in activities:
            print("Date:", record["date"])
            print("Crop:", record["crop"])
            print("Activity:", record["activity"])
            print("Hours:", record["hours"])
            print("-------------------------")


# Main program
farm_activities = load_data()

while True:
    print("\n=================================")
    print("     MY AGRI FARM MANAGEMENT")
    print("=================================")
    print("1. Add Farm Activity")
    print("2. View Farm Activities")
    print("3. Exit")
    print("=================================")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        add_activity(farm_activities)

    elif choice == "2":
        view_activities(farm_activities)

    elif choice == "3":
        print("Thank you for using My Agri Farm Management System!")
        break

    else:
        print("Invalid choice! Please select 1, 2, or 3.")
