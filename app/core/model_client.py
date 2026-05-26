from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv
import os

load_dotenv()

model_client = OpenAIChatCompletionClient(
    model="llama-3.3-70b-versatile",

    api_key=os.getenv("GROQ_API_KEY"),

    base_url="https://api.groq.com/openai/v1",

    model_info={
        "vision": False,
        "function_calling": True,
        "json_output": True,
        "structured_output": True,
        "family": "llama",
    },
    temperature=0.4,
)