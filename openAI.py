# this is a paid module of open ai

from openai import OpenAI

client = OpenAI (api_key = "sk-proj-IqAYonnua3HxOFvpUFnVybwAXtnwO3XhdDsD")

completion = client.chat.completions.create(
    model = "gpt-3.5-turbo",
    messages = [
        {"role": "system","content": "You are a virtual assistant named JARVIS skilled in general tasks like Alexa and Google Cloud. Give short responses"},
        {"role" : "user", "content": "what is coding"}
    ]
)

print (completion.choice[0].message.content)