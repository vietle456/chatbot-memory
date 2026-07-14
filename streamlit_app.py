import streamlit as st
from chatbot import chat, mem

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered",
)

# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    /* Global font */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Header styling */
    .header {
        text-align: center;
        padding: 1.5rem 0 0.5rem;
    }
    .header h1 {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #6366f1, #8b5cf6, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.25rem;
    }
    .header p {
        color: #94a3b8;
        font-size: 0.95rem;
        margin: 0;
    }

    /* Divider */
    .divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, #334155, transparent);
        margin: 1rem 0 0.5rem;
    }

    /* Chat message avatars */
    .stChatMessage [data-testid="chatAvatarIcon-assistant"] {
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
    }

    /* Input area */
    .stChatInput > div {
        border-radius: 12px !important;
    }

    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f172a, #1e293b);
    }
    section[data-testid="stSidebar"] .stMarkdown p {
        color: #cbd5e1;
    }

    /* Status badge */
    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: rgba(34, 197, 94, 0.1);
        border: 1px solid rgba(34, 197, 94, 0.3);
        border-radius: 20px;
        padding: 4px 12px;
        font-size: 0.8rem;
        color: #22c55e;
        margin-top: 0.5rem;
    }
    .status-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #22c55e;
        animation: pulse 2s infinite;
    }
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.4; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Settings")

    system_prompt = st.text_area(
        "System Prompt",
        value="You are a helpful assistant.",
        height=100,
        help="Set the AI's personality and behavior.",
    )

    st.markdown("---")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        # Reset the backend memory with the current system prompt
        mem.conversation = [{"role": "system", "content": system_prompt}]
        st.rerun()

    st.markdown("---")
    st.markdown(
        """
        <div style="color: #64748b; font-size: 0.8rem;">
            <b>Model:</b> GPT-OSS-120B<br>
            <b>Provider:</b> HuggingFace Router
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── Header ───────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="header">
        <h1>🤖 AI Chatbot</h1>
        <p>Powered by GPT-OSS-120B via HuggingFace</p>
        <div class="status-badge">
            <div class="status-dot"></div>
            Online
        </div>
    </div>
    <div class="divider"></div>
    """,
    unsafe_allow_html=True,
)

# ── Session state init ───────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sync system prompt with backend memory if it changed
if mem.conversation and mem.conversation[0]["role"] == "system":
    mem.conversation[0]["content"] = system_prompt
else:
    mem.conversation.insert(0, {"role": "system", "content": system_prompt})

# ── Render chat history ──────────────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="🤖" if msg["role"] == "assistant" else "👤"):
        st.markdown(msg["content"])

# ── Chat input ───────────────────────────────────────────────────────────────
if prompt := st.chat_input("Type your message..."):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    # Get and display assistant response
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Thinking..."):
            response = chat(prompt)
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
