# app.py
"""
Main entry point for the Flask NER web application.
It initializes the Flask app and registers the routes.
"""

from flask import Flask
from routes.main_routes import main_routes

# Create Flask app
app = Flask(__name__)

# Register routes blueprint (modular structure)
app.register_blueprint(main_routes)

# Run the app
if __name__ == "__main__":
    app.run(debug=True)
