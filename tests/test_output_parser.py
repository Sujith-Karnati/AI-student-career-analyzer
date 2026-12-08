
from pydantic import BaseModel, Field
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate

from models.llm_config import get_llm


# STEP 1: Define the expected output structure

class CareerAssessment(BaseModel):

    student_name: str = Field(
        description="Name of the student"
    )

    target_role: str = Field(
        description="Selected job role"
    )

    strengths: list[str] = Field(
        description="List of student's strengths"
    )

    skill_gaps: list[str] = Field(
        description="Skills that need improvement"
    )

    readiness_score: float = Field(
        ge=0,
        le=100,
        description="Readiness score between 0 and 100"
    )


# STEP 2: Create Pydantic Output Parser

parser = PydanticOutputParser(
    pydantic_object=CareerAssessment
)


# STEP 3: Get format instructions

format_instructions = parser.get_format_instructions()


# STEP 4: Create Prompt Template

prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an expert student career advisor.

        Analyze the student's profile carefully.

        Return the response according to the
        following format instructions:

        {format_instructions}
        """
    ),

    (
        "human",
        """
        Student Name: {student_name}

        Skills: {skills}

        Projects: {projects}

        Target Role: {target_role}

        Analyze the student's career readiness.
        """
    )

])


# STEP 5: Initialize Groq model

llm = get_llm()


# STEP 6: Create the chain

chain = prompt | llm


# STEP 7: Prepare student information

student_data = {

    "student_name": "Rahul",

    "skills": "Python, SQL, Machine Learning",

    "projects": "Sales Prediction and Customer Segmentation",

    "target_role": "Data Scientist",

    "format_instructions": format_instructions

}


# STEP 8: Invoke the model

response = chain.invoke(student_data)


# STEP 9: Parse the response

parsed_result = parser.parse(response.content)


# STEP 10: Display structured output

print("\nSTRUCTURED CAREER ASSESSMENT\n")

print(parsed_result)

print("\nSTUDENT NAME:")
print(parsed_result.student_name)

print("\nSTRENGTHS:")
print(parsed_result.strengths)

print("\nSKILL GAPS:")
print(parsed_result.skill_gaps)

print("\nREADINESS SCORE:")
print(parsed_result.readiness_score)

print("\nPYTHON DICTIONARY:")
print(parsed_result.model_dump())
