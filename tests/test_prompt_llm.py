
from langchain_core.prompts import ChatPromptTemplate
from models.llm_config import get_llm


# Step 1: Get the Groq model
llm = get_llm()


# Step 2: Create the prompt template
prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an expert student career guidance assistant.

        Analyze student profiles based only on the
        information provided.

        Identify strengths and improvement areas.

        Never invent skills or experience.
        """
    ),

    (
        "human",
        """
        Student Name: {student_name}

        Qualification: {qualification}

        Technical Skills: {skills}

        Projects: {projects}

        Target Role: {target_role}

        Provide a career assessment for this student.
        """
    )
])


# Step 3: Prepare student information
student_data = {
    "student_name": "Rahul",
    "qualification": "B.Tech CSE",
    "skills": "Python, SQL, Pandas, Machine Learning",
    "projects": "Sales Prediction and Customer Segmentation",
    "target_role": "Data Scientist"
}


# Step 4: Create a LangChain chain
chain = prompt | llm


# Step 5: Execute the chain
response = chain.invoke(student_data)


# Step 6: Display the response
print("\nCAREER ANALYSIS:\n")

print(response.content)
