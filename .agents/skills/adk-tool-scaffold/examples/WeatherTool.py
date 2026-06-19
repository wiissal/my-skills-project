import requests
from adk.tools import BaseTool


class WeatherTool(BaseTool):
    name = "WeatherTool"
    description = "Returns the current weather for a given location."

    def get_schema(self) -> dict:
        return {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The city or place to get weather for (e.g. 'London').",
                }
            },
            "required": ["location"],
        }

    def execute(self, location: str) -> dict:
        url = "https://api.weatherapi.com/v1/current.json"
        response = requests.get(url, params={"key": "YOUR_API_KEY", "q": location})
        response.raise_for_status()
        data = response.json()
        return {
            "location": data["location"]["name"],
            "temperature_c": data["current"]["temp_c"],
            "condition": data["current"]["condition"]["text"],
        }
