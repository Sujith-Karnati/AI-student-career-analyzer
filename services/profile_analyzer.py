
def calculate_readiness_score(scores):

    """
    Calculate placement readiness using
    only the categories that have been assessed.

    Scores must be between 0 and 1.
    """

    weights = {

        "technical_skills": 0.30,

        "project_experience": 0.25,

        "problem_solving": 0.15,

        "communication": 0.15,

        "resume_portfolio": 0.15
    }


    weighted_total = 0

    assessed_weight = 0

    assessed_categories = []

    unavailable_categories = []


    for category, weight in weights.items():

        score = scores.get(category)


        # Skip categories without evidence
        if score is None:

            unavailable_categories.append(category)

            continue


        # Validate score
        if not isinstance(score, (int, float)) or isinstance(score, bool):
            raise ValueError(
                f"{category} must have a numeric score"
            )

        if not 0 <= score <= 1:

            raise ValueError(
                f"{category} score must be between 0 and 1"
            )


        weighted_total += weight * score

        assessed_weight += weight

        assessed_categories.append(category)


    # No available evidence
    if assessed_weight == 0:

        return {

            "readiness_score": None,

            "assessed_categories": [],

            "unavailable_categories": unavailable_categories,

            "explanation": "Insufficient evidence to calculate a readiness score."
        }


    # Normalize the assessed weights
    readiness_score = (
        weighted_total / assessed_weight
    ) * 100


    return {

        "readiness_score": round(readiness_score, 2),

        "assessed_categories": assessed_categories,

        "unavailable_categories": unavailable_categories,

        "explanation": (
            "The score uses only assessed categories. "
            "Unavailable categories are excluded and "
            "the remaining weights are normalized."
        )
    }
