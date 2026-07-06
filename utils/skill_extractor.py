def extract_skills(text):

    with open("data/skills.txt", "r") as file:
        skills = [skill.strip() for skill in file.readlines()]

    found_skills = []

    text = text.lower()

    for skill in skills:
        if skill.lower() in text:
            found_skills.append(skill)

    return sorted(list(set(found_skills)))
