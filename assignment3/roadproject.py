
import csv

with open("roads.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    
    writer.writerow([
        "project", "district", "length_km",
        "budget_crore", "spent_crore", "progress"
    ])


    writer.writerow(["Mid-Hill Link", "Kaski", 42, 120, 96, 85])
    writer.writerow(["Valley Ring Road", "Kathmandu", 27, 300, 210, 60])
    writer.writerow(["Terai Feeder", "Bara", 18, 40, 44, 100])
    writer.writerow(["Mountain Access", "Solukhumbu", 35, 150, 30, 15])


projects = []

with open("roads.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        
        length = float(row["length_km"])
        budget = float(row["budget_crore"])
        spent = float(row["spent_crore"])
        progress = int(row["progress"])

        
        cost_per_km = budget / length

        
        if progress == 100:
            status = "Completed"
        elif progress >= 50:
            status = "On track"
        else:
            status = "Delayed"

        
        if spent > budget:
            over_budget = "YES"
        else:
            over_budget = "no"

        
        project = {
            "project": row["project"],
            "district": row["district"],
            "length_km": length,
            "budget_crore": budget,
            "spent_crore": spent,
            "progress": progress,
            "cost_per_km": round(cost_per_km, 2),
            "status": status,
            "over_budget": over_budget
        }

        projects.append(project)


for project in projects:
    print(
        project["project"],
        project["cost_per_km"],
        "crore/km",
        project["status"],
        "over budget:",
        project["over_budget"]
    )


with open("roads_report.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = [
        "project", "district", "length_km",
        "budget_crore", "spent_crore", "progress",
        "cost_per_km", "status", "over_budget"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(projects)

print("Saved roads_report.csv with", len(projects), "projects")
