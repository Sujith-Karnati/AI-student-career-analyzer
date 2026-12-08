
from prompts.career_prompt import career_recommendation_prompt
from models.llm_config import get_llm


llm = get_llm()


student_data = {

    "student_name": "Rahul",

    "qualification": "B.Tech",

    "branch": "Computer Science",

    "programming_skills": "Python, Java",

    "technical_skills": "SQL, Pandas, Machine Learning",

    "projects": "Sales Prediction, Customer Segmentation",

    "internship": "No internship",

    "career_interest": "Data Science",

    "target_role": "Data Scientist"
}


chain = career_recommendation_prompt | llm

response = chain.invoke(student_data)


print("\nCAREER RECOMMENDATIONS\n")

print(response.content)
