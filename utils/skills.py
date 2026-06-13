SKILLS_DB = [
    "Python",
    "Java",
    "C++",
    "Machine Learning",
    "Deep Learning",
    "Data Science",
    "Pandas",
    "NumPy",
    "Flask",
    "React",
    "Node.js",
    "MySQL",
    "SQL",
    "Git",
    "GitHub",
    "Spring Boot",
    "HTML",
    "CSS",
    "JavaScript"
]

def extract_skills(text):

    found_skills = []

    for skill in SKILLS_DB:

        if skill.lower() in text.lower():
            found_skills.append(skill)

    return found_skills