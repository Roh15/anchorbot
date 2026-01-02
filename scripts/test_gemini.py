from dotenv import load_dotenv
load_dotenv()

from ai.gemini import get_gemini_client, MODEL_NAME

client = get_gemini_client()

response = client.models.generate_content(
    model=MODEL_NAME,
    contents="Explain how AI works in a few words"
)

print(response.text)
