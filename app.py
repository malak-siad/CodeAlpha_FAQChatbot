"""
app.py
------
User interface for the FAQ chatbot, built with Streamlit.
Run with: streamlit run app.py
"""

import streamlit as st
from chatbot_logic import FAQChatbot

# -----------------------------------------------------------------
# Page configuration
# -----------------------------------------------------------------
st.set_page_config(page_title="AI FAQ Assistant", page_icon="🧠", layout="centered")

# -----------------------------------------------------------------
# Custom styling: gradient background, glass-effect card, modern type
# -----------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Full-page gradient background */
    .stApp {
        background: linear-gradient(135deg, #1e1b4b 0%, #312e81 45%, #1e3a8a 100%);
        background-attachment: fixed;
    }

    /* Hide default Streamlit chrome for a cleaner look */
    #MainMenu, footer, header { visibility: hidden; }

    /* Header block */
    .app-header {
        text-align: center;
        padding: 1.75rem 1rem 1.25rem 1rem;
    }
    .app-header h1 {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 2.1rem;
        color: #f8fafc;
        letter-spacing: -0.02em;
        margin-bottom: 0.35rem;
    }
    .app-header p {
        font-family: 'Inter', sans-serif;
        color: #a5b4fc;
        font-size: 0.95rem;
        margin: 0;
    }
    .accent-badge {
        display: inline-block;
        background: rgba(34, 211, 238, 0.15);
        border: 1px solid rgba(34, 211, 238, 0.4);
        color: #22d3ee;
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        padding: 4px 12px;
        border-radius: 999px;
        margin-bottom: 0.85rem;
    }

    /* Glass container for the conversation */
    .chat-container {
        background: rgba(255, 255, 255, 0.06);
        backdrop-filter: blur(14px);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 18px;
        padding: 1.25rem;
        margin-bottom: 1rem;
        min-height: 120px;
    }

    .chat-bubble-user {
        background: linear-gradient(135deg, #22d3ee, #6366f1);
        color: #0f172a;
        font-weight: 500;
        padding: 10px 16px;
        border-radius: 16px 16px 4px 16px;
        margin: 8px 0;
        max-width: 85%;
        margin-left: auto;
        box-shadow: 0 4px 14px rgba(34, 211, 238, 0.25);
    }
    .chat-bubble-bot {
        background: rgba(255, 255, 255, 0.95);
        color: #1e293b;
        padding: 10px 16px;
        border-radius: 16px 16px 16px 4px;
        margin: 8px 0;
        max-width: 85%;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.15);
    }

    /* Input field styling */
    .stTextInput input {
        background: rgba(255, 255, 255, 0.95) !important;
        border-radius: 12px !important;
        border: none !important;
        padding: 0.65rem 0.9rem !important;
        font-family: 'Inter', sans-serif !important;
        color: #0f172a !important;
        caret-color: #0f172a !important;
    }
    .stTextInput input::placeholder {
        color: #64748b !important;
        opacity: 1 !important;
    }
    /* Remove the empty space Streamlit reserves for the hidden label */
    .stTextInput label {
        display: none !important;
    }
    div[data-testid="stTextInput"] {
        margin-bottom: 0 !important;
    }
    div[data-testid="stForm"] {
        border: none !important;
        padding: 0 !important;
    }

    /* Submit button styling */
    .stButton button, .stFormSubmitButton button {
        background: linear-gradient(135deg, #22d3ee, #6366f1) !important;
        color: #0f172a !important;
        font-weight: 600 !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.55rem 1.4rem !important;
        transition: transform 0.15s ease;
    }
    .stButton button:hover, .stFormSubmitButton button:hover {
        transform: translateY(-1px);
    }

    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e1b4b, #0f172a);
    }
    section[data-testid="stSidebar"] * {
        color: #e2e8f0 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="app-header">
        <h1>🧠 AI FAQ Assistant</h1>
        <p>Ask me anything about Artificial Intelligence concepts</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------
# Load the chatbot once (cached across reruns)
# -----------------------------------------------------------------
@st.cache_resource
def load_chatbot():
    return FAQChatbot("faq_data.csv", similarity_threshold=0.25)


chatbot = load_chatbot()

# -----------------------------------------------------------------
# Conversation history (stored in Streamlit session state)
# -----------------------------------------------------------------
if "history" not in st.session_state:
    st.session_state.history = []

if st.session_state.history:
    st.markdown('<div class="chat-container">', unsafe_allow_html=True)
    for role, message in st.session_state.history:
        if role == "user":
            st.markdown(f"<div class='chat-bubble-user'>{message}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='chat-bubble-bot'>{message}</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------------------------------------------
# User input area
# -----------------------------------------------------------------
with st.form(key="chat_form", clear_on_submit=True):
    col1, col2 = st.columns([5, 1])
    with col1:
        user_input = st.text_input(
            "Your question",
            placeholder="e.g. What is deep learning?",
            label_visibility="collapsed",
        )
    with col2:
        submitted = st.form_submit_button("Send")

if submitted and user_input.strip():
    answer, score, matched_question = chatbot.get_response(user_input)

    st.session_state.history.append(("user", user_input))
    st.session_state.history.append(("bot", answer))

    st.rerun()

# -----------------------------------------------------------------
# Sidebar: about section
# -----------------------------------------------------------------
with st.sidebar:
    st.markdown("### About")
    st.write(
        "This assistant answers frequently asked questions about "
        "Artificial Intelligence by matching your question to the most "
        "relevant entry in a knowledge base, using **TF-IDF** and "
        "**cosine similarity**."
    )
    st.divider()
    st.markdown("### How it works")
    st.write("1. Your question is cleaned and normalized")
    st.write("2. It's converted into a numerical vector")
    st.write("3. The closest matching question is found")
    st.write("4. The corresponding answer is returned")
    st.divider()

    if st.button("Clear conversation"):
        st.session_state.history = []
        st.rerun()
