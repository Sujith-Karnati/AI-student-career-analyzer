
import unittest

from utils.validators import StudentProfile

from tests.test_profiles import (
    BEGINNER_PROFILE,
    INTERMEDIATE_PROFILE,
    ADVANCED_PROFILE,
    INCOMPLETE_PROFILE
)


class TestStudentProfile(unittest.TestCase):

    def test_beginner_profile(self):

        student = StudentProfile(**BEGINNER_PROFILE)

        self.assertEqual(
            student.student_name,
            "Arun"
        )

        print("Beginner profile: PASS")

    def test_intermediate_profile(self):

        student = StudentProfile(**INTERMEDIATE_PROFILE)

        self.assertEqual(
            student.student_name,
            "Rahul"
        )

        print("Intermediate profile: PASS")

    def test_advanced_profile(self):

        student = StudentProfile(**ADVANCED_PROFILE)

        self.assertEqual(
            student.student_name,
            "Priya"
        )

        print("Advanced profile: PASS")

    def test_incomplete_profile(self):

        student = StudentProfile(**INCOMPLETE_PROFILE)

        self.assertEqual(
            student.technical_skills,
            []
        )

        self.assertEqual(
            student.projects,
            []
        )

        self.assertIsNone(
            student.graduation_year
        )

        print("Incomplete profile: PASS")


if __name__ == "__main__":
    unittest.main()
