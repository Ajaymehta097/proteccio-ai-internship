import pandas as pd
import PyPDF2

def extract_text(uploaded_file, file_type):
    text = ""
    if file_type == "pdf":
        reader = PyPDF2.PdfReader(uploaded_file)
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
    elif file_type == "txt":
        text = uploaded_file.read().decode("utf-8")
    elif file_type == "csv":
        df = pd.read_csv(uploaded_file)
        text = df.to_string()
        
    return text