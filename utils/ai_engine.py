import os
import warnings
from dotenv import load_dotenv

# 🚨 Terminal ki red warning (FutureWarning) ko hide karne ke liye
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai

# .env file se key load karein
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini ko configure karein
genai.configure(api_key=GEMINI_API_KEY)

# Auto-detect working model
try:
    available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
    working_model = available_models[0].replace("models/", "") 
except Exception:
    working_model = "gemini-1.5-flash"

model = genai.GenerativeModel(working_model)

def generate_ai_summary(text):
    prompt = f"""
    You are a Data Security & Compliance Assistant. 
    Analyze the following document text and provide a structured report with:
    1. Risk Classification (Strictly output: Low Risk, Medium Risk, or High Risk)
    2. Compliance Observations
    3. Security Risks
    4. Suggested Remediation Steps
    
    Keep the output professional and concise.
    
    Document Text:
    {text[:12000]}
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"🚨 AI Error: {e}"

def answer_document_question(text, question):
    prompt = f"""
    You are a helpful AI assistant analyzing a document.
    Answer the user's question accurately based ONLY on the document text provided below. 
    If the answer is not in the text, simply say "I cannot find this information in the document."
    
    Document Text:
    {text[:12000]}
    
    Question: {question}
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"🚨 AI Error: {e}"