import os

from openai import OpenAI

MODEL = "deepseek/deepseek-v4.1-flash-1214"
client: OpenAI = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])
