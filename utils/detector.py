import re

def detect_sensitive_data(text):
    findings = {
        "Emails": list(set(re.findall(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', text))),
        "Phone Numbers": list(set(re.findall(r'\b\d{10}\b|\b\+91[-.\s]?\d{10}\b', text))),
        "PAN Numbers": list(set(re.findall(r'\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b', text))),
        "Aadhaar Numbers": list(set(re.findall(r'\b\d{4}[\s\-]?\d{4}[\s\-]?\d{4}\b', text))),
        "Credit Cards": list(set(re.findall(r'\b(?:\d[ -]*?){13,16}\b', text)))
    }
    
    # Empty lists ko remove karna
    findings = {k: v for k, v in findings.items() if v}
    return findings