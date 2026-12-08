
from prompts.roadmap_prompt import learning_roadmap_prompt
from models.llm_config import get_llm


llm = get_llm()


student_data = {

    "student_name": "Rahul",

    "target_role": "Data Scientist",

    "technical_skills": "Python, SQL, Pandas, ML",

    "projects": "Sales Prediction and Customer Segmentation",

    "skill_gaps": "Statistics, Feature Engineering, Deployment",

    "available_time": "3 hours per day"
}


chain = learning_roadmap_prompt | llm

response = chain.invoke(student_data)


print("\nPERSONALIZED LEARNING ROADMAP\n")

print(response.content)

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

        self.assertAlmostEqual(
            result["readiness_score"],
            71.82,
            places=2
        )

        print("Readiness score test: PASS")

    def test_all_scores_unavailable(self):

        scores = {
            "technical_skills": None,
            "project_experience": None,
            "problem_solving": None,
            "communication": None,
            "resume_portfolio": None
        }

        result = calculate_readiness_score(scores)

        self.assertIsNone(
            result["readiness_score"]
        )

        print("Unavailable score test: PASS")

    def test_invalid_score(self):

        scores = {
            "technical_skills": 1.5
        }

        with self.assertRaises(ValueError):
            calculate_readiness_score(scores)


if __name__ == "__main__":
    unittest.main()
