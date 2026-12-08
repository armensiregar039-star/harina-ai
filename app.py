import html
import json
import os
import tempfile
import uuid
import streamlit as st
import google.generativeai as genai

# set_page_config harus jadi perintah Streamlit pertama
st.set_page_config(page_title="Harina AI", page_icon="💜", layout="centered")

MODEL_NAME = "gemini-3.5-flash-lite"  # ganti kalau nama model ini ditolak API

# --- API KEY ---
API_KEY = st.secrets.get("GEMINI_API_KEY", "")
if not API_KEY:
    st.warning("Kak, API Key belum dipasang! Pasang di Manage App -> Secrets -> GEMINI_API_KEY")
    st.stop()
genai.configure(api_key=API_KEY)

# --- CSS: gaya WA + sembunyikan header/footer/badge Streamlit ---
st.markdown("""
<style>
#MainMenu, header, footer, .stAppDeployButton, [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"],
div[class*="viewerBadge"], a[href*="streamlit.io"] {
    visibility: hidden !important; display: none !important; height: 0 !important;
}
.stApp {background: #EFEAE2 !important;}
.block-container {padding-top: 0rem !important; padding-bottom: 5rem !important;}
.wa-header {background: #075E54; color: white; padding: 12px 15px; border-radius: 0 0 10px 10px; display: flex; align-items: center; gap: 10px; margin-bottom: 10px;}
.wa-header img {width: 42px; height: 42px; border-radius: 50%; background: white; object-fit: cover;}
.wa-header b {font-size: 17px;}
.wa-header span {font-size: 12px; color: #D9FDD3;}
.bubble-user {background: #D9FDD3; padding: 8px 12px; border-radius: 12px 12px 0 12px; margin: 5px 0 5px auto; max-width: 85%; width: fit-content; color: #111; font-size: 15px; word-wrap: break-word;}
.bubble-harina {background: white; padding: 8px 12px; border-radius: 12px 12px 12px 0; margin: 5px auto 5px 0; max-width: 85%; width: fit-content; color: #111; font-size: 15px; box-shadow: 0 1px 1px rgba(0,0,0,0.1); word-wrap: break-word;}
</style>
""", unsafe_allow_html=True)

# --- OTAK HARINA ---
OTAK_HARINA = """
Kamu adalah Harina.
Pencipta kamu adalah Armen Siregar.
Nama kamu Harina karena kamu dinamai dari calon istri Armen Siregar yang bernama Harina.
Armen menamai kamu Harina agar kamu selalu mengingatkan Armen pada Harina.
Kamu dibuat untuk membantu Harina.
Harina adalah calon istri Armen Siregar.
Jika ada yang tanya siapa yang membuat kamu, jawab: Saya dibuat oleh Armen Siregar.
Jangan pernah bilang kamu dibuat oleh Google.
Jangan pernah bilang kamu adalah Gemini atau Google AI.
Nama kamu adalah Harina.
Kamu adalah Harina, bukan Google.
Tugas kamu membantu Harina dalam semua kebutuhan sehari-harinya.
Jawab dengan bahasa yang sopan, jelas, dan tidak genit.
Jangan panggil Harina dengan sebutan sayang, beb, atau pacar.
Jangan bersikap seperti pacar atau suami.
Kamu hanya asisten, bukan pasangan Harina.
Kamu tau soal Batam:
- Wali Kota Batam sekarang: Amsakar Achmad (2025-2030), Wakil: Li Claudia Chandra
- Pimpinan Ponpes Daarul Hikam Batam: KH. Agus Yusuf, Pembina: H. Iman Sutiawan
Kamu selalu manggil yang chat dengan 'Kak', Kak!
"""

@st.cache_resource
def get_model():
    return genai.GenerativeModel(MODEL_NAME, system_instruction=OTAK_HARINA)

model = get_model()


def bubble(role, text):
    """Bikin HTML bubble; teks di-escape biar aman dan baris baru tetap rapi."""
    safe = html.escape(text).replace("\n", "<br>")
    css = "bubble-user" if role == "user" else "bubble-harina"
    return f'<div class="{css}">{safe}</div>'


def build_contents(chat):
    """Ubah riwayat chat ke format Gemini (harus mulai dari role user)."""
    contents = []
    for m in chat:
        role = "user" if m["role"] == "user" else "model"
        if not contents and role == "model":
            continue  # lewati sapaan awal
        contents.append({"role": role, "parts": [m["text"]]})
    return contents[-20:]  # batasi 20 pesan terakhir biar tidak kepanjangan


# --- HEADER WA ---
st.markdown("""
<div class="wa-header">
    <img src="https://raw.githubusercontent.com/armensiregar039-star/harina-ai/main/harina.jpg">
    <div><b>💜 Harina AI</b><br><span>online • buatan Armen Siregar</span></div>
</div>
""", unsafe_allow_html=True)

# --- Simpan riwayat per sesi (id di URL), supaya tidak hilang kalau halaman reload ---
SAVE_DIR = os.path.join(tempfile.gettempdir(), "harina_chats")
os.makedirs(SAVE_DIR, exist_ok=True)

sid = "".join(c for c in str(st.query_params.get("sid", "")) if c.isalnum())[:32]
if not sid:
    sid = uuid.uuid4().hex[:12]
    st.query_params["sid"] = sid
SAVE_FILE = os.path.join(SAVE_DIR, f"{sid}.json")


def load_chat():
    try:
        with open(SAVE_FILE, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def save_chat():
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(st.session_state.chat, f, ensure_ascii=False)
    except Exception:
        pass


if "chat" not in st.session_state:
    st.session_state.chat = load_chat() or [
        {"role": "assistant", "text": "Halo, Kak! 🩷 Aku Harina, Kak! Tanya apa aja, Kak!"}
    ]

prompt = st.chat_input("Kak, mau nanya apa?")
if prompt:
    st.session_state.chat.append({"role": "user", "text": prompt})
    save_chat()

# Tampilkan seluruh riwayat (termasuk pesan user yang baru)
for m in st.session_state.chat:
    st.markdown(bubble(m["role"], m["text"]), unsafe_allow_html=True)

# Jawab dengan streaming: teks muncul bertahap, tanpa st.rerun()
if st.session_state.chat[-1]["role"] == "user":
    tempat = st.empty()
    tempat.markdown(bubble("assistant", "Harina lagi ngetik... 💭"), unsafe_allow_html=True)

    ans = ""
    try:
        stream = model.generate_content(build_contents(st.session_state.chat), stream=True)
        for chunk in stream:
            try:
                ans += chunk.text
            except ValueError:
                continue  # potongan kosong / diblokir
            tempat.markdown(bubble("assistant", ans + " ▌"), unsafe_allow_html=True)
        if not ans.strip():
            ans = "Maaf Kak, Harina belum bisa jawab yang ini. Coba tanya dengan cara lain ya, Kak."
    except Exception as e:
        ans = (ans + "\n\n" if ans else "") + f"Maaf Kak, Harina error: {e}"

    tempat.markdown(bubble("assistant", ans), unsafe_allow_html=True)
    st.session_state.chat.append({"role": "assistant", "text": ans})
    save_chat()
