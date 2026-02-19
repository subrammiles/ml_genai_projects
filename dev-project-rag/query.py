from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

PERSIST_DIR = "./chroma_db"


def main():
    print("🔹 Loading vector database...")

    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    vectordb = Chroma(
        persist_directory=PERSIST_DIR,
        embedding_function=embeddings
    )

    retriever = vectordb.as_retriever(search_kwargs={"k": 4})

    llm = Ollama(
        model="llama3.1:8b",
        temperature=0
    )

    # Prompt template
    prompt = ChatPromptTemplate.from_template("""
You are an API assistant.

Use ONLY the provided context to answer the question.

Context:
{context}

Question:
{question}

Answer clearly and structure API details if present.
""")

    # RAG pipeline (LCEL)
    rag_chain = (
        {
            "context": retriever,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    print("✅ RAG system ready!")

    while True:
        query = input("\nAsk about your API (type 'exit' to quit): ")

        if query.lower() == "exit":
            break

        response = rag_chain.invoke(query)
        print("\nAnswer:\n")
        print(response)


if __name__ == "__main__":
    main()
