"""
VisionVoice AI - A Multi-Modal AI Assistant
============================================
An intelligent assistant that can chat, understand voice,
speak back, and generate images - all in one interface.

Built with Streamlit + OpenAI (GPT-4o, Whisper, TTS, GPT Image)
Author: Azam Hussain
"""

import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import base64
from io import BytesIO

# ------------------------------------------------------------------
# 1. SETUP: Load API key and initialize the OpenAI client
# ------------------------------------------------------------------
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    try:
        api_key = st.secrets["OPENAI_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    st.error("⚠️ OpenAI API key not found. Please add it to your .env file or Streamlit secrets.")
    st.stop()

client = OpenAI(api_key=api_key)

# ------------------------------------------------------------------
# 2. PAGE CONFIGURATION
# ------------------------------------------------------------------
st.set_page_config(
    page_title="VisionVoice AI",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ------------------------------------------------------------------
# 3. CUSTOM STYLING (warm sunset graphite theme)
#    Base: warm charcoal  |  Accent: amber -> rose -> violet
# ------------------------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap');

    /* Warm graphite background (NOT navy) */
    .stApp {
        background: radial-gradient(ellipse at top left, #241f1c 0%, #17130f 45%, #0c0a09 100%);
        color: #f5f0eb;
    }
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
    h1, h2, h3 { font-family: 'Space Grotesk', sans-serif !important; letter-spacing: -0.02em; }

    /* Hero - warm sunset gradient */
    .hero-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 3.2rem; font-weight: 700; line-height: 1.05;
        background: linear-gradient(120deg, #fbbf24 0%, #fb7185 45%, #c084fc 100%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
        margin-bottom: 0.3rem;
    }
    .hero-subtitle { font-size: 1.05rem; color: #a8a29e; font-weight: 400; margin-bottom: 0.5rem; }
    .hero-badge {
        display: inline-block; padding: 0.35rem 0.95rem; border-radius: 999px;
        background: rgba(251, 191, 36, 0.1); border: 1px solid rgba(251, 191, 36, 0.35);
        color: #fcd34d; font-size: 0.8rem; font-weight: 500; margin-bottom: 1.2rem;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: rgba(12, 10, 9, 0.7);
        border-right: 1px solid rgba(251, 191, 36, 0.15);
    }

    /* ---- FIX: make sidebar nav items clearly readable ---- */
    section[data-testid="stSidebar"] [role="radiogroup"] label {
        color: #f5f0eb !important;
        font-size: 1.02rem !important;
        font-weight: 500 !important;
        padding: 0.55rem 0.7rem !important;
        margin: 0.15rem 0 !important;
        border-radius: 10px !important;
        transition: all 0.2s ease;
        width: 100%;
    }
    section[data-testid="stSidebar"] [role="radiogroup"] label:hover {
        background: rgba(251, 191, 36, 0.08) !important;
    }
    section[data-testid="stSidebar"] [role="radiogroup"] label p {
        font-size: 1.02rem !important;
        color: #f5f0eb !important;
    }

    /* Gradient buttons - warm */
    .stButton > button {
        background: linear-gradient(120deg, #f59e0b 0%, #fb7185 55%, #c084fc 100%);
        color: #1c1310; border: none; border-radius: 12px; padding: 0.6rem 1.4rem;
        font-weight: 700; font-family: 'Space Grotesk', sans-serif;
        transition: all 0.25s ease; box-shadow: 0 4px 20px rgba(251, 113, 133, 0.25);
    }
    .stButton > button:hover {
        transform: translateY(-2px); box-shadow: 0 8px 30px rgba(251, 113, 133, 0.45); color: #1c1310;
    }

    /* Chat messages */
    .stChatMessage {
        background: rgba(36, 31, 28, 0.6); border-radius: 16px;
        border: 1px solid rgba(251, 191, 36, 0.12); padding: 0.5rem;
    }

    /* Inputs */
    .stTextArea textarea, .stChatInput textarea {
        background: rgba(36, 31, 28, 0.7) !important;
        border: 1px solid rgba(251, 191, 36, 0.22) !important;
        border-radius: 12px !important; color: #f5f0eb !important;
    }
    .stTextArea textarea:focus, .stChatInput textarea:focus {
        border-color: #fb7185 !important; box-shadow: 0 0 0 2px rgba(251, 113, 133, 0.2) !important;
    }

    /* Feature cards */
    .feature-card {
        background: rgba(36, 31, 28, 0.5); border: 1px solid rgba(251, 191, 36, 0.15);
        border-radius: 16px; padding: 1.4rem; height: 100%; transition: all 0.25s ease;
    }
    .feature-card:hover { border-color: rgba(251, 113, 133, 0.45); transform: translateY(-3px); }
    .feature-icon { font-size: 2rem; margin-bottom: 0.6rem; }
    .feature-title {
        font-family: 'Space Grotesk', sans-serif; font-size: 1.1rem; font-weight: 600;
        color: #f5f0eb; margin-bottom: 0.3rem;
    }
    .feature-desc { font-size: 0.88rem; color: #a8a29e; line-height: 1.5; }

    /* Section headers */
    .section-header {
        font-family: 'Space Grotesk', sans-serif; font-size: 1.8rem; font-weight: 700;
        color: #f5f0eb; margin-bottom: 0.2rem;
    }
    .section-sub { color: #a8a29e; font-size: 0.95rem; margin-bottom: 1.2rem; }

    /* ---- FIX: dark chat input bar at the bottom ---- */
    [data-testid="stBottom"] { background: transparent !important; }
    [data-testid="stBottom"] > div { background: transparent !important; }
    [data-testid="stBottomBlockContainer"] { background: transparent !important; }

    [data-testid="stChatInput"] {
        background: rgba(36, 31, 28, 0.9) !important;
        border: 1px solid rgba(251, 191, 36, 0.28) !important;
        border-radius: 14px !important;
    }
    [data-testid="stChatInput"]:focus-within {
        border-color: #fb7185 !important;
        box-shadow: 0 0 0 2px rgba(251, 113, 133, 0.2) !important;
    }
    [data-testid="stChatInput"] textarea {
        background: transparent !important;
        color: #f5f0eb !important;
        -webkit-text-fill-color: #f5f0eb !important;
    }
    [data-testid="stChatInput"] textarea::placeholder {
        color: #b8b2ac !important;
        opacity: 1 !important;
    }
    /* Send button inside chat input */
    [data-testid="stChatInput"] button {
        background: linear-gradient(120deg, #f59e0b 0%, #fb7185 100%) !important;
        border-radius: 10px !important;
    }
    [data-testid="stChatInput"] button svg { color: #1c1310 !important; fill: #1c1310 !important; }

    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }

    .sidebar-brand {
        font-family: 'Space Grotesk', sans-serif; font-size: 1.5rem; font-weight: 700;
        background: linear-gradient(120deg, #fbbf24 0%, #fb7185 60%, #c084fc 100%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
    }

    section[data-testid="stSidebar"] .stCaption, section[data-testid="stSidebar"] p {
        color: #a8a29e !important;
    }
</style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------------
# 4. HELPER FUNCTIONS
# ------------------------------------------------------------------

def get_chat_response(messages):
    """Send conversation history to GPT-4o-mini and get a text reply."""
    response = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
    return response.choices[0].message.content


def transcribe_audio(audio_bytes):
    """Convert recorded voice into English text.
    Uses Whisper's translation endpoint, so speech in any language
    (English, Urdu, Hindi, etc.) always comes out as English text."""
    audio_file = BytesIO(audio_bytes)
    audio_file.name = "recording.wav"
    transcript = client.audio.translations.create(model="whisper-1", file=audio_file)
    return transcript.text


def text_to_speech(text):
    """Convert text into spoken audio using OpenAI TTS."""
    response = client.audio.speech.create(model="tts-1", voice="nova", input=text)
    return response.content


def generate_image(prompt):
    """Generate an image from a text prompt using GPT Image.
    (DALL-E 3 was retired from the OpenAI API in May 2026;
    gpt-image-1 is the current image generation model.)
    GPT Image returns base64-encoded data, so we decode it to raw bytes."""
    response = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size="1024x1024",
        quality="medium",  # options: low, medium, high, auto
        n=1,
    )
    b64_data = response.data[0].b64_json
    return base64.b64decode(b64_data)


def autoplay_audio(audio_bytes):
    """Embed audio in the page so it plays automatically."""
    b64 = base64.b64encode(audio_bytes).decode()
    md = f"""
        <audio autoplay controls style="width:100%; margin-top:0.5rem;">
        <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
        </audio>
        """
    st.markdown(md, unsafe_allow_html=True)


# ------------------------------------------------------------------
# 5. SIDEBAR
# ------------------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="sidebar-brand">🎙️ VisionVoice AI</div>', unsafe_allow_html=True)
    st.caption("Your all-in-one multi-modal assistant")
    st.divider()

    mode = st.radio(
        "Choose a mode:",
        ["🏠  Home", "💬  Chat", "🎤  Voice", "🎨  Image Generation"],
        index=0,
    )

    st.divider()
    st.markdown("**⚡ Powered by**")
    st.caption("GPT-4o · Whisper · TTS · GPT Image")
    st.divider()
    st.caption("Built by **Azam Hussain**")

    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = [
            {"role": "system", "content": "You are VisionVoice AI, a helpful and friendly assistant. Always respond in clear, natural English, regardless of the language the user uses."}
        ]
        st.rerun()

# ------------------------------------------------------------------
# 6. SESSION STATE
# ------------------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are VisionVoice AI, a helpful and friendly assistant. Always respond in clear, natural English, regardless of the language the user uses."}
    ]

# ==================================================================
# MODE 0: HOME / LANDING
# ==================================================================
if mode == "🏠  Home":
    st.markdown('<div class="hero-badge">✨ Multi-Modal AI · Built with OpenAI</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-title">One assistant.<br>Three superpowers.</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-subtitle">Chat with intelligence, speak naturally, and turn your imagination into images — all in a single interface.</div>',
        unsafe_allow_html=True,
    )
    st.write("")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">💬</div>
            <div class="feature-title">Intelligent Chat</div>
            <div class="feature-desc">Have natural conversations with memory. Ask questions, brainstorm ideas, or get help — powered by GPT-4o.</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🎤</div>
            <div class="feature-title">Voice Conversations</div>
            <div class="feature-desc">Speak your question and hear a natural reply. Whisper transcribes, and lifelike TTS speaks back.</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🎨</div>
            <div class="feature-title">Image Generation</div>
            <div class="feature-desc">Describe anything and watch GPT Image bring it to life — from concept art to photorealistic scenes.</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.write("")
    st.info("👈 Pick a mode from the sidebar to get started.")

# ==================================================================
# MODE 1: TEXT CHAT
# ==================================================================
elif mode == "💬  Chat":
    st.markdown('<div class="section-header">💬 Chat with VisionVoice AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Ask anything — the assistant remembers your conversation.</div>', unsafe_allow_html=True)

    for msg in st.session_state.messages[1:]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if user_input := st.chat_input("Type your message..."):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply = get_chat_response(st.session_state.messages)
                st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})

# ==================================================================
# MODE 2: VOICE
# ==================================================================
elif mode == "🎤  Voice":
    st.markdown('<div class="section-header">🎤 Talk to VisionVoice AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Record your voice — get a reply in both text and speech.</div>', unsafe_allow_html=True)

    audio_value = st.audio_input("Press the mic to record your question")

    if audio_value is not None:
        audio_bytes = audio_value.read()

        with st.spinner("Transcribing your voice..."):
            user_text = transcribe_audio(audio_bytes)
        st.success(f"**You said:** {user_text}")

        st.session_state.messages.append({"role": "user", "content": user_text})
        with st.spinner("Thinking..."):
            reply = get_chat_response(st.session_state.messages)
        st.session_state.messages.append({"role": "assistant", "content": reply})

        st.markdown(f"**Assistant:** {reply}")

        with st.spinner("Generating voice reply..."):
            speech_bytes = text_to_speech(reply)
        autoplay_audio(speech_bytes)

# ==================================================================
# MODE 3: IMAGE GENERATION
# ==================================================================
elif mode == "🎨  Image Generation":
    st.markdown('<div class="section-header">🎨 Generate Images with GPT Image</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Describe any image you can imagine — AI will create it.</div>', unsafe_allow_html=True)

    image_prompt = st.text_area(
        "Describe your image:",
        placeholder="e.g. A futuristic city at sunset with flying cars, cinematic digital art",
        height=100,
    )

    if st.button("✨ Generate Image", type="primary"):
        if image_prompt.strip():
            with st.spinner("Creating your image... (this takes a few seconds)"):
                try:
                    image_bytes = generate_image(image_prompt)
                    st.image(image_bytes, caption=image_prompt, use_container_width=True)
                    st.download_button(
                        label="⬇️ Download image",
                        data=image_bytes,
                        file_name="visionvoice_image.png",
                        mime="image/png",
                    )
                except Exception as e:
                    st.error(f"Something went wrong: {e}")
        else:
            st.warning("Please enter a description first.")