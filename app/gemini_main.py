import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()
os.environ["LANGSMITH_PROJECT"] = "chatbot-with-gemini"

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0
)

response = llm.invoke("Hello, how are you?")
print("Type of response from the model:", type(response))
print(response.content)
