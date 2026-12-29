from config import llm

response = llm.invoke("Say hello and confirm that Gemini is working.")

print(response.content)