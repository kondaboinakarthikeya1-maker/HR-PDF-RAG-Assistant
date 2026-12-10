from google import genai

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="Hello! Tell me one interesting fact about AI."
)

print(response.text)