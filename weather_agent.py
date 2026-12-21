from groq import Groq
from dotenv import load_dotenv
import os
import requests
import json
load_dotenv()

client = Groq(
    api_key = os.getenv("api_key")
)
messages = [
    {
        "role": "system",
        "content": "You are a friendly assistant. Answer in no more than 10 words. Remember conversation history. If there is no data for any certain location you can skip the location and move ahead for rest of location and you can solve query like this,"
    }
]
tool = [
    {
        "type": "function",
        "function":{
            "name": "get_weather",
            "description": "return weather details",
            "parameters": {
                "type": "object",
                "properties": {
                    "city":{
                        "type": "string",
                        "description": "weather data"
                    }
                },
                "required": ["city"]
            }
        }
    }
]
def get_weather(city:str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    response = requests.get(url, timeout= 10)
    if response.status_code == 200:
        return f"Weather in {city}: {response.text}"
    
    return "something went wrong"
def main():
    while True:
        question = input("Query: ")
        if question.lower().strip() == "exit":
            break
        messages.append({
            "role": "user",
            "content": question
        })
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            tools= tool,
            tool_choice="auto"
        )
        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))
        if message.tool_calls:
            for tool_call in message.tool_calls:
                function_name = tool_call.function.name
                arguments = json.loads(tool_call.function.arguments)
                if function_name =="get_weather":
                    result = get_weather(**arguments)
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": result
                    })
                    response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=messages,
                tools=tool,
                tool_choice="auto"
            )
                    message = response.choices[0].message
                    messages.append(message.model_dump(exclude_none = True))
        print(f"AI: {message.content}")
main()
