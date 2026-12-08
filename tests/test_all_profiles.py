
import unittest

from utils.validators import StudentProfile

from tests.test_profiles import (
    BEGINNER_PROFILE,
    INTERMEDIATE_PROFILE,
    ADVANCED_PROFILE,
    INCOMPLETE_PROFILE
)


class TestAllProfiles(unittest.TestCase):

    def test_beginner(self):
        student = StudentProfile(**BEGINNER_PROFILE)
        self.assertEqual(student.student_name, "Arun")

    def test_intermediate(self):
        student = StudentProfile(**INTERMEDIATE_PROFILE)
        self.assertEqual(student.student_name, "Rahul")

    def test_advanced(self):
        student = StudentProfile(**ADVANCED_PROFILE)
        self.assertEqual(student.student_name, "Priya")

    def test_incomplete(self):
        student = StudentProfile(**INCOMPLETE_PROFILE)

        self.assertEqual(student.technical_skills, [])
        self.assertEqual(student.projects, [])
        self.assertIsNone(student.graduation_year)


if __name__ == "__main__":
    unittest.main()
