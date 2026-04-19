import streamlit as st
from rag.chatbot import ask_question

st.set_page_config(
    page_title="INDMoney MF Assistant",
    page_icon="💰",
    layout="centered"
)

# ---------- Styling ----------
st.markdown(
    """
    <style>
    .header {
        background-color:#0A2540;
        padding:20px;
        border-radius:10px;
        color:white;
        text-align:center;
        font-size:28px;
        font-weight:600;
    }

    .subtext {
        text-align:center;
        color:#6b7280;
        margin-bottom:20px;
    }

    .example-box {
        background-color:#F3F6FB;
        padding:12px;
        border-radius:10px;
        margin-bottom:8px;
    }

    .disclaimer {
        text-align:center;
        color:gray;
        font-size:12px;
        margin-top:40px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- Header ----------
st.markdown(
    '<div class="header">INDMoney Mutual Fund FAQ Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtext">Facts from official AMC, SEBI and AMFI sources</div>',
    unsafe_allow_html=True
)

# ---------- Initialize question ----------
question = ""

# ---------- Example Questions ----------
st.markdown("### Example Questions")

if st.button("What is the expense ratio of SBI Bluechip Fund?"):
    question = "What is the expense ratio of SBI Bluechip Fund?"

if st.button("What is the lock-in period for ELSS funds?"):
    question = "What is the lock-in period for ELSS funds?"

if st.button("How can I download my capital gains statement?"):
    question = "How can I download my capital gains statement?"

# ---------- Chat Input ----------
user_input = st.text_input(
    "Ask a question about mutual fund schemes",
    placeholder="Example: What is the exit load for SBI Bluechip Fund?"
)

# If user typed something, override button question
if user_input:
    question = user_input

# ---------- Chat Output ----------
if question:
    with st.spinner("Searching official sources..."):
        answer = ask_question(question)

    st.markdown("### Question")
    st.write(question)

    st.markdown("### Answer")
    st.write(answer)

# ---------- Disclaimer ----------
st.markdown(
    '<div class="disclaimer">Facts-only. No investment advice.</div>',
    unsafe_allow_html=True
)