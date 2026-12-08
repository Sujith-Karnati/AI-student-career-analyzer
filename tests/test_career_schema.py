
import unittest
from pydantic import ValidationError

from parsers.output_schemas import CareerAssessment


class TestCareerAssessment(unittest.TestCase):

    def setUp(self):

        self.valid_data = {
            "student_summary": (
                "Rahul has Python, SQL and machine learning skills."
            ),
            "target_role": "Data Scientist",
            "strengths": ["Python", "SQL"],
            "skill_gaps": [],
            "recommended_roles": [],
            "readiness_score": 65.0,
            "score_explanation": "Based on available evidence.",
            "learning_roadmap": [],
            "interview_questions": [],
            "limitations": []
        }

    def test_valid_assessment(self):

        assessment = CareerAssessment(**self.valid_data)

        self.assertEqual(
            assessment.target_role,
            "Data Scientist"
        )

        print("Valid assessment: PASS")

    def test_invalid_readiness_score(self):

        data = self.valid_data.copy()
        data["readiness_score"] = 150

        with self.assertRaises(ValidationError):
            CareerAssessment(**data)

        print("Invalid readiness score: PASS")

    def test_missing_required_field(self):

        data = self.valid_data.copy()
        del data["student_summary"]

        with self.assertRaises(ValidationError):
            CareerAssessment(**data)

        print("Missing required field: PASS")

    def test_nullable_readiness_score(self):

        data = self.valid_data.copy()
        data["readiness_score"] = None

        assessment = CareerAssessment(**data)

        self.assertIsNone(assessment.readiness_score)

        print("Nullable readiness score: PASS")


if __name__ == "__main__":
    unittest.main()
