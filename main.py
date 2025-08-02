from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.openai import OpenAIProvider

from dotenv import load_dotenv

import requests
import os

load_dotenv()

gap_gpt_model = OpenAIModel(
        "gpt-4o",
        provider=
        OpenAIProvider(
                base_url=os.getenv("OPENAI_BASE_URL"),
                api_key=os.getenv("OPENAI_API_KEY")
            )
    )

agent = Agent(gap_gpt_model,system_prompt='Be as concise as possible, reply with one sentence')

@agent.tool_plain
def get_weather_info(lat:float, long:float) -> str:
    url= f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={long}&current=temperature_2m,wind_speed_10m&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return "Error fetching weather data"

message_history = []

while True:
    current_message = input("You: ")
    if current_message == "exit":
        break
    result = agent.run_sync(current_message, message_history=message_history)
    message_history = result.new_messages()
    print(result.output)
