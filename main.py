import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

llm = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    generation_config=genai.GenerationConfig(
    temperature=0.7,
    top_p=0.95)
)

try:
    response = llm.generate_content(input("Digite sua pergunta: "))
    print(response.text)
except Exception as e:
    print(f"Erro ao consumir a api: {e}")