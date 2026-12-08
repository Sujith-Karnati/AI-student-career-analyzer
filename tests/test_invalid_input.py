
import unittest

from pydantic import ValidationError

from utils.validators import StudentProfile
from parsers.output_schemas import CareerAssessment


class TestInvalidInput(unittest.TestCase):

    def setUp(self):

        self.valid_profile = {
            "student_name": "Rahul",
            "qualification": "B.Tech",
            "branch": "CSE",
            "graduation_year": 2026,
            "academic_score": "8.5 CGPA",
            "programming_skills": ["Python"],
            "technical_skills": ["SQL"],
            "projects": [],
            "internship": "Not provided",
            "certifications": [],
            "career_interest": "Data Science",
            "target_role": "Data Scientist"
        }

    def test_invalid_graduation_year(self):

        data = self.valid_profile.copy()
        data["graduation_year"] = 1800

        with self.assertRaises(ValidationError):
            StudentProfile(**data)

    def test_empty_student_name(self):

        data = self.valid_profile.copy()
        data["student_name"] = " "

        with self.assertRaises(ValidationError):
            StudentProfile(**data)

    def test_invalid_readiness_score(self):

        with self.assertRaises(ValidationError):

            CareerAssessment(
                student_summary="A student profile summary.",
                target_role="Data Scientist",
                strengths=["Python"],
                skill_gaps=[],
                recommended_roles=[],
                readiness_score=150,
                score_explanation="Invalid test score",
                learning_roadmap=[],
                interview_questions=[],
                limitations=[]
            )

    def test_missing_required_student_name(self):

        data = self.valid_profile.copy()
        del data["student_name"]

        with self.assertRaises(ValidationError):
            StudentProfile(**data)


if __name__ == "__main__":
    unittest.main()
