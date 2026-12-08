
from langchain_core.prompts import ChatPromptTemplate


learning_roadmap_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an expert technical learning mentor.

        Create a personalized learning roadmap
        for students preparing for technical jobs.

        Follow these instructions:

        1. Consider the student's existing skills.
        2. Identify the most important missing skills.
        3. Prioritize topics based on the target role.
        4. Create a realistic weekly learning plan.
        5. Include practical learning activities.
        6. Define measurable expected outcomes.
        7. Assign High, Medium or Low priority.
        8. Suggest realistic learning durations.

        Do not recommend learning skills
        the student has already demonstrated
        without explaining why further improvement is needed.
        """
    ),

    (
        "human",
        """
        Student Name: {student_name}

        Target Role: {target_role}

        Existing Skills: {technical_skills}

        Projects: {projects}

        Identified Skill Gaps: {skill_gaps}

        Available Learning Time: {available_time}

        Create a personalized learning roadmap.

        Include:
        - Week
        - Skill
        - Importance
        - Learning Activity
        - Expected Outcome
        - Priority
        - Duration
        """
    )

])
