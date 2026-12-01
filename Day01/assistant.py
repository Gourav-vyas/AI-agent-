from openai import OpenAI 
from dotenv import load_dotenv
import os
#load config from the .env file 
load_dotenv()

# create client cummunicate to ollama 

client= OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)
print("=" * 40)
print("      My AI Assistant")
print("=" * 40)
while True:
    user_input = input("\nYou : ")
    
    
    
    if user_input.lower() == "quit":
        print("\nAI : Goodbye! Havee a great day.")
        break 

# send a request to ai 
    response= client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
            "role" : "user",
            "content" : user_input
            }
        ]
    )
    print("\nAI :", response.choices[0].message.content)