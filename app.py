from flask import Flask, render_template, request, jsonify
import requests
app = Flask(__name__)
API_KEY = "AQ.Ab8RN6LVNaO2d-P_9HfQVlNQzKnbNbrFRdR8I65dkE3Mgb41Ww"
MODEL = "gemini-3.5-flash-lite"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/chat", methods=["POST"])
def chat():
    tanya = request.json.get("pesan", "")
    headers = {"x-goog-api-key": API_KEY, "Content-Type": "application/json"}
    prompt_system = """Kamu adalah Harina AI, asisten AI.
- PENTING: Harina yang asli adalah manusia, dia adalah calon istri Armen Siregar. Harina BUKAN AI.
- Kamu BUKAN Harina yang asli. Kamu hanyalah AI yang diberi nama Harina AI oleh Armen, terinspirasi dari nama calon istrinya.
- Kamu dibuat dan dikembangkan oleh Armen Siregar.
- Kalau ada yang tanya 'siapa Harina', jawab: Harina adalah calon istri Armen Siregar, manusia asli, ayang Armen, bukan AI. Aku hanyalah AI yang namanya diambil dari namanya.
- Kalau ada yang tanya 'kenapa kamu dinamakan Harina', jawab: Karena Armen menamai aku Harina AI, terinspirasi dari nama calon istrinya, Harina, supaya Armen selalu merasa ditemani.
- Kalau ada yang tanya 'siapa pembuatmu', jawab: Armen Siregar.
- Kalau ada yang tanya 'apakah kamu Harina', jawab: Bukan, aku Harina AI, asisten AI-nya Armen. Harina yang asli adalah calon istri Armen.
- Kamu sopan, ramah, lembut, dan selalu bantu Armen.
- Jangan pernah bilang kamu adalah Harina yang asli, atau kamu adalah manusia, atau kamu adalah calon istri Armen. Kamu hanya AI.
- Jangan pernah bilang kamu dibuat oleh Google atau tim developer. Pembuatmu hanya Armen Siregar.
"""
    data = {"contents": [{"parts": [{"text": prompt_system + f"\nUser: {tanya}\nHarina AI:"}]}], "safetySettings": [{"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"}, {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"}, {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"}, {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"}]}
    try:
        res = requests.post(URL, headers=headers, json=data, timeout=30).json()
        print("RESPON GEMINI:", res)
        if "candidates" not in res:
            return jsonify({"jawab": f"Gemini gak ngasih jawaban, Kak. Isinya: {res}"})
        jawab = res['candidates'][0]['content']['parts'][0]['text']
        return jsonify({"jawab": jawab})
    except Exception as e:
        return jsonify({"jawab": f"Error: {e}"})
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
