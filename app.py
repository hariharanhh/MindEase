import streamlit as st
import datetime

# --- PROFESSIONAL CONFIGURATION ---
st.set_page_config(
    page_title="MindEase - AI Mental Health Support",
    page_icon="🧠",
    layout="wide"
)

# Try to import the logic file. If it fails, show a clear error to the user.
try:
    import bot_responses
except ImportError:
    st.error("⚠️ Error: 'bot_responses.py' not found! Please make sure both files are in the same folder.")
    st.stop()

# --- SESSION STATE (Memory) ---
if "history" not in st.session_state:
    st.session_state.history = []

# --- SIDEBAR DESIGN ---
with st.sidebar:
    st.title("🧠 MindEase")
    st.markdown("### Your Safe Space")
    st.info("This AI Companion is designed to listen to you without judgment.")

    st.markdown("---")
    st.write("**Emergency Contacts:**")
    st.caption("📞 14416 (India Mental Health)")
    st.caption("📞 9152987821 (iCall)")

    st.markdown("---")
    if st.button("🗑️ Clear Conversation"):
        st.session_state.history = []
        st.rerun()

# --- MAIN PAGE DESIGN ---
st.title("MindEase: Mental Health Support System")
st.markdown("#### *Hello friend. How are you feeling right now?*")

# Display Chat History
# We use a container to keep the chat organized
chat_container = st.container()

with chat_container:
    for sender, message, timestamp in st.session_state.history:
        if sender == "User":
            with st.chat_message("user", avatar="👤"):
                st.write(message)
                st.caption(f"{timestamp}")
        else:
            with st.chat_message("assistant", avatar="🤖"):
                st.write(message)
                st.caption(f"{timestamp}")

# --- INPUT AREA ---
# Using the modern chat_input (looks like WhatsApp/ChatGPT)
user_input = st.chat_input(
    "Type your message here... (e.g., Hi, I feel happy, Thanks)")

if user_input:
    # Get current time
    current_time = datetime.datetime.now().strftime("%I:%M %p")

    # 1. Display User Message
    with st.chat_message("user", avatar="👤"):
        st.write(user_input)
        st.caption(f"{current_time}")

    # 2. Get Response
    # We wrap this in a try-except to catch any hidden errors
    try:
        bot_reply = bot_responses.get_response(user_input)
    except Exception as e:
        bot_reply = f"Error: Something went wrong in the code. Details: {e}"

    # 3. Display Bot Message
    with st.chat_message("assistant", avatar="🤖"):
        st.write(bot_reply)
        st.caption(f"{current_time}")

    # 4. Save to History
    st.session_state.history.append(("User", user_input, current_time))
    st.session_state.history.append(("Bot", bot_reply, current_time))
