from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

# It's good practice to handle the case where the API key might not be set
groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise ValueError("GROQ_API_KEY not found in .env file or environment variables")

# Changed the model_name to a currently active and free model
llm = ChatGroq(groq_api_key=groq_api_key, model_name="llama3-8b-8192")

if __name__ == "__main__":
    try:
        response = llm.invoke("Two most important ingredients in samosa are ")
        print(response.content)
    except Exception as e:
        print(f"An error occurred: {e}")