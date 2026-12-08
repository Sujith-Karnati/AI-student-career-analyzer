
from pydantic import BaseModel, Field
from typing import Literal


# ==========================================
# 1. SKILL GAP MODEL
# ==========================================

class SkillGap(BaseModel):

    skill: str = Field(
        description="Name of the missing or weak skill"
    )

    current_evidence: str = Field(
        description="Evidence available in the student's profile"
    )

    importance: Literal["High", "Medium", "Low"] = Field(
        description="Importance of the skill for the selected role"
    )

    recommendation: str = Field(
        description="How the student can improve this skill"
    )


# ==========================================
# 2. RECOMMENDED JOB ROLE MODEL
# ==========================================

class RecommendedRole(BaseModel):

    job_title: str = Field(
        description="Recommended job position"
    )

    reason: str = Field(
        description="Why this role suits the student"
    )

    existing_skills: list[str] = Field(
        description="Relevant existing skills"
    )

    missing_skills: list[str] = Field(
        description="Skills required for this role but not demonstrated"
    )

    preparation: str = Field(
        description="Suggested preparation for this role"
    )


# ==========================================
# 3. LEARNING ROADMAP MODEL
# ==========================================

class RoadmapItem(BaseModel):

    week: str = Field(
        description="Suggested learning week"
    )

    skill: str = Field(
        description="Skill or topic to learn"
    )

    importance: str = Field(
        description="Why this skill is important"
    )

    activity: str = Field(
        description="Suggested learning activity"
    )

    expected_outcome: str = Field(
        description="Expected learning result"
    )

    priority: Literal["High", "Medium", "Low"] = Field(
        description="Learning priority"
    )

    duration: str = Field(
        description="Estimated time required"
    )


# ==========================================
# 4. INTERVIEW QUESTION MODEL
# ==========================================

class InterviewQuestion(BaseModel):

    category: Literal[
        "Technical",
        "Coding",
        "Project",
        "HR"
    ] = Field(
        description="Interview question category"
    )

    question: str = Field(
        description="Interview question"
    )

    purpose: str = Field(
        description="What the interviewer is evaluating"
    )


# ==========================================
# 5. MAIN CAREER ASSESSMENT MODEL
# ==========================================


class CareerAssessment(BaseModel):

    student_summary: str = Field(
        min_length=10,
        description="Overall student profile summary"
    )

    target_role: str = Field(
        description="Selected job role"
    )

    strengths: list[str] = Field(
        default_factory=list,
        description="Evidence-based student strengths"
    )

    skill_gaps: list[SkillGap] = Field(
        default_factory=list,
        description="Identified technical skill gaps"
    )

    recommended_roles: list[RecommendedRole] = Field(
        default_factory=list,
        description="Suitable career recommendations based on available evidence"
    )

    readiness_score: float | None = Field(
        default=None,
        ge=0,
        le=100,
        description="Educational readiness score from 0 to 100, or None if evidence is insufficient"
    )

    score_explanation: str = Field(
        description="Explanation of the readiness score or why it is unavailable"
    )

    learning_roadmap: list[RoadmapItem] = Field(
        default_factory=list,
        description="Personalized learning roadmap based on identified needs"
    )

    interview_questions: list[InterviewQuestion] = Field(
        default_factory=list,
        description="Interview preparation questions based on available evidence"
    )

    limitations: list[str] = Field(
        default_factory=list,
        description="Missing information and assessment limitations"
    )
