
from pydantic import BaseModel, Field, field_validator


class StudentProfile(BaseModel):

    student_name: str = Field(min_length=2)

    # Academic information can be missing
    qualification: str = "Not provided"
    branch: str = "Not provided"

    graduation_year: int | None = Field(
        default=None,
        ge=2000,
        le=2100
    )

    academic_score: str = "Not provided"

    # Skills can be empty for incomplete profiles
    programming_skills: list[str] = Field(
        default_factory=list
    )

    technical_skills: list[str] = Field(
        default_factory=list
    )

    projects: list[str] = Field(
        default_factory=list
    )

    internship: str = "Not provided"

    certifications: list[str] = Field(
        default_factory=list
    )

    career_interest: str

    target_role: str

    @field_validator(
        "student_name",
        "career_interest",
        "target_role"
    )
    @classmethod
    def validate_required_text(cls, value):

        if not value or not value.strip():
            raise ValueError("This field cannot be empty")

        return value.strip()

    @field_validator(
        "qualification",
        "branch",
        "academic_score",
        "internship"
    )
    @classmethod
    def clean_optional_text(cls, value):

        if not value or not value.strip():
            return "Not provided"

        return value.strip()

    @field_validator(
        "programming_skills",
        "technical_skills",
        "projects",
        "certifications"
    )
    @classmethod
    def clean_list_values(cls, values):

        return [
            item.strip()
            for item in values
            if item and item.strip()
        ]
