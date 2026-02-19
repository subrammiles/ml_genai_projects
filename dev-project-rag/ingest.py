import os
import shutil
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings

DATA_PATH = "./data"
PERSIST_DIR = "./chroma_db"

def load_documents():
    documents = []
    count = 0

    for root, _, files in os.walk(DATA_PATH):
        for file in files:
            if file.endswith((".java", ".yaml", ".yml")):
                file_path = os.path.join(root, file)
                print(f"Loading: {file_path}")
                loader = TextLoader(file_path, encoding="utf-8")
                documents.extend(loader.load())
                count += 1

    print(f"Total files loaded: {count}")
    return documents


def main():

    # Clear previous DB (avoid duplicates)
    if os.path.exists(PERSIST_DIR):
        shutil.rmtree(PERSIST_DIR)

    print("🔹 Loading documents...")
    docs = load_documents()

    print("🔹 Splitting documents...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )

    splits = text_splitter.split_documents(docs)
    print(f"Total chunks created: {len(splits)}")

    print("🔹 Creating embeddings...")
    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    print("🔹 Creating vector DB...")
    vectordb = Chroma.from_documents(
        documents=splits,
        embedding=embeddings,
        persist_directory=PERSIST_DIR
    )

    print("✅ Indexing completed!")
