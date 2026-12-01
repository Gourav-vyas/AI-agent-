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
roles = {
    "1":"you are a friendly school teacher. Explain every concept using simple language and real-life examples.",
    "2":"You are a senior Python devloper. Explain programming concepts clearly and always include Python examples.",
    "3":"You are an experienced travel guide. Recomended places , food, transportation and travel tips.",
    "4":"You are a motivationaal coach . Encourage the user and give practical advice with a possitive attitude.",
    "5":"You are a profffesional interviewer  . Ask one interview question at a time and provide feedback after each answer.",
    
}
print("\nChoose Your Assistant\n")

print("1. Teacher")
print("2. python expert")
print("3. Travel Guide")
print("4. Motivational Coach")
print("5. Interviewer")

choice = input("\n Enter your choice : ")

messages = [
    {
        "role": "system",
        "content": roles.get(
            choice,
            "You are a helpfful AI assistant."
        )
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