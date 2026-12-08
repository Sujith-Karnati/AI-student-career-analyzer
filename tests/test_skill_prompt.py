
from prompts.skill_prompt import skill_analysis_prompt
from models.llm_config import get_llm


# Initialize model
llm = get_llm()


# Student information
student_data = {

    "student_name": "Rahul",

    "target_role": "Data Scientist",

    "programming_skills": "Python, Java",

    "technical_skills": "SQL, Pandas, Machine Learning",

    "projects": "Sales Prediction and Customer Segmentation",

    "internship": "No internship experience"
}


# Create chain
chain = skill_analysis_prompt | llm


# Generate analysis
response = chain.invoke(student_data)


# Display output
print("\nTECHNICAL SKILL ANALYSIS\n")

print(response.content)
