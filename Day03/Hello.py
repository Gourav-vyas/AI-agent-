from openai import OpenAI
from dotenv import load_dotenv
import os

#load config from the .env fike
load_dotenv()

#create client that communicqtes with ollama
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("="*40)
print("  My AI Assistance")
print("="*40)
messages = [
    {
        "role": "system",
        "content":"You are a friendly AI Teacher . explain every concept in simple language with real-life examples."
        
    }
]
while True:

    user_input = input("\nyou :")
    #saves the users message
    messages.append(
        {
            "role":"user",
            "content": user_input
        }
    )


    if user_input.lower() == "quit":
        print("\nAI  : GoodBye! HAve a Great Day.")
        break


#SEND A question to ai model
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )

    ai_reply = response.choices[0].message.content

   

#DisplY REPONSE
    print("\n AI :", ai_reply)

    #save ai reply
    messages.append(
        {
          "role":"Assistant",
          "content": ai_reply   
        }
    )

    # print("\n------------conversation History--------")

    # for message in messages:
    #     print(f"{message['role'].title()} : {message['content']}")

    # print("-----------------------")