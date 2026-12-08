
from models.llm_config import get_llm


# Step 1: Get the Groq model
llm = get_llm()


# Step 2: Prepare a test prompt
prompt = "Explain Generative AI in simple words."


# Step 3: Send the prompt to the LLM
response = llm.invoke(prompt)


# Step 4: Display the response
print("\nGroq Response:\n")

print(response.content)
