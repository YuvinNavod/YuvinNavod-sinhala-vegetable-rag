# 🌱 Sinhala Vegetable Planting RAG System

A **Sinhala Retrieval-Augmented Generation (RAG) system** built using a Sinhala vegetable planting book.  
This project allows users to ask **questions in Sinhala** and get **accurate answers strictly based on the book content**.

---

## 🚀 Features

- 📘 Uses a Sinhala vegetable planting book as the knowledge base
- 🔤 Supports **Sinhala Unicode text**
- 🧠 Semantic search using **multilingual embeddings**
- 📦 FAISS vector database for fast retrieval
- ❓ Ask questions in Sinhala and get context-aware answers
- 🌱 Agriculture-focused (farmer-friendly)

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **Sentence Transformers** (`intfloat/multilingual-e5-base`)
- **FAISS**
- **LangChain text splitters**
- **OpenAI API (optional)**

---

## 📁 Project Structure

        sinhala_veg_rag/
        │── README.md
        │── sinhala_veg_book_unicode.txt
        │── chunks.txt
        │── veg_chunks.txt
        │── veg_book.index
        │── extract_text.py
        │── chunk_text.py
        │── embeddings_faiss.py
        │── ask_question.py
        │── ask_question_local.py



---

## ⚙️ Setup Instructions

### 1️⃣ Install dependencies
```bash
pip install sentence-transformers faiss-cpu numpy langchain langchain-community openai

2️⃣ Prepare Sinhala Unicode text

Convert legacy Sinhala (FM / DL-Manel) text to Unicode

Save as:

sinhala_veg_book_unicode.txt

3️⃣ Chunk the book text
python chunk_text.py


This creates:

chunks.txt

4️⃣ Create embeddings & FAISS index
python embeddings_faiss.py


This creates:

veg_book.index
veg_chunks.txt

5️⃣ Ask questions (Sinhala)
🔹 With OpenAI API
python ask_question.py

🔹 Without API (local search only)
python ask_question_local.py


Example questions:

බණ්ඩක්කා වගාවට සුදුසු පස කුමක්ද?
වම්බටු සඳහා ජලය කොපමණක් අවශ්‍යද?

⚠️ Important Notes

Answers are generated only from the book

If information is not in the book, the system will say so

Sinhala Unicode text quality is critical for accuracy

🎯 Use Cases

🌾 Farmer assistance systems

🎓 Final year / academic projects

🇱🇰 Sinhala knowledge-based chatbots

🧠 RAG learning & research

📌 Future Improvements

Streamlit web interface

Mobile-friendly UI

Vegetable-wise filtering

Seasonal recommendations

👤 Author

Yuvin Navod
Sri Lanka 🇱🇰
Sinhala AI / RAG Project