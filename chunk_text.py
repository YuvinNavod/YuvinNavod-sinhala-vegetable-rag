from langchain_text_splitters import RecursiveCharacterTextSplitter


# Read Unicode Sinhala text
with open("sinhala_veg_book_unicode.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Clean text (basic)
text = text.replace("\n\n", "\n").strip()

# Split into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=80
)

chunks = splitter.split_text(text)

print(f"✅ Total chunks created: {len(chunks)}")

# Save chunks for inspection
with open("chunks.txt", "w", encoding="utf-8") as f:
    for i, chunk in enumerate(chunks, 1):
        f.write(f"\n--- Chunk {i} ---\n")
        f.write(chunk)
