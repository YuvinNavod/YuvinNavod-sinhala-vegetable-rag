import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# 1. Load chunks
chunks = []
with open("chunks.txt", "r", encoding="utf-8") as f:
    content = f.read().split("--- Chunk ")
    for block in content[1:]:
        text = block.split("---", 1)[-1].strip()
        if text:
            chunks.append(text)

print(f"📄 Loaded {len(chunks)} Sinhala chunks")

# 2. Load embedding model (Sinhala-friendly)
model = SentenceTransformer("intfloat/multilingual-e5-base")

# 3. Create embeddings
print("🧠 Creating embeddings...")
embeddings = model.encode(chunks, show_progress_bar=True)

# 4. Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

# 5. Save index and chunks
faiss.write_index(index, "veg_book.index")

with open("veg_chunks.txt", "w", encoding="utf-8") as f:
    for chunk in chunks:
        f.write(chunk.replace("\n", " ") + "\n")

print("✅ FAISS index created and saved successfully")
