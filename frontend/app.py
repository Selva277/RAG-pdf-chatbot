import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="RAG PDF Chatbot",
    page_icon="📚",
    layout="wide"
)

st.title("📚 RAG PDF Chatbot")
st.write("Upload a PDF and ask questions based on its content.")

st.sidebar.header("Document Upload")

uploaded_file = st.sidebar.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

if st.sidebar.button("Process PDF"):

    if uploaded_file is None:
        st.sidebar.warning("Please select a PDF first.")

    else:
        with st.spinner("Processing your PDF..."):

            try:
                response = requests.post(
                    f"{API_URL}/documents/upload",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            "application/pdf"
                        )
                    },
                    timeout=300
                )

                if response.status_code == 200:
                    result = response.json()

                    st.session_state.document_ready = True
                    st.session_state.document_name = uploaded_file.name

                    st.sidebar.success("PDF processed successfully!")

                    st.sidebar.write(
                        f"Total chunks: {result['result']['total_chunks']}"
                    )

                else:
                    st.sidebar.error(response.text)

            except requests.RequestException as e:
                st.sidebar.error(f"Backend connection failed: {e}")
                
if "messages" not in st.session_state:
    st.session_state.messages = []

if "document_ready" not in st.session_state:
    st.session_state.document_ready = False

if "document_name" not in st.session_state:
    st.session_state.document_name = None
    
    
    
st.header("Chat with your PDF")

if st.session_state.document_ready:

    st.success(
        f"Active document: {st.session_state.document_name}"
    )

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message["role"] == "assistant":

                for source in message.get("sources", []):

                    with st.expander(
                        f"Source: {source['chunk_id']}"
                    ):
                        st.write(source["content"])

    # Accept user question
    question = st.chat_input("Ask something about your PDF...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Finding relevant information..."):

                try:
                    response = requests.post(
                        f"{API_URL}/chat",
                        json={"question": question},
                        timeout=180
                    )

                    response.raise_for_status()

                    result = response.json()

                    answer = result["answer"]
                    sources = result.get("sources", [])

                    st.markdown(answer)

                    for source in sources:

                        with st.expander(
                            f"Source: {source['chunk_id']}"
                        ):
                            st.write(source["content"])

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })

                except requests.RequestException as e:

                    st.error(f"Chat API error: {e}")

else:

    st.info("Upload and process a PDF to start chatting.")