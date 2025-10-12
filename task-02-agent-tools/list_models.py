# list_models.py
import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load your .env key
load_dotenv()
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))

# Print available models for your account
print("Available Gemini models for this API key:\n")
for model in genai.list_models():
    print(model.name)
