import os
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain_community.llms import Ollama

# Define paths
VECTOR_DB_PATH = "../vector_db"

def load_vector_store():
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    vector_store = FAISS.load_local(VECTOR_DB_PATH, embeddings, allow_dangerous_deserialization=True)
    return vector_store

def setup_qa_chain(vector_store):
    # This is a placeholder for a GPT-OSS compatible LLM.
    # You would replace OpenAI with your actual GPT-OSS model integration.
    # For example, if using a local model via an API, you might use langchain_community.llms.Ollama or similar.
        llm = Ollama(model="llama2") # Using Ollama as the GPT-OSS compatible LLM
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vector_store.as_retriever(),
        return_source_documents=True
    )
    return qa_chain

def main():
    print("Loading vector store...")
    vector_store = load_vector_store()
    print("Setting up QA chain...")
    qa_chain = setup_qa_chain(vector_store)

    query = "¿Qué artículos de la normativa exigen mantener determinados registros?"
    print(f"You: {query}")
    response = qa_chain({"query": query})
    print(f"Bot: {response['result']}")
    print("Source Documents:")
    for doc in response['source_documents']:
        print(f"- {doc.metadata.get('source', 'N/A')}: {doc.page_content[:200]}...")

if __name__ == "__main__":
    main()
