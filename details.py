from pydantic import BaseModel, Field


class Details(BaseModel):
    name: str
    email: str | None = None
    phone: str | None = None
    experience: float | None = Field(
        default=None,
        description="Total professional experience in years, including internships"
    )
    previous_company: list[str] = Field(default_factory=list)
    projects: list[str] = Field(default_factory=list)
    skills: list[str] = Field(default_factory=list)
    education: list[str] = Field(default_factory=list)
    certifications: list[str] = Field(default_factory=list)
    graduation_year: int | None = None
    linkedin: str | None = None
    github: str | None = None
