# 🛡️ Sensitive Data Detection & Compliance Assistant

## 📌 Project Overview
The **Sensitive Data Detection & Compliance Assistant** is an automated, lightweight, and highly secure application designed to identify Personally Identifiable Information (PII) within organizational documents. Developed for data privacy and security compliance, it provides a hybrid defense layer by scanning files for sensitive identifiers and leveraging Large Language Models to generate actionable risk assessments. 

---

## 🔗 Working Prototype Deployment Link
**Live Application:** [Insert Your Streamlit Link Here - e.g., https://your-app-name.streamlit.app/]

---

## 🏗️ Architecture Overview
The application follows a secure, modular, and decoupled architecture:
* **Frontend UI:** Built using **Streamlit** for a clean, interactive, and responsive user dashboard.
* **Document Processor:** Utilizes Python libraries (`PyPDF2`, `pandas`) to extract raw text from PDF, TXT, and CSV formats entirely in-memory without persistent storage.
* **Deterministic Detection Engine:** A regex-based extraction layer that scans for structured PII patterns (Emails, Phone Numbers, PAN Cards, Aadhaar Numbers, Credit Cards).
* **AI Analysis Engine:** Integrated with the **Google Gemini (1.5 Flash) API** to perform contextual analysis, classify risk levels, and power a localized chatbot for the document.
* **Security Layer:** Environment variables (`python-dotenv`) ensure API credentials are never hardcoded or exposed in the repository.

---

## 🧠 AI/ML Approach Used
This project utilizes a **Hybrid AI/ML Approach** to maximize both accuracy and context awareness:
1. **Rule-Based Deterministic Models (Regex):** Used as the first pass to guarantee 100% recall for highly structured, predictable data (like 12-digit Aadhaar numbers or 10-digit phone numbers). LLMs can sometimes hallucinate exact digits, making Regex the most reliable method for strict entity extraction.
2. **Generative AI (Semantic Analysis):** Integrated the **Gemini 1.5 Flash LLM** via the `google-genai` SDK. Instead of just spotting numbers, the LLM reads the surrounding context to understand *why* the data is there. It determines if the document is a high-risk data leak or a standard HR form, generating a categorized compliance report (Risk Level, Observations, Vulnerabilities, Remediation).

---

## 🚧 Challenges Faced
* **API Quotas & Rate Limiting:** Initially faced `429 Insufficient Quota` errors while integrating cloud LLMs. Overcame this by architecting the code to be model-agnostic, ultimately migrating to the Gemini API for better rate limits and configuring graceful error handling (fallback UI states) to prevent app crashes.
* **Environment Dependency Management:** Encountered `ModuleNotFoundError` during cloud deployment due to SDK version mismatches. Resolved by auditing and strictly defining dependencies in a clean `requirements.txt` file compatible with the Streamlit Cloud Linux environment.
* **Preventing Secret Leaks:** Ensuring that API keys were not pushed to public version control. Implemented strict `.gitignore` rules and utilized Streamlit's internal Secrets Manager for secure production deployment.

---

## 🚀 Future Improvements
* **Local LLM Integration:** Integrate local, privacy-first open-source models (like DeepSeek-R1 or Llama 3 via Ollama) to process highly sensitive documents entirely offline without sending data to external cloud APIs.
* **Optical Character Recognition (OCR):** Add support for image-based PDFs and scanned documents using tools like Tesseract or Google Cloud Vision.
* **Role-Based Access Control (RBAC):** Implement login systems so only authorized compliance officers can view the generated AI risk reports.

---
*Developed as part of the Proteccio AI Internship Program.*