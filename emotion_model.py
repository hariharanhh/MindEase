from transformers import pipeline


def load_emotion_model():
    # Indha function call pannum bodhu dhaan model download aagum
    return pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base")
