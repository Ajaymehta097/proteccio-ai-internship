import streamlit as st
from utils.extractor import extract_text
from utils.detector import detect_sensitive_data
from utils.ai_engine import generate_ai_summary, answer_document_question

# Page Configuration
st.set_page_config(page_title="Compliance AI", page_icon="🛡️", layout="wide")

# Custom CSS for UI Colors
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #007BFF; color: white; }
    .css-1r6slp0 { padding: 1rem; }
    </style>
    """, unsafe_allow_html=True)

# Sidebar: Instructions/Working
with st.sidebar:
    st.title("⚙️ Workflow")
    st.markdown("""
    1. **Upload**: Select your document (PDF/TXT/CSV).
    2. **Scan**: Regex automatically finds PII.
    3. **Analyze**: Click 'Generate AI Report' to assess risks.
    4. **Chat**: Ask follow-up questions to the AI.
    """)
    st.success("Status: System Ready")

st.title("🛡️ Sensitive Data Detection & Compliance Assistant")
st.markdown("---")

uploaded_file = st.file_uploader("📂 Upload Document", type=["pdf", "txt", "csv"])

if uploaded_file:
    file_ext = uploaded_file.name.split('.')[-1].lower()
    document_text = extract_text(uploaded_file, file_ext)
    
    # Split Layout
    # Split Layout with Scrollable Containers
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📄 File Preview")
        # Scrollable container with small font
        with st.container(height=300):
            st.markdown(f"<p style='font-size:12px;'>{document_text[:2000]}...</p>", unsafe_allow_html=True)
        
    with col2:
        st.subheader("🔍 PII Detection")
        # Scrollable container with small font
        with st.container(height=300):
            data = detect_sensitive_data(document_text)
            if data:
                for cat, items in data.items():
                    st.markdown(f"<p style='font-size:13px;'>🚩 <b>{cat}</b>: {len(items)} found</p>", unsafe_allow_html=True)
                    for item in items:
                        st.markdown(f"<p style='font-size:11px; background-color:white; color:black;'>{item}</p>", unsafe_allow_html=True)
            else:
                st.success("No sensitive data found!")

    st.markdown("---")
    
    # AI Analysis Section
    st.subheader("📊 AI Risk Assessment")
    if st.button("🚀 Generate AI Report"):
        with st.spinner("Analyzing..."):
            report = generate_ai_summary(document_text)
            st.markdown(report)
            
    st.subheader("💬 Ask AI")
    question = st.text_input("What would you like to know about this document?")
    if question:
        with st.spinner("Searching..."):
            ans = answer_document_question(document_text, question)
            st.success(ans)