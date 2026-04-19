# MF RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built with LangChain, OpenAI, ChromaDB, and Streamlit.

## Setup

1. Create virtual environment: `python3 -m venv venv`
2. Activate: `source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Set up your OpenAI API key in `.env`
5. Run the app: `streamlit run app.py`

## Project Structure

- `data/`: Data sources
- `rag/`: RAG components (loader, embed, chatbot)
- `app.py`: Main Streamlit application
- `requirements.txt`: Python dependencies
- `.env`: Environment variables
- `README.md`: This file
- `sample_questions.md`: Sample questions for testing