from flask import Flask, render_template, request, jsonify
from mood_detector import detect_mood
import random

app = Flask(__name__)

songs = {
    "happy": ["Happy – Pharrell Williams", "Good Life – Kanye West", "Uptown Funk – Bruno Mars"],
    "sad": ["Someone Like You – Adele", "Fix You – Coldplay", "Let Her Go – Passenger"],
    "angry": ["Lose Yourself – Eminem", "In the End – Linkin Park", "Numb – Linkin Park"],
    "stressed": ["Weightless – Marconi Union", "Breathe – Pink Floyd", "Lovely – Billie Eilish"],
    "neutral": ["Let It Be – The Beatles", "Counting Stars – OneRepublic", "Viva La Vida – Coldplay"]
}

quotes = {
    "happy": [
        "Happiness is not by chance, but by choice.",
        "Keep smiling — it makes people wonder what you’re up to!"
    ],
    "sad": [
        "Even the darkest night will end and the sun will rise.",
        "It’s okay to feel sad — emotions make us human."
    ],
    "angry": [
        "For every minute you are angry, you lose sixty seconds of happiness.",
        "Stay calm. Don’t let anger control you."
    ],
    "stressed": [
        "Relax. Nothing is under control — and that’s okay.",
        "Take a deep breath. You’ve got this."
    ],
    "neutral": [
        "Balance is the key to life.",
        "Stay grounded and be present in the moment."
    ]
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/mood', methods=['POST'])
def get_mood():
    user_text = request.form.get('text')
    mood = detect_mood(user_text)

    song = random.choice(songs[mood])
    quote = random.choice(quotes[mood])

    return jsonify({"mood": mood, "song": song, "quote": quote})

if __name__ == '__main__':
    app.run(debug=True)
