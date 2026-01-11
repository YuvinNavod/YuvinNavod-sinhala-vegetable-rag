from pypdf import PdfReader

# PDF file path
pdf_path = "book/Elawalu-Wagawa.pdf"

reader = PdfReader(pdf_path)
full_text = ""

for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text()
    if text:
        full_text += f"\n\n--- Page {page_number} ---\n"
        full_text += text

# Save extracted text to a file
with open("sinhala_veg_book.txt", "w", encoding="utf-8") as f:
    f.write(full_text)

print("✅ Sinhala text extracted successfully!")
