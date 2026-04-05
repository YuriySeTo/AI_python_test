# -*- coding: utf-8 -*-
from google import genai

API_KEY = "AIzaSyDcGquBT4wCRYqUuFpuWFfSHuLZJqukhaY"
client = genai.Client(api_key=API_KEY)

response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="Привет! Напиши 'Работает!'"
)

print(response.text)
