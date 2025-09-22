from flask import Flask, request, jsonify
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

app = Flask(__name__)

# Download the VADER lexicon if it's not already downloaded
try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except LookupError:
    nltk.download('vader_lexicon')

sia = SentimentIntensityAnalyzer()

@app.route('/analyze', methods=['POST'])
def analyze_text():
    data = request.get_json()
    text = data.get('text', '')

    # Perform sentiment analysis
    sentiment_scores = sia.polarity_scores(text)

    # You can define your own logic to calculate a wellness score
    # For this example, let's use the compound score as a base
    wellness_score = (sentiment_scores['compound'] + 1) * 50  # Scale to 0-100

    # Basic emotion detection (can be expanded)
    emotions = {
        'positive': sentiment_scores['pos'],
        'neutral': sentiment_scores['neu'],
        'negative': sentiment_scores['neg']
    }

    # Personalized coping tips (example)
    coping_tips = []
    if sentiment_scores['compound'] < -0.2:
        coping_tips.append("It seems you're feeling down. Consider talking to a friend or practicing mindfulness.")
    elif sentiment_scores['compound'] > 0.5:
        coping_tips.append("It's great that you're feeling positive! Keep up the good vibes.")
    else:
        coping_tips.append("Every day has its ups and downs. Keep taking care of yourself.")

    return jsonify({
        'emotions': emotions,
        'wellness_score': wellness_score,
        'coping_tips': coping_tips
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
