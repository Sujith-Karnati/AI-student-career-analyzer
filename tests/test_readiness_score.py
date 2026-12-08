
import unittest

from services.profile_analyzer import calculate_readiness_score


class TestReadinessScore(unittest.TestCase):

    def test_available_scores(self):
        scores = {
            "technical_skills": 0.80,
            "project_experience": 0.70,
            "problem_solving": None,
            "communication": None,
            "resume_portfolio": 0.60
        }

        result = calculate_readiness_score(scores)

        self.assertIsNotNone(result["readiness_score"])
        self.assertGreaterEqual(result["readiness_score"], 0)
        self.assertLessEqual(result["readiness_score"], 100)

        self.assertEqual(
            len(result["assessed_categories"]), 3
        )

        self.assertEqual(
            len(result["unavailable_categories"]), 2
        )

    def test_all_scores_unavailable(self):
        scores = {
            "technical_skills": None,
            "project_experience": None,
            "problem_solving": None,
            "communication": None,
            "resume_portfolio": None
        }

        result = calculate_readiness_score(scores)

        self.assertIsNone(result["readiness_score"])
        self.assertEqual(result["assessed_categories"], [])

    def test_invalid_score(self):
        scores = {
            "technical_skills": 1.5
        }

        with self.assertRaises(ValueError):
            calculate_readiness_score(scores)


if __name__ == "__main__":
    unittest.main()
