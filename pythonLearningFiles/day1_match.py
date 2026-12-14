required_skills = ["python", "React", "Docker"]
my_skills = ["python", "react"]
skills = {"python", "react", "react"}


def match_skills(required_skills, my_skills) -> dict[str, list[str]]:
    matched_skills = []
    missing_skills = []
    normalized_my_skills = [skill.lower() for skill in my_skills]
    for skill in required_skills:
        if skill.lower() in normalized_my_skills:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    return {"matched": matched_skills, "missing": missing_skills}


result = match_skills(required_skills, my_skills)
print(len(result["matched"]))
print(result["matched"])
print(result["missing"])
