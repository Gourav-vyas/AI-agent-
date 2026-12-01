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
# send a request to ai 
response= client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {
            "role" : "user",
            "content" : "What is astrology?"
            }
    ]
)
print(response.choices[0].message.content)