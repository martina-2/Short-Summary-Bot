import streamlit as st
import requests

st.set_page_config(page_title="AI Summarizer Bot", page_icon="🤖", layout="centered")

st.title("🤖 Your AI Summarizer")
st.write("Summarize long texts or PDF files instantly using Llama 3!")

tab1, tab2 = st.tabs(["📝 Text Summary", "📄 PDF Summary"])

with tab1:
    user_text = st.text_area("Paste your text here:", placeholder="Write or paste something...", height=200)
    if st.button("Summarize Text ✨"):
        if user_text.strip():
            with st.spinner("Summarizing text..."):
                try:
                    response = requests.post("http://127.0.0.1:8000/summarize", json={"text": user_text})
                    if response.status_code == 200:
                        data = response.json()
                        st.success("Done!")
                        st.info(f"Text length: {data.get('text_length', 0)} characters | Chunks: {data.get('chunks', 0)}")
                        st.subheader("Text Summary:")
                        st.write(data["summary"])
                    else:
                        st.error(f"Error from API server: {response.status_code}")
                except Exception as e:
                    st.error(f"Connection error: {e}")
        else:
            st.warning("Please paste some text first.")

with tab2:
    uploaded_file = st.file_uploader("Upload your PDF (Text or Scanned Images)", type="pdf")
    if uploaded_file and st.button("Summarize PDF ✨"):
        with st.spinner("Processing PDF... ⏳"):
            try:
                files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
                response = requests.post("http://127.0.0.1:8000/summarize-pdf", files=files)
                if response.status_code == 200:
                    data = response.json()
                    st.success("Done!")
                    st.info(f"Extracted text length: {data.get('text_length', 0)} characters | Chunks: {data.get('chunks', 0)}")
                    st.subheader("PDF Summary:")
                    st.write(data["summary"])
                else:
                    st.error(f"Server Error {response.status_code}. Make sure FastAPI is running.")
            except Exception as e:
                st.error(f"Connection failed: {e}")