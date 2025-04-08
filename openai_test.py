import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("API_KEY"))

response = client.chat.completions.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "remove all the stuff that is not an actual fictional Marvel character"}
    ]
)

print(response.choices[0].message.content)


# Exclude every character that has no unique character. For example X-ray. Return back a clean list.
# Only add the most polpular ones
