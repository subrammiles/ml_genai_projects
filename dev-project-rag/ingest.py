import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings

DATA_PATH = "./data"
PERSIST_DIR = "./chroma_db"


def load_documents():
    documents = []

    for root, _, files in os.walk(DATA_PATH):
        for file in files:
            if file.endswith(".java") or file.endswith(".yaml") or file.endswith(".yml"):
                file_path = os.path.join(root, file)
                print(f"Loading: {file_path}")
                
                loader = TextLoader(file_path, encoding="utf-8")
                documents.extend(loader.load())

    return documents


def main():
    print("🔹 Loading documents...")
    docs = load_documents()

    print(f"🔹 Loaded {len(docs)} files")

    print("🔹 Splitting documents...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100,
        separators=["\n\n", "\n", " ", ""]
    )

    splits = text_splitter.split_documents(docs)
    print(f"🔹 Created {len(splits)} chunks")

    print("🔹 Creating embeddings using nomic-embed-text...")
    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    print("🔹 Creating Chroma vector database...")
    vectordb = Chroma.from_documents(
        documents=splits,
        embedding=embeddings,
        persist_directory=PERSIST_DIR
    )

    vectordb.persist()

    print("✅ Vector DB created successfully!")
    print(f"📁 Stored at: {PERSIST_DIR}")


if __name__ == "__main__":
    main()
