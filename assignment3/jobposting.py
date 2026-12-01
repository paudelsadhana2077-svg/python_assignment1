

postings = [
    "Data Analyst | Kathmandu | 60000 | python, sql, excel",
    " web developer|Pokhara|45000|html, css, javascript ",
    "ML Engineer | Lalitpur | 95000 | Python, Machine Learning, SQL"
]

my_skills = {"python", "sql", "html"}


jobs = []

for posting in postings:
    parts = posting.split("|")

    title = parts[0].strip().title()
    title = title.replace("Ml", "ML")

    city = parts[1].strip().title()
    salary = int(parts[2].strip())

    skills = []
    for skill in parts[3].split(","):
        skills.append(skill.strip().lower())

    job = {
        "title": title,
        "city": city,
        "salary": salary,
        "skills": skills
    }

    jobs.append(job)


for job in jobs:
    match_count = 0

    for skill in job["skills"]:
        if skill in my_skills:
            match_count += 1

    print(
        f'{job["title"]} {job["city"]} '
        f'NPR {job["salary"]:,} '
        f'match {match_count}/{len(job["skills"])}'
    )

# 4. Find jobs needing Python
python_jobs = []

for job in jobs:
    if "python" in job["skills"]:
        python_jobs.append(job["title"])

print("Jobs needing Python:", python_jobs)


highest_job = jobs[0]

for job in jobs:
    if job["salary"] > highest_job["salary"]:
        highest_job = job

print("Highest salary:", highest_job["title"])


first_title = jobs[0]["title"]
capital_title = first_title.upper()


letter_count = len(first_title.replace(" ", ""))

print("Title in capitals:", capital_title, "| letters:", letter_count)
