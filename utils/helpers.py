from models.job import SkillRequirement


def matches_skill_group(all_skills: list[str], my_skills: list[str]):
    """Return True if any skill in the group matches, ignoring case."""
    normalized_my_skills = [skill.lower() for skill in my_skills]
    normalized_all_skills = [skill.lower() for skill in all_skills]

    for skill in normalized_my_skills:
        if skill in normalized_all_skills:
            return True
    return False


def match_skill_groups(all_skill_groups: list[SkillRequirement], my_skills: list[str]):
    matched = {"matched": [], "missing": []}
    for all_skills_group in all_skill_groups:
        result = matches_skill_group(all_skills_group.any_of, my_skills)
        if result is True:
            matched["matched"].append(all_skills_group.label)
        else:
            matched["missing"].append(all_skills_group.label)
    return matched


def get_ungrouped_skills(all_skills: list, all_skill_groups: list[SkillRequirement]):
    ungrouped_skills = []
    group_skills = set()
    for group in all_skill_groups:
        for option in group.any_of:
            group_skills.add(option.lower())

    for skill in all_skills:
        if skill.lower() not in group_skills:
            ungrouped_skills.append(skill)

    return ungrouped_skills
