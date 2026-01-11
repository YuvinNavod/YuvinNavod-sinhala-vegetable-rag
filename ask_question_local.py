import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Load FAISS index
index = faiss.read_index("veg_book.index")

# Load chunks
with open("veg_chunks.txt", "r", encoding="utf-8") as f:
    chunks = f.readlines()

# Load embedding model
model = SentenceTransformer("intfloat/multilingual-e5-base")

while True:
    question = input("\n❓ ප්‍රශ්නය ඇතුළත් කරන්න (exit to quit): ")
    if question.lower() == "exit":
        break

    q_embedding = model.encode([question])
    D, I = index.search(np.array(q_embedding), k=3)

    print("\n📘 පොතෙන් සම්බන්ධ කොටස්:\n")
    for idx in I[0]:
        print("-", chunks[idx])
