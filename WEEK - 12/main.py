import os
import re
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Step 1: Document Loading
def load_document(file_path):
    if file_path.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

    elif file_path.endswith(".pdf"):
        reader = PdfReader(file_path)
        text = "\n".join(page.extract_text() or "" for page in reader.pages)

    else:
        raise ValueError("Unsupported file format")

    return text


# Step 2: Document Cleaning
def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\w\s.,!?()-]', '', text)
    return text.strip()


# Step 3: Metadata Extraction
def extract_metadata(file_path, text):
    return {
        "filename": os.path.basename(file_path),
        "file_type": os.path.splitext(file_path)[1],
        "character_count": len(text)
    }


# Step 4: Text Chunking with Overlap
def chunk_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=150,
        chunk_overlap=30,
        separators=["\n\n", "\n", " ", ""]
    )

    return splitter.split_text(text)


# Main Program
if __name__ == "__main__":

    file_path = "documents/sample.txt"

    print("\n===== DOCUMENT PROCESSING =====")

    # Loading
    raw_text = load_document(file_path)
    print("\n1. DOCUMENT LOADED SUCCESSFULLY")

    # Cleaning
    cleaned_text = clean_text(raw_text)
    print("\n2. CLEANED TEXT:")
    print(cleaned_text)

    # Metadata
    metadata = extract_metadata(file_path, cleaned_text)
    print("\n3. DOCUMENT METADATA:")
    for key, value in metadata.items():
        print(f"{key}: {value}")

    # Chunking
    chunks = chunk_text(cleaned_text)
    print("\n4. TEXT CHUNKS:")

    for i, chunk in enumerate(chunks):
        print(f"\nChunk {i+1}:")
        print(chunk)

    print("\n===== PROCESS COMPLETED SUCCESSFULLY =====")