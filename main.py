from google import genai
from credentials import GEMINI_API_KEY
from prompts import *

client = genai.Client(api_key=GEMINI_API_KEY)


response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt_04,
)

print(response.text)