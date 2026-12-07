import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Harina AI", page_icon="💜")
st.markdown("""
<style>
.stApp {
    background-color: #FFFFFF;
}
h1, h2, h3, p {
    color: #2E1065 !important;
}
</style>
""", unsafe_allow_html=True)
st.title("💜 Harina AI")
st.caption("kak, tanya apa aja. Harina jawab.")

# API Key dari Secrets Streamlit
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
except:
    API_KEY = ""

if not API_KEY:
    st.warning("Kak, API Key belum dipasang! Pasang di Manage App -> Secrets -> GEMINI_API_KEY")
    st.stop()

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-3.5-flash-lite")

if "chat" not in st.session_state:
    st.session_state.chat = []

for m in st.session_state.chat:
    with st.chat_message(m["role"]):
        st.write(m["text"])

prompt = st.chat_input("kak, mau nanya apa?")

if prompt:
    st.session_state.chat.append({"role": "user", "text": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant", avatar="💜"):
        with st.spinner("Harina mikir dulu ya kak..."):
            try:
                resp = model.generate_content(f"""Kamu adalah Harina.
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
Kamu hanya asisten, bukan pasangan Harina. Pertanyaan user: {prompt}""")
                ans = resp.text
            except Exception as e:
                ans = f"Aduh Kak, error Kak: {e}"
            st.write(ans)
            st.session_state.chat.append({"role": "assistant", "text": ans})
