from pydantic import BaseModel


class SkillRequirement(BaseModel):
    label: str
    any_of: list[str]


requirement = SkillRequirement(
    label="component-based frontend framework", any_of=["react", "vue.js"]
)
