# routes/main_routes.py
"""
This file defines all the web routes for our Flask app.
Each route handles a specific webpage or user action.
"""

from flask import Blueprint, render_template, request
from transformers import pipeline

# Define a Blueprint for modular routes
main_routes = Blueprint('main_routes', __name__)

# Load the Hugging Face NER model
# MODEL_NAME: dbmdz/bert-large-cased-finetuned-conll03-english
model_name = "dbmdz/bert-large-cased-finetuned-conll03-english"

# Initialize the NLP pipeline (only once when the app starts)
nlp = pipeline("ner", model=model_name, grouped_entities=True)


@main_routes.route('/')
def index():
    """Render the homepage where the user can enter text."""
    return render_template('index.html')


@main_routes.route('/analyze', methods=['POST'])
def analyze_text():
    """
    This route handles form submission.
    It takes user input, runs the NER model, and displays results.
    """
    user_text = request.form['user_text']

    # Use the LLM to extract named entities
    results = nlp(user_text)

    # Example result item: {'entity_group': 'ORG', 'score': 0.998, 'word': 'Google'}

    return render_template('result.html', text=user_text, results=results)
