# Gemini Project Context: llm_lab

This file contains the context for the `llm_lab` project.

## 1. High-Level Goals

- **Project Name:** `llm_lab`
- **Objective:** Create a simple application to interact with various LLMs via OpenRouter, with a separate backend and frontend.
- **Virtual Environments:** Use two separate virtual environments for the backend and frontend.

## 2. Project Structure

```
llm_lab/
├── backend/
│   ├── backend_venv/
│   ├── app.py
│   ├── interactions.db
│   └── export_to_csv.py
└── frontend/
    └── frontend_venv/
```

- **`backend/`**: Contains the Flask REST API, SQLite database, and OpenRouter client logic.
- **`frontend/`**: Will contain the Flet UI application.

## 3. Backend Details

- **Framework:** Flask
- **Virtual Environment:** `backend/backend_venv`
- **Dependencies:** `flask`, `requests`
- **Main File:** `app.py`
- **Database:**
    - **File:** `backend/interactions.db` (SQLite)
    - **Table:** `interactions`
    - **Schema:**
        - `id` INTEGER PRIMARY KEY AUTOINCREMENT
        - `created_at` TEXT (ISO 8601)
        - `model_name` TEXT
        - `prompt_text` TEXT
        - `response_text` TEXT
- **API Endpoint:**
    - `POST /chat`
    - **Request Body:** `{ "model": "<model-id>", "prompt": "<prompt-text>" }`
- **LLM Provider:**
    - **Service:** OpenRouter
    - **API Key:** Loaded from `OPENROUTER_API_KEY` environment variable.
- **Scripts:**
    - `export_to_csv.py`: Exports the `interactions` table to `interactions_export.csv`.

## 4. Frontend Details

- **Framework:** Flet (to be implemented)
- **Virtual Environment:** `frontend/frontend_venv`
- **Dependencies:** `flet` (to be installed)
- **Functionality:** Will provide a UI to select a model, enter a prompt, and display the response from the backend API.
