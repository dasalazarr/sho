import os
import pandas as pd
from pypdf import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Define paths
DATA_DIR = "data"
PDF_FILES = [
    "001 LEY Nº 29783 SISTEMA DE GESTION DE SST (EDITADO - Set20).pdf",
    "Anexo 1 RM 050-2013 Formatos de Registros.pdf",
    "DS 005 - 2012 REGLAMENTO DE LEY 29783 (EDITADO).pdf",
]
EXCEL_FILE = "Registro de accidentes laborales EVP - Ago25 (SN).xlsx"
VECTOR_DB_PATH = "../vector_db"

def load_pdfs(pdf_files):
    text = ""
    for pdf_file in pdf_files:
        pdf_path = os.path.join(DATA_DIR, pdf_file)
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            text += page.extract_text()
    return text

def load_excel(excel_file):
    excel_path = os.path.join(DATA_DIR, excel_file)
    df = pd.read_excel(excel_path)
    # Convert DataFrame to a string representation for RAG, or process specific columns
    # For now, let's convert the entire DataFrame to a string.
    # In a real scenario, you might want to summarize or extract key insights.
    return df.to_string()

def process_documents(text_data):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
    )
    chunks = text_splitter.split_text(text_data)
    return chunks

def create_vector_store(chunks):
    # For GPT-OSS, you might need to configure OpenAIEmbeddings to point to your local model
    # or use a different embedding model compatible with GPT-OSS.
    # For simplicity, using a placeholder for OpenAIEmbeddings.
    # You'll need to set your OpenAI API key as an environment variable or pass it.
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2") # Using a GPT-OSS compatible embeddings model
    vector_store = FAISS.from_texts(chunks, embeddings)
    vector_store.save_local(VECTOR_DB_PATH)
    print(f"Vector store created and saved to {VECTOR_DB_PATH}")

def main():
    print("Loading PDF documents...")
    pdf_text = load_pdfs(PDF_FILES)
    print("Loading Excel data...")
    excel_data_str = load_excel(EXCEL_FILE)

    combined_text = pdf_text + "\n\n" + excel_data_str
    print("Processing documents into chunks...")
    chunks = process_documents(combined_text)
    print(f"Created {len(chunks)} chunks.")

    print("Creating vector store...")
    create_vector_store(chunks)
    print("RAG build process completed.")

if __name__ == "__main__":
    main()
