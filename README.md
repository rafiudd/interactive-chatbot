# Membangun Website Interaktif Berbasis Python dengan Chatbot Sederhana

Repository ini berisi project lengkap (single-file layout) untuk membuat website interaktif sederhana menggunakan **Flask** (Python) dan sebuah **chatbot rule-based**.

---

## Penjelasan Singkat tentang AI, LLM, dan RAG

### Apa itu AI (Artificial Intelligence)?

AI atau **Kecerdasan Buatan** adalah cabang ilmu komputer yang berfokus pada membuat mesin bisa berpikir dan belajar seperti manusia. Contohnya adalah chatbot, rekomendasi film, dan sistem pengenalan wajah. AI belajar dari data dan bisa membuat keputusan berdasarkan pola yang ditemukan.

### Apa itu LLM (Large Language Model)?

LLM adalah jenis AI yang dirancang untuk memahami dan menghasilkan teks manusia dalam skala besar. Contohnya seperti **ChatGPT**. Model ini dilatih menggunakan miliaran kata dari internet untuk bisa:

* Menjawab pertanyaan
* Menulis teks alami
* Menerjemahkan bahasa
* Menjelaskan konsep dengan gaya manusia

Secara sederhana, **LLM adalah otak di balik chatbot modern** yang bisa memahami konteks dan berbicara seperti manusia.

### Apa itu RAG (Retrieval-Augmented Generation)?

RAG adalah teknik untuk membuat chatbot **lebih pintar dan lebih akurat**. Cara kerjanya menggabungkan dua hal:

1. **Retrieval (Pencarian):** Model mencari informasi relevan dari database, dokumen, atau internet.
2. **Generation (Generasi):** Model kemudian menggunakan informasi yang ditemukan itu untuk membuat jawaban yang lebih spesifik dan faktual.

Dengan kata lain, **RAG = ChatGPT + Database**. Ia tidak hanya mengandalkan ingatan model, tapi juga bisa menarik data eksternal saat menjawab.

### Konsep Dasar Hubungannya

* **AI** → bidang luas (termasuk computer vision, NLP, robotika, dll.)
* **LLM** → jenis AI yang fokus pada teks dan bahasa.
* **RAG** → pendekatan untuk meningkatkan LLM agar lebih akurat dengan data nyata.

---

## Struktur file (dalam satu folder proyek)

```
interactive-chatbot/
├─ app.py
├─ templates/
│  └─ index.html
├─ static/
│  └─ main.js
├─ requirements.txt
└─ README.md
```

## How to Run

```
1. Buat virtual environment (opsional): python -m venv venv
2. Aktifkan: (Windows) venv\Scripts\activate  (mac/linux) source venv/bin/activate
3. Install deps: pip install -r requirements.txt
4. Jalankan: python app.py
5. Buka: http://127.0.0.1:5000
```
