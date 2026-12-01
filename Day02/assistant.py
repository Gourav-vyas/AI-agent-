# from openai import OpenAI 
# from dotenv import load_dotenv
# import os
# #load config from the .env file 
# load_dotenv()

# # create client cummunicate to ollama 

# client= OpenAI(
#     base_url=os.getenv("BASE_URL"),
#     api_key=os.getenv("API_KEY")
# )
# print("=" * 40)
# print("      My AI Assistant")
# print("=" * 40)
# messages = []
# while True:
#     user_input = input("\nYou : ")
    
#     messages.append(
#         {
#             "role": "user",
#             "content": user_input
#         }
#     )
#     if user_input.lower() == "quit":
#             print("\nAI : Goodbye! Havee a great day.")
#             break
#     response= client.chat.completions.create(
#                 model=os.getenv("MODEL"),
#                  messages=messages ) 
#     ai_reply = response.choices[0].message.content
#     print("\nAI :", ai_reply)
    
#     messages.append(
#         {
#         "role": "assistant",
#         "content": ai_reply
#         }
#     )

from openai import OpenAI
from dotenv import load_dotenv
import os

# Load configuration from .env file
load_dotenv()

# Create client to communicate with Ollama
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("=" * 40)
print("       My AI Assistant")
print("=" * 40)

messages = []

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "quit":
        print("\nAI: Goodbye! Have a great day.")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages
        )

        ai_reply = response.choices[0].message.content

        print("\nAI:", ai_reply)

        messages.append({
            "role": "assistant",
            "content": ai_reply
        })

    except Exception as e:
        print("\nError:", e)
