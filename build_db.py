from rag.loader import load_urls
from rag.embed import create_vectorstore

print("Loading sources...")

data = load_urls("data/sources.csv")

print("Creating vector database...")

create_vectorstore(data)

print("Vector database created successfully!")