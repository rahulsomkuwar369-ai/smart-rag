import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

print("API Connected")

model = genai.GenerativeModel("gemini-2.0-flash")

print("Model Loaded")

response = model.generate_content("What is AI?")

print(response.text)