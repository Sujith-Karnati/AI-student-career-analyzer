
from langchain_core.output_parsers import PydanticOutputParser

from models.llm_config import get_llm

from prompts.assessment_prompt import assessment_prompt

from parsers.output_schemas import CareerAssessment

from utils.validators import StudentProfile

from services.profile_analyzer import calculate_readiness_score


# ==========================================
# STEP 1: INITIALIZE MODEL AND PARSER
# ==========================================

llm = get_llm()

parser = PydanticOutputParser(
    pydantic_object=CareerAssessment
)


# ==========================================
# STEP 2: CREATE COMPLETE ANALYSIS FUNCTION
# ==========================================

def analyze_student(student_data):

    # Validate the student profile
    student = StudentProfile(**student_data)

    # Convert validated profile into dictionary
    profile = student.model_dump()

    # Prepare initial evidence-based scoring inputs
    # Only score categories with an actual assessment.

    scores = {

        "technical_skills": None,

        "project_experience": None,

        "problem_solving": None,

        "communication": None,

        "resume_portfolio": None
    }

    # Do not invent category scores.
    # These remain unavailable until an explicit
    # evidence-based scoring rubric is implemented.

    readiness = calculate_readiness_score(scores)


    # ======================================
    # STEP 3: PREPARE PROMPT INPUT
    # ======================================

    prompt_data = {

        **profile,

        "programming_skills": ", ".join(
            profile["programming_skills"]
        ),

        "technical_skills": ", ".join(
            profile["technical_skills"]
        ),

        "projects": ", ".join(
            profile["projects"]
        ) or "Not provided",

        "certifications": ", ".join(
            profile["certifications"]
        ) or "Not provided",

        "readiness_score": readiness["readiness_score"],

        "assessed_categories": ", ".join(
            readiness["assessed_categories"]
        ) or "None",

        "unavailable_categories": ", ".join(
            readiness["unavailable_categories"]
        ),

        "score_explanation": readiness["explanation"],

        "format_instructions": parser.get_format_instructions()

    }


    # ======================================
    # STEP 4: CREATE LANGCHAIN CHAIN
    # ======================================

    chain = assessment_prompt | llm


    # ======================================
    # STEP 5: INVOKE MODEL
    # ======================================

    response = chain.invoke(prompt_data)


    # ======================================
    # STEP 6: PARSE RESPONSE
    # ======================================

    assessment = parser.parse(response.content)


    # ======================================
    # STEP 7: RETURN FINAL RESULT
    # ======================================

    return assessment
