import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

reply = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "user", "content": "我是一个零基础转行的人，用三句话鼓励我一下"}

    ],
)

print(reply.choices[0].message.content)