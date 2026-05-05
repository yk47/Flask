from flask import Flask, render_template, request

app = Flask(__name__)

# Simple AI logic (basic sentiment keywords)
def analyze_sentiment(text):
    positive_words = ["good", "great", "happy", "awesome", "excellent"]
    negative_words = ["bad", "sad", "terrible", "awful", "worst"]

    text = text.lower()

    for word in positive_words:
        if word in text:
            return "Positive 😊"

    for word in negative_words:
        if word in text:
            return "Negative 😞"

    return "Neutral 😐"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    user_input = request.form['text']
    result = analyze_sentiment(user_input)
    return render_template('result.html', result=result, text=user_input)

if __name__ == '__main__':
    app.run(debug=True)