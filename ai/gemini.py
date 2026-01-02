import os
from google import genai

MODEL_NAME = "gemini-2.5-flash"


class GeminiClient:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                raise RuntimeError("GEMINI_API_KEY is not set")
            cls._instance = genai.Client(api_key=api_key)
        return cls._instance


def get_gemini_client() -> genai.Client:
    return GeminiClient()