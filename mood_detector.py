def detect_mood(text):
    text = text.lower()

    happy_words = ["happy", "joy", "great", "awesome", "excited", "good", "fun", "love"]
    sad_words = ["sad", "depressed", "cry", "bad", "lonely", "upset", "tired", "bored"]
    angry_words = ["angry", "mad", "furious", "annoyed", "irritated", "hate"]
    stressed_words = ["stressed", "anxious", "worried", "nervous"]

    if any(word in text for word in happy_words):
        return "happy"
    elif any(word in text for word in sad_words):
        return "sad"
    elif any(word in text for word in angry_words):
        return "angry"
    elif any(word in text for word in stressed_words):
        return "stressed"
    else:
        return "neutral"
