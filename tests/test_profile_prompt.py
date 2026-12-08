
from prompts.profile_prompt import profile_summary_prompt
from models.llm_config import get_llm


# Step 1: Initialize the LLM
llm = get_llm()


# Step 2: Prepare student data
student_data = {
    "student_name": "Rahul",
    "qualification": "B.Tech",
    "branch": "Computer Science",
    "graduation_year": "2026",
    "academic_score": "8.5 CGPA",
    "programming_skills": "Python, Java",
    "technical_skills": "SQL, Pandas, Machine Learning",
    "projects": "Sales Prediction, Customer Segmentation",
    "internship": "No internship experience",
    "certifications": "Python Certification",
    "career_interest": "Data Science",
    "target_role": "Data Scientist"
}


# Step 3: Connect prompt and LLM
chain = profile_summary_prompt | llm


# Step 4: Generate profile summary
response = chain.invoke(student_data)


# Step 5: Display the result
print("\nSTUDENT PROFILE SUMMARY\n")

print(response.content)
