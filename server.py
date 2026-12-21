"""
Emotion Detection Web Application.

This module provides a Flask web application that uses
IBM Watson NLP to analyze emotions in user-provided text.
"""

from flask import Flask, render_template, request

from EmotionDetection import emotion_detector


app = Flask(__name__)


@app.route('/')
def index():
    """
    Render the home page of the Emotion Detection application.

    Returns:
        str: Rendered HTML template.
    """
    return render_template('index.html')


@app.route('/emotionDetector')
def detect_emotion():
    """
    Analyze user-provided text and return emotion detection results.

    Retrieves the text from the HTTP request, calls the
    emotion_detector function, and formats the response.

    Returns:
        str: Formatted emotion scores and dominant emotion,
             or an error message for invalid input.
    """

    text_to_analyze = request.args.get('textToAnalyze', '')

    response = emotion_detector(text_to_analyze)

    if response['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    anger = response['anger']
    disgust = response['disgust']
    fear = response['fear']
    joy = response['joy']
    sadness = response['sadness']
    dominant_emotion = response['dominant_emotion']

    formatted_response = (
        "For the given statement, the system response is "
        f"'anger': {anger}, "
        f"'disgust': {disgust}, "
        f"'fear': {fear}, "
        f"'joy': {joy} and "
        f"'sadness': {sadness}. "
        f"The dominant emotion is {dominant_emotion}."
    )

    return formatted_response


if __name__ == '__main__':
    app.run(host='localhost', port=5000)
