def compare_skills(resume_skills, job_description):

    job_words = job_description.lower()

    matched = []
    missing = []

    for skill in resume_skills:

        if skill.lower() in job_words:
            matched.append(skill)

    skill_db = [
        "Python",
        "Java",
        "Machine Learning",
        "Deep Learning",
        "Data Science",
        "Flask",
        "MySQL",
        "SQL",
        "GitHub",
        "AWS",
        "Docker",
        "NLP",
        "Computer Vision",
        "React"
    ]

    for skill in skill_db:

        if skill.lower() in job_words and skill not in matched:
            missing.append(skill)

    return matched, missing