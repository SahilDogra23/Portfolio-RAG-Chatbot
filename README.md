# 🤖 Portfolio RAG Chatbot

An AI-powered chatbot that answers questions about my portfolio using **Retrieval Augmented Generation (RAG)**. Built with LangChain, Groq LLM, and FAISS vector database.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![LangChain](https://img.shields.io/badge/LangChain-RAG-green)
![Groq](https://img.shields.io/badge/Groq-LLM-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B)

## 🌐 Live Demo
👉 [Chat with my Portfolio](https://portfolio-rag-chatbot-46mgt92t4s4kcymkmdt2kw.streamlit.app/)

## 💡 What is RAG?

RAG = Retrieval Augmented Generation
```
User Question
↓
Search portfolio documents (FAISS)
↓
Find relevant chunks
↓
Send to LLM (Groq/Llama 3) with context
↓
Generate accurate answer
```
Instead of relying on the LLM's training data, RAG retrieves relevant information from YOUR documents and uses it to generate accurate answers!

## 🏗️ Architecture 

```
portfolio.txt
↓
Text Splitting (RecursiveCharacterTextSplitter)
↓
Embeddings (HuggingFace all-MiniLM-L6-v2)
↓
Vector Store (FAISS)
↓
User Question → Similarity Search → Relevant Chunks
↓
Groq LLM (Llama 3)
↓
Answer
```
## ⚙️ Tech Stack

| Component | Technology |
|-----------|-----------|
| LLM | Groq API (Llama 3.3 70B) |
| Framework | LangChain |
| Embeddings | HuggingFace (all-MiniLM-L6-v2) |
| Vector DB | FAISS |
| Frontend | Streamlit |
| Hosting | Streamlit Cloud |

## 🚀 Run Locally

### 1. Clone the repo
```bash
git clone https://github.com/SahilDogra23/Portfolio-RAG-Chatbot.git
cd Portfolio-RAG-Chatbot
pip install -r requirements.txt
```

### 2. Add your Groq API key
Create a `.env` file:
```GROQ_API_KEY=your_groq_api_key_here
```

### 3. Run the app
```bash
streamlit run app.py
```

## 💬 Sample Questions
- "What projects has Sahil built?"
- "What are Sahil's skills?"
- "Is Sahil experienced with Docker?"
- "Should we hire Sahil?"
- "What is Sahil's contact information?"

## 👤 Author
**Sahil Dogra**
[![GitHub](https://img.shields.io/badge/GitHub-SahilDogra23-black)](https://github.com/SahilDogra23)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-sahildogra23-blue)](https://www.linkedin.com/in/sahildogra23)