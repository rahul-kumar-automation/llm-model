import os

from langchain.messages import SystemMessage,HumanMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
os.environ["LANGSMITH_PROJECT"] = "chatbot-with-openrouter"

llm = ChatOpenAI(
    model="nvidia/nemotron-3.5-super-vl:free",
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
    temperature=0.7
)

chat_history = [
    SystemMessage(content="You are a helpful AI assistant.")
]
while True:
    question = input("Ask your question: ").strip()

    # Check exit condition
    if question.lower() in ("exit", "quit"):
        print("Exiting the program.")
        break

    # Validate question
    if not question:
        print("Please enter a valid question.")
        continue

    chat_history.append(HumanMessage(content=question))    
    # Invoke LLM
    response = llm.invoke(chat_history)
    
    chat_history.append(response)

    print("Type of response from the model:", type(response))
    print(response.content)