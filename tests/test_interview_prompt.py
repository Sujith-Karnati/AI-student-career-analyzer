
from prompts.interview_prompt import interview_preparation_prompt
from models.llm_config import get_llm


llm = get_llm()


student_data = {

    "student_name": "Rahul",

    "qualification": "B.Tech CSE",

    "target_role": "Data Scientist",

    "programming_skills": "Python, Java",

    "technical_skills": "SQL, Pandas, Machine Learning",

    "projects": "Sales Prediction and Customer Segmentation",

    "internship": "No internship experience"
}


chain = interview_preparation_prompt | llm

response = chain.invoke(student_data)


print("\nINTERVIEW PREPARATION\n")

print(response.content)
