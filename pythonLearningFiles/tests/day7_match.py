required_skills = ["TypeScript", "FastAPI", "SQL"]
my_skills = ["sql", "typescript"]


def match_skills(required_skills, my_skills) -> dict[str, dict[str]]:
    matched_skills = []
    missing_skills = []
    norminazed_my_skills = [skill.lower() for skill in my_skills]

    for required_skill in required_skills:
        if required_skill.lower() in norminazed_my_skills:
            matched_skills.append(required_skill)
        else:
            missing_skills.append(required_skill)

    return {"matched": matched_skills, "missing": missing_skills}


result = match_skills(required_skills, my_skills)

print(result)
