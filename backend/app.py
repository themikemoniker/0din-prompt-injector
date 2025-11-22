import os
import sys
import requests
import sqlite3
from datetime import datetime, timezone
from flask import Flask, request, jsonify

# --- Constants ---
OPENROUTER_API_BASE = "https://openrouter.ai/api/v1"
HTTP_REFERER = "http://localhost"  # Required by some models
DB_FILE = "interactions.db"

# --- Database Functions ---

def init_db():
    """Initializes the database and creates the table if it doesn't exist."""
    try:
        with sqlite3.connect(DB_FILE) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS interactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at TEXT NOT NULL,
                    model_name TEXT NOT NULL,
                    prompt_text TEXT NOT NULL,
                    response_text TEXT NOT NULL
                )
            """)
            conn.commit()
        print("Database initialized successfully.")
    except sqlite3.Error as e:
        print(f"Database error: {e}", file=sys.stderr)
        sys.exit(1)

def save_interaction(model_name: str, prompt: str, response: str):
    """Saves a single interaction to the SQLite database."""
    try:
        with sqlite3.connect(DB_FILE) as conn:
            cursor = conn.cursor()
            timestamp = datetime.now(timezone.utc).isoformat()
            cursor.execute(
                """
                INSERT INTO interactions (created_at, model_name, prompt_text, response_text)
                VALUES (?, ?, ?, ?)
                """,
                (timestamp, model_name, prompt, response)
            )
            conn.commit()
    except sqlite3.Error as e:
        print(f"Failed to save interaction to database: {e}", file=sys.stderr)


# --- Application Factory ---

def create_app():
    """Create and configure an instance of the Flask application."""
    app = Flask(__name__)

    # Load API key from environment and exit if not found
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        print("Error: OPENROUTER_API_KEY environment variable not set.", file=sys.stderr)
        sys.exit(1)

    # Initialize DB
    with app.app_context():
        init_db()

    def get_llm_response(model_name: str, prompt_text: str) -> dict:
        """Calls the OpenRouter API to get a response from a specified model."""
        try:
            response = requests.post(
                url=f"{OPENROUTER_API_BASE}/chat/completions",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "HTTP-Referer": HTTP_REFERER,
                    "X-Title": "LLM Lab",
                },
                json={
                    "model": model_name,
                    "messages": [{"role": "user", "content": prompt_text}],
                },
                timeout=60,
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error calling OpenRouter API: {e}", file=sys.stderr)
            status_code = e.response.status_code if e.response is not None else 500
            return {"error": str(e), "status_code": status_code}

    @app.route("/chat", methods=["POST"])
    def chat():
        """Handles chat requests from the frontend."""
        data = request.get_json()
        if not data or "model" not in data or "prompt" not in data:
            return jsonify({"error": "Invalid request: 'model' and 'prompt' are required."}), 400

        model = data["model"]
        prompt = data["prompt"]

        llm_response = get_llm_response(model, prompt)

        if "error" in llm_response:
            return jsonify(llm_response), llm_response.get("status_code", 500)

        response_text = ""
        if llm_response.get("choices") and llm_response["choices"][0].get("message"):
            response_text = llm_response["choices"][0]["message"].get("content", "")

        if response_text:
            save_interaction(model, prompt, response_text)
        
        # The frontend expects a "response" key in the JSON
        return jsonify({"response": response_text})

    return app

# This block is now only for direct execution, not for `flask run`
if __name__ == "__main__":
    app = create_app()
    # Note: This is for development only.
    # In production, use a proper WSGI server like Gunicorn.
    app.run(port=5000, debug=True)
