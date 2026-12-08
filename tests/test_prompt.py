
from langchain_core.prompts import ChatPromptTemplate

# Step 1: Create a chat prompt template
prompt = ChatPromptTemplate.from_messages([

    # System message
    (
        "system",
        "You are an experienced career guidance assistant. "
        "Analyze student profiles carefully. "
        "Give realistic and evidence-based recommendations."
    ),

    # Human message
    (
        "human",
        """
        Student Name: {student_name}

        Qualification: {qualification}

        Technical Skills: {skills}

        Target Job Role: {target_role}

        Analyze this student's profile and provide
        a short career assessment.
        """
    )
])


# Step 2: Prepare student information
student_data = {
    "student_name": "Rahul",
    "qualification": "B.Tech Computer Science",
    "skills": "Python, SQL, Pandas, Machine Learning",
    "target_role": "Data Scientist"
}


# Step 3: Format the prompt
formatted_prompt = prompt.invoke(student_data)


# Step 4: Display formatted messages
print("\nFORMATTED PROMPT:\n")

for message in formatted_prompt.messages:
    print("Role:", message.type)
    print("Content:", message.content)
    print("-" * 50)
