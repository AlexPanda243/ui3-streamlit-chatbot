import streamlit as st
from groq import Groq

st.set_page_config(page_title="Chatbot", page_icon="💬", layout="centered")

SPECIALIZACIJA = "Tehnična podpora za spletne aplikacije, Python in MySQL baze."
PRIMERI = [
    "Kako povežem Python z MySQL?",
    "Kaj je REST API?",
    "Kako odpravim napako 404 ali CORS?"
]

api_key = st.secrets.get("GROQ_API_KEY")
if not api_key:
    st.error("Manjka GROQ_API_KEY. Nastavi ga v Streamlit Secrets (ali lokalno v secrets.toml).")
    st.stop()

client = Groq(api_key=api_key)

SYSTEM = (
    "Odgovarjaj IZKLJUČNO v slovenščini.\n"
    f"Tvoje področje je: {SPECIALIZACIJA}\n"
    "Če vprašanje ni povezano s področjem, vljudno zavrni in predlagaj 2–3 primerna vprašanja."
)

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM}]

st.title("💬 Chatbot")
st.caption(f"Specializacija: {SPECIALIZACIJA}")

with st.expander("✅ Primeri vprašanj"):
    for p in PRIMERI:
        st.write(f"- {p}")

if st.button("🧹 Ponastavi pogovor"):
    st.session_state.clear()
    st.rerun()

for m in st.session_state.messages:
    if m["role"] == "system":
        continue
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

user_text = st.chat_input("Vpiši vprašanje ...")
if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text})
    with st.chat_message("user"):
        st.markdown(user_text)

    resp = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=st.session_state.messages,
        temperature=0.3
    )
    ai_text = resp.choices[0].message.content

    st.session_state.messages.append({"role": "assistant", "content": ai_text})
    with st.chat_message("assistant"):
        st.markdown(ai_text)
