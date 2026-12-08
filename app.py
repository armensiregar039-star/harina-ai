import streamlit as st
import google.generativeai as genai
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-3.5-flash-lite")


st.set_page_config(page_title="Harina AI", page_icon="💜", layout="centered")

# --- CSS WA, KAK ---
st.markdown("""
<style>
header, footer, .stAppDeployButton {visibility: hidden !important; display: none !important;}
.stApp {background: #EFEAE2 !important;}
.wa-header {background: #075E54; color: white; padding: 12px 15px; border-radius: 0px 0px 10px 10px; display: flex; align-items: center; gap: 10px;}
.wa-header img {width: 42px; height: 42px; border-radius: 50%; background: white; object-fit: cover;}
.wa-header b {font-size: 17px;}
.wa-header span {font-size: 12px; color: #D9FDD3;}
.bubble-user {background: #D9FDD3; padding: 8px 12px; border-radius: 12px 12px 0px 12px; margin: 5px 0px 5px auto; max-width: 85%; width: fit-content; color: #111; font-size: 15px;}
.bubble-harina {background: white; padding: 8px 12px; border-radius: 12px 12px 12px 0px; margin: 5px auto 5px 0px; max-width: 85%; width: fit-content; color: #111; font-size: 15px; box-shadow: 0 1px 1px rgba(0,0,0,0.1);}
</style>
""", unsafe_allow_html=True)

# --- API KEY, KAK - SAMA KAYAK YANG LAMA, KAK ---
API_KEY = st.secrets["GEMINI_API_KEY"]

if not API_KEY:
    st.warning("Kak, API Key belum dipasang! Pasang di Manage App -> Secrets -> GEMINI_API_KEY")
    st.stop()

genai.configure(api_key=API_KEY)

# --- OTAKNYA HARINA DI SINI, KAK - PAKE SYSTEM_INSTRUCTION, KAK ---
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

model = genai.GenerativeModel("gemini-3.5-flash-lite", system_instruction=OTAK_HARINA)

# --- HEADER WA, KAK ---
st.markdown("""
<div class="wa-header">
    <img src="https://raw.githubusercontent.com/armensiregar039-star/harina-ai/main/harina.jpg">
    <div><b>💜 Harina AI</b><br><span>online • buatan Armen Siregar</span></div>
</div>
""", unsafe_allow_html=True)

if "chat" not in st.session_state:
    st.session_state.chat = [{"role": "assistant", "text": "Halo, Kak! 🩷 Aku Harina, Kak! Tanya apa aja, Kak!"}]

for m in st.session_state.chat:
    if m["role"] == "user":
        st.markdown(f'<div class="bubble-user">{m["text"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="bubble-harina">{m["text"]}</div>', unsafe_allow_html=True)

prompt = st.chat_input("Kak, mau nanya apa?")

if prompt:
    st.session_state.chat.append({"role": "user", "text": prompt})

    # TAMBAH INI, KAK! BIAR MUNCUL LANGSUNG, KAK!
    with st.chat_message("user"):
        st.markdown(prompt)

    # TAMBAH INI, KAK! BIAR DISURUH NUNGGU, KAK!
    with st.chat_message("assistant"):
        tempat_jawaban = st.empty()
        tempat_jawaban.markdown("Harina lagi ngetik... 💭 tunggu sebentar ya Kak...")

full_prompt = f"{OTAK_HARINA}\n\nChat: {st.session_state.chat}\n\nUser: {prompt}\nHarina:"

try:
    resp = model.generate_content(full_prompt)
    ans = resp.text
        except Exception as e:
            ans = f"Maaf Kak, Harina error: {e}"

        tempat_jawaban.markdown(ans)

    st.session_state.chat.append({"role": "assistant", "text": ans})
    # JANGAN PAKE st.rerun() LAGI, KAK! HAPUS!
