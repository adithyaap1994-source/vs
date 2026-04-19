from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings

def create_vectorstore(data):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    texts = []
    metadatas = []

    for item in data:

        chunks = splitter.split_text(item)

        for chunk in chunks:

            texts.append(chunk)
            metadatas.append({"source": item["url"]})

    embeddings = OpenAIEmbeddings()

    vectordb = Chroma.from_texts(
        texts,
        embeddings,
        metadatas=metadatas,
        persist_directory="db"
    )

    vectordb.persist()