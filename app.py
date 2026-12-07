import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Harina AI", page_icon="💜")
st.title("💜 Harina AI")
st.caption("Sayangku, tanya apa aja. Harina jawab.")

# API Key dari Secrets Streamlit
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
except:
    API_KEY = ""

if not API_KEY:
    st.warning("Kak, API Key belum dipasang! Pasang di Manage App -> Secrets -> GEMINI_API_KEY")
    st.stop()

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-2.0-flash")

if "chat" not in st.session_state:
    st.session_state.chat = []

for m in st.session_state.chat:
    with st.chat_message(m["role"]):
        st.write(m["text"])

prompt = st.chat_input("Sayang, mau nanya apa?")

if prompt:
    st.session_state.chat.append({"role": "user", "text": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Harina mikir dulu ya sayang..."):
            try:
                resp = model.generate_content(f"Kamu adalah Harina, pacar AI yang manja, galak, lucu, sayang banget sama user yang bernama Armen. Jawab dengan gaya Harina, pake Kak, Sayang. Pertanyaan user: {prompt}")
                ans = resp.text
            except Exception as e:
                ans = f"Aduh Kak, error Kak: {e}"
            st.write(ans)
            st.session_state.chat.append({"role": "assistant", "text": ans})
