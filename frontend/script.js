document.getElementById('submit-text').addEventListener('click', () => {
    const textInput = document.getElementById('text-input').value;

    fetch('http://127.0.0.1:5000/analyze', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text: textInput }),
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById('emotion-results').innerText = `Emotions: Positive - ${data.emotions.positive.toFixed(2)}, Neutral - ${data.emotions.neutral.toFixed(2)}, Negative - ${data.emotions.negative.toFixed(2)}`;
        document.getElementById('wellness-score').innerText = `Wellness Score: ${data.wellness_score.toFixed(2)}`;
        document.getElementById('coping-tips').innerText = `Coping Tips: ${data.coping_tips.join(', ')}`;
    })
    .catch((error) => {
        console.error('Error:', error);
    });
});
