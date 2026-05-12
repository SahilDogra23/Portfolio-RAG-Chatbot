import streamlit as st
from langchain_groq import ChatGroq
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()
# Handle Streamlit Cloud secrets
if hasattr(st, 'secrets') and 'GROQ_API_KEY' in st.secrets:
    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]

st.set_page_config(page_title="Chat with Sahil's Portfolio", page_icon="🤖", layout="centered")
st.title("🤖 Chat with Sahil's Portfolio")
st.markdown("Ask me anything about Sahil's skills, projects and experience!")
st.divider()

@st.cache_resource
def load_vectorstore():
    with open("data/portfolio.txt", "r", encoding="utf-8") as f:
        text = f.read()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.create_documents([text])

    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vectorstore = FAISS.from_documents(chunks, embeddings)
    return vectorstore

def get_response(question, vectorstore, chat_history):
    # Get relevant chunks
    docs = vectorstore.similarity_search(question, k=3)
    context = "\n".join([doc.page_content for doc in docs])

    # Create LLM
    llm = ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"),
        model_name="llama-3.3-70b-versatile",
        temperature=0.5
    )

    # Create prompt
    prompt = ChatPromptTemplate.from_template("""
You are a helpful assistant representing Sahil Dogra's portfolio.
Answer questions about Sahil based on the context below.
Be professional, friendly and concise.

Context from portfolio:
{context}

Chat history:
{chat_history}

Question: {question}

Answer:""")

    chain = prompt | llm | StrOutputParser()

    response = chain.invoke({
        "context": context,
        "chat_history": chat_history,
        "question": question
    })
    return response

# Load vectorstore
with st.spinner("Loading portfolio knowledge base..."):
    vectorstore = load_vectorstore()

st.success("Ready! Ask me anything about Sahil! 🚀")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask about Sahil's skills, projects, experience..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            chat_history = "\n".join([
                f"{m['role']}: {m['content']}"
                for m in st.session_state.messages[:-1]
            ])
            answer = get_response(prompt, vectorstore, chat_history)
            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})