
import unittest

from services.career_analyzer import analyze_student

from tests.test_profiles import (
    BEGINNER_PROFILE,
    INTERMEDIATE_PROFILE,
    ADVANCED_PROFILE,
    INCOMPLETE_PROFILE
)


class TestEndToEnd(unittest.TestCase):

    def check_assessment(self, profile):

        assessment = analyze_student(profile)

        self.assertTrue(
            assessment.student_summary
        )

        self.assertTrue(
            assessment.target_role
        )

        self.assertIsInstance(
            assessment.strengths,
            list
        )

        self.assertIsInstance(
            assessment.skill_gaps,
            list
        )

        self.assertIsInstance(
            assessment.learning_roadmap,
            list
        )

        self.assertIsInstance(
            assessment.interview_questions,
            list
        )

        return assessment

    def test_beginner_analysis(self):

        result = self.check_assessment(BEGINNER_PROFILE)

        print("Beginner analysis completed.")

    def test_intermediate_analysis(self):

        result = self.check_assessment(INTERMEDIATE_PROFILE)

        print("Intermediate analysis completed.")

    def test_advanced_analysis(self):

        result = self.check_assessment(ADVANCED_PROFILE)

        print("Advanced analysis completed.")

    def test_incomplete_analysis(self):

        result = self.check_assessment(INCOMPLETE_PROFILE)

        print("Incomplete profile analysis completed.")


if __name__ == "__main__":
    unittest.main()
