from pyexpat.errors import messages

from Model.JobModel import JdRequest, JdClaudeResponse
from dotenv import load_dotenv
from Prompts import GenerateJdPrompt


import os
import requests
import json

load_dotenv()

class GenerateJDService:
    def __init__(self, message: str):
        self.token = "Bearer " + os.getenv('OPENROUTE_AUTH')
        self.url = os.getenv("OPENROUTE_URL")
        self.message = message

    def execute(self) -> JdClaudeResponse | None:

        headers={
                "Authorization": self.token,
                "Content-Type": "application/json",
                "X-Title":"Microservice - RecruitmentAutomationPlatform",
        }
        payload ={
            "model": "anthropic/claude-sonnet-4",
            "max_tokens": 2000,

            "messages": [
                    {
                        "role": "system",
                        "content": "JD Generator"
                    },
                    {
                        "role": "user",
                        "content":str(self.message)

                    }
                ],
                "response_format": {"type": "json_object"},
                "temperature": 0.3
        }

        try:
            response = requests.post(self.url, headers=headers, json=payload)
            print(f"[DEBUG] Status: {response.status_code}")
            # print(f"[DEBUG] Body: {response.text}")

            response.raise_for_status()

            data = response.json()
            raw_content = data["choices"][0]["message"]["content"]
            # print(f"[DEBUG] Raw content: {raw_content!r}")

            return JdClaudeResponse(**json.loads(raw_content))
        except requests.exceptions.RequestException as e:
            print(f"[Generate JD Service] Request error: {e}")
            return None
        except (KeyError, json.JSONDecodeError) as e:
            print(f"[Generate JD Service] Parse error: {e}")
            return None
