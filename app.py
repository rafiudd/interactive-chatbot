from flask import Flask, render_template, request, jsonify
import random
import re

app = Flask(__name__)

# Simple rule-based chatbot logic
GREETINGS = ["halo", "hai", "hei", "hallo", "selamat pagi", "selamat siang", "selamat sore", "selamat malam"]
FAREWELLS = ["sampai jumpa", "dah", "dadah", "dahhh", "selamat tinggal"]

def normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9\s]", "", text.lower())

def get_bot_response(message: str) -> str:
    msg = normalize(message)

    # Greeting
    for g in GREETINGS:
        if g in msg:
            return random.choice(["Halo! Ada yang bisa aku bantu?", "Hai! Mau tanya tentang apa hari ini?"])

    # Farewell
    for f in FAREWELLS:
        if f in msg:
            return random.choice(["Sampai jumpa! Semoga harimu menyenangkan.", "Dadah! Kalau butuh, panggil aku lagi."])

    # Simple Q&A
    if "nama" in msg:
        return "Aku adalah Chatbot sederhana buatan Flask. Namaku ChatPy!"
    if "cara" in msg and ("pakai" in msg or "menggunakan" in msg or "install" in msg):
        return "Kamu bisa jalankan `python app.py`, lalu buka http://127.0.0.1:5000 di browser."
    if "siapa" in msg and "kamu" in msg:
        return "Aku chatbot sederhana. Aku bisa jawab pertanyaan dasar dan demo interaksi realtime."
    if "harga" in msg or "berapa" in msg:
        return "Maaf, aku belum punya data harga. Coba tanyakan sesuatu yang lain atau tambahkan data ke sistem."

    # Fallback & small talk
    small_talk = [
        "Wah menarik! Bisa jelaskan lebih detail?",
        "Oh begitu — aku masih belajar, bisa bantu cari info dasar.",
        "Menarik — mau aku simpan percakapan ini? (fitur belum diimplementasi)"
    ]

    return random.choice(small_talk)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/chat', methods=['POST'])
def chat_api():
    data = request.get_json() or {}
    message = data.get('message', '')
    if not message:
        return jsonify({'error': 'no message provided'}), 400

    response_text = get_bot_response(message)
    return jsonify({'reply': response_text})


if __name__ == '__main__':
    app.run(debug=True)