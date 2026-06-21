import random

# --------------------------------------------------------------------------
# PROFESSIONAL DATASET (KNOWLEDGE BASE)
# --------------------------------------------------------------------------
responses_data = {
    # --- SOCIAL INTERACTIONS (Greetings & Politeness) ---
    "greeting": {
        "keywords": ["hi", "hello", "hey", "greetings", "wassup", "good morning", "good evening"],
        "answers": [
            "Hello there! 👋 How are you feeling today?",
            "Hi! I'm here to listen. How can I support you?",
            "Greetings! It's good to see you here. What's on your mind?"
        ]
    },
    "gratitude": {
        "keywords": ["thank", "thanks", "thank you", "thx", "appreciate", "grateful"],
        "answers": [
            "You are very welcome! 🌟 Take care of yourself.",
            "I'm glad I could help. Have a wonderful day ahead!",
            "Anytime! Remember, I'm always here if you need to talk."
        ]
    },
    "farewell": {
        "keywords": ["bye", "goodbye", "see you", "cya", "exit", "quit"],
        "answers": [
            "Goodbye! 👋 Take care and be kind to yourself.",
            "See you soon! Remember, you are doing great.",
            "Bye! Wishing you peace and happiness."
        ]
    },
    "identity": {
        "keywords": ["who are you", "what are you", "your name", "bot"],
        "answers": [
            "I am MindEase, your AI companion for emotional support. 🤖",
            "I'm a mental health support bot created to listen and help you feel better."
        ]
    },

    # --- EMOTIONAL SUPPORT (Mental Health) ---
    "happy": {
        "keywords": ["happy", "good", "great", "joy", "excited", "awesome", "wonderful", "fine"],
        "answers": [
            "That is fantastic! 🌟 Happiness contributes to good health. What made your day special?",
            "I'm delighted to hear that! Keep spreading those positive vibes. 😊",
            "Wonderful! Remember this feeling. Is there something specific you're celebrating?"
        ]
    },
    "sad": {
        "keywords": ["sad", "down", "unhappy", "depressed", "cry", "crying", "low", "bad"],
        "answers": [
            "I am sorry you are feeling this way. It is okay to be sad sometimes. Do you want to talk about it?",
            "Sending you a virtual hug. 🫂 You are stronger than you think. I'm here to listen.",
            "Take your time. Process your feelings. Remember, this too shall pass. 💙"
        ]
    },
    "anxious": {
        "keywords": ["anxious", "scared", "nervous", "worry", "worried", "panic", "fear"],
        "answers": [
            "Take a deep breath. 🌿 Inhale... Exhale... You are safe right now.",
            "Anxiety is tough, but so are you. Try to focus on 3 things you can see around you right now.",
            "Let's take it one step at a time. You don't have to solve everything today."
        ]
    },
    "angry": {
        "keywords": ["angry", "mad", "furious", "irritated", "hate", "rage"],
        "answers": [
            "It sounds like you are frustrated. It is healthy to let it out. I am listening.",
            "Anger is a valid emotion. Take a moment to breathe before you react. 🛑",
            "I hear you. Whatever made you angry, we can work through it together."
        ]
    },
    "suicide": {
        "keywords": ["suicide", "kill myself", "die", "end it", "hopeless"],
        "answers": [
            "❗ PLEASE READ: You are valuable and your life matters. \nIf you are in danger, please call a helpline immediately.\nIn India, call **14416** (Mental Health Helpline) or **9152987821** (iCall)."
        ]
    }
}


def get_response(user_input):
    """
    Analyzes the input against the dataset and returns a professional response.
    """
    if not user_input:
        return "I am listening. Please type something."

    user_input = user_input.lower()

    # 1. Search for keywords in our dataset
    for category, data in responses_data.items():
        for keyword in data["keywords"]:
            # Check if the keyword exists effectively in the sentence
            if keyword in user_input:
                return random.choice(data["answers"])

    # 2. Fallback response if no keyword matches
    return "I hear you. Could you tell me a bit more about that? I am here to support you."
