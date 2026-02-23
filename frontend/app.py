import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title("PDF RAG Assistant")

# --------- Upload Section ----------
st.subheader("Upload PDF")
uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])

if st.button("Upload PDF"):
    if uploaded_file is None:
        st.warning("Please choose a PDF first.")
    else:
        files = {
            "file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")
        }
        with st.spinner("Uploading..."):
            res = requests.post(f"{API_URL}/upload_pdf", files=files)

        if res.status_code == 200:
            data = res.json()
            if "error" in data:
                st.error(data["error"])
            else:
                st.success(data.get("message", "Uploaded"))
        else:
            st.error(res.text)

st.divider()

# --------- Ask Section ----------
st.subheader("Ask a Question")
query = st.text_input("Ask your question")

if st.button("Ask"):
    if not query.strip():
        st.warning("Type a question first.")
    else:
        with st.spinner("Thinking..."):
            res = requests.post(f"{API_URL}/ask", json={"query": query})

        if res.status_code == 200:
            data = res.json()
            if "error" in data:
                st.error(data["error"])
            else:
                st.write("### Answer")
                st.write(data["answer"])
        else:
            st.error(res.text)