import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage

# Load environment variables from .env file
load_dotenv()

def main():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Please set your OPENAI_API_KEY in a .env file.")
        return

    # Initialize the ChatOpenAI model
    chat = ChatOpenAI(temperature=0.7, model="gpt-3.5-turbo")

    print("Chatbot initialized! Type 'exit' to quit.")
    
    messages = [
        SystemMessage(content="You are a helpful assistant.")
    ]

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        
        messages.append(HumanMessage(content=user_input))
        
        try:
            response = chat.invoke(messages)
            print(f"Assistant: {response.content}")
            messages.append(response)
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
