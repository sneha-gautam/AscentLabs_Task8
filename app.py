import streamlit as st
from groq import Groq
from datetime import date
import time

st.set_page_config(
    page_title="AURA AI",
    page_icon="✦",
    layout="wide"
)

# Website design
st.markdown("""
<style>

.stApp {
    background: #101018;
    color: #ffffff;
}

[data-testid="stSidebar"] {
    background: #191925;
}

.stButton > button {
    background: #242437;
    color: #e9d5ff;
    border: 1px solid #51416b;
    border-radius: 12px;
    min-height: 48px;
    transition: all 0.2s;
}

.stButton > button:hover {
    background: #7c3aed;
    color: white;
    border-color: #a78bfa;
    transform: translateY(-2px);
}

[data-testid="stChatMessage"] {
    background: #1b1b29;
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 10px;
}

.aura-logo {
    text-align: center;
    font-size: 85px;
    color: #c084fc;
    text-shadow: 0 0 35px #9333ea;
    animation: glow 3s infinite alternate;
}

@keyframes glow {
    from {text-shadow: 0 0 15px #9333ea;}
    to {text-shadow: 0 0 50px #c084fc;}
}

.aura-title {
    text-align: center;
    font-size: 48px;
    font-weight: bold;
    color: #e9d5ff;
}

.aura-subtitle {
    text-align: center;
    color: #a1a1b5;
    margin-bottom: 35px;
}

</style>
""", unsafe_allow_html=True)


# Conversation memory
if "history" not in st.session_state:
    st.session_state.history = []


# Sidebar
with st.sidebar:

    st.title("✦ AURA")
    st.caption("Your Personal AI Companion")

    if st.button("＋ New Chat", use_container_width=True):
        st.session_state.history = []
        st.rerun()

    st.divider()

    api_key = st.text_input(
        "Groq API Key",
        type="password"
    ).strip()

    st.caption("Your key is not saved to a file.")

    st.divider()

    st.subheader("AI Settings")

    st.write("Model: GPT-OSS 120B")

    web_search = st.toggle("Web Search", value=False)
    code_execution = st.toggle("Code Execution", value=False)

    st.caption("Enable tools after checking your Groq plan.")

    st.divider()

    st.caption("AURA v1.0 · Built with Python")
    st.caption("Developed by Sneha Gautam")


# Welcome screen
suggestion = None

if not st.session_state.history:

    st.markdown("""
    <div class="aura-logo">✦</div>
    <div class="aura-title">Meet AURA.</div>
    <div class="aura-subtitle">
        Think. Explore. Create.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("💻 Help me code",
                     use_container_width=True):
            suggestion = "Suggest a fun Python project."

        if st.button("💡 Brainstorm ideas",
                     use_container_width=True):
            suggestion = "Give me creative project ideas."

    with col2:
        if st.button("📚 Learn something",
                     use_container_width=True):
            suggestion = "Teach me an interesting concept."

        if st.button("💬 Let's talk",
                     use_container_width=True):
            suggestion = "Hey AURA, let's talk!"


# Display previous conversations
for message in st.session_state.history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User input
msg = st.chat_input("Ask AURA anything...")

msg = msg or suggestion

if msg:

    if not api_key:
        st.warning("Enter your Groq API key in the sidebar.")

    else:

        with st.chat_message("user", avatar="👤"):
            st.markdown(msg)

        with st.chat_message("assistant"):

            try:
                client = Groq(api_key=api_key)

                tools = []

                if web_search:
                    tools.append({"type": "browser_search"})

                if code_execution:
                    tools.append({"type": "code_interpreter"})

                prompt = f"""
You are AURA, a friendly AI assistant developed
as a Python project by Sneha Gautam.

Today is {date.today().strftime('%A, %d %B %Y')}.

Give accurate and natural responses.
Remember previous messages.
Keep casual conversations short and friendly.

If the user speaks Hinglish, reply in Roman
Hinglish, not Devanagari Hindi.

Understand common typing mistakes.
Avoid repetitive greetings.
Be empathetic without unnecessary advice.

Use available tools for calculations and research.
If tools are unavailable, admit limitations.
Never invent facts or sources.
Never claim verification without using a tool.
"""

                start = time.perf_counter()

                options = {}

                if tools:
                    options["tools"] = tools
                    options["tool_choice"] = "auto"

                with st.spinner("AURA is thinking..."):

                    reply = client.chat.completions.create(
                        model="openai/gpt-oss-120b",
                        temperature=0.3,
                        reasoning_effort="medium",
                        messages=[
                            {"role": "system", "content": prompt}
                        ] + st.session_state.history + [
                            {"role": "user", "content": msg}
                        ],
                        **options
                    )

                response = reply.choices[0].message
                answer = response.content

                if answer:

                    st.markdown(answer)

                    st.session_state.history.extend([
                        {"role": "user", "content": msg},
                        {"role": "assistant", "content": answer}
                    ])

                    seconds = time.perf_counter() - start

                    if getattr(response, "executed_tools", None):
                        st.caption(f"⚡ Tool assisted · {seconds:.2f}s")
                    else:
                        st.caption(f"Response time · {seconds:.2f}s")

                else:
                    st.warning("No response. Try again.")

            except Exception:
                st.error("Unable to respond. Check your API key or usage limits.")