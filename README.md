# LLM Lab

LLM Lab is a simple, self-hosted web application for interacting with various Large Language Models (LLMs) through the OpenRouter API. It features a separate backend for logic and a web-based frontend for the user interface.

All interactions (prompts and responses) are logged in a local SQLite database, which can be easily exported to a CSV file for analysis.

## Features

- **Web-Based UI**: A clean user interface built with Flet for interacting with models.
- **Extensive Model Selection**: A categorized dropdown menu of popular and available models from OpenRouter.
- **Interaction Logging**: Automatically saves all prompts and responses to a local SQLite database (`backend/interactions.db`).
- **CSV Export**: A utility script to export the interaction history to a CSV file.

## Project Structure

```
llm_lab/
├── backend/
│   ├── backend_venv/
│   ├── app.py              # Flask backend server
│   ├── interactions.db     # SQLite database for logging
│   ├── export_to_csv.py    # Script to export DB to CSV
│   └── requirements.txt
└── frontend/
    ├── frontend_venv/
    ├── main.py             # Flet frontend application
    └── requirements.txt
```

## Setup and Installation

The project uses two separate Python virtual environments for the backend and frontend to keep dependencies isolated.

### 1. Backend Setup

First, set up the Flask backend server.

```bash
# Navigate to the project's root directory
cd /path/to/llm_lab

# Activate the backend virtual environment
source backend/backend_venv/bin/activate

# Install the required dependencies
pip install -r backend/requirements.txt

# Deactivate when you're done
deactivate
```

### 2. Frontend Setup

Next, set up the Flet frontend application.

```bash
# Navigate to the project's root directory
cd /path/to/llm_lab

# Activate the frontend virtual environment
source frontend/frontend_venv/bin/activate

# Install the required dependencies
pip install -r frontend/requirements.txt

# Deactivate when you're done
deactivate
```

## Running the Application

To run the application, you need to run the backend and frontend servers in two separate terminals.

### Terminal 1: Run the Backend

```bash
# Navigate to the project's root directory
cd /path/to/llm_lab

# Activate the backend virtual environment
source backend/backend_venv/bin/activate

# IMPORTANT: Set your OpenRouter API key
export OPENROUTER_API_KEY="your_real_openrouter_key"

# Run the Flask server
flask run
```
The backend will start on `http://127.0.0.1:5000`.

### Terminal 2: Run the Frontend

```bash
# Navigate to the project's root directory
cd /path/to/llm_lab

# Activate the frontend virtual environment
source frontend/frontend_venv/bin/activate

# Run the Flet app in web mode
flet run --web frontend/main.py
```
The command will output a URL (e.g., `http://127.0.0.1:8550`). Open this URL in your web browser to use the application.

## Exporting Interaction History

The `export_to_csv.py` script allows you to export the contents of the `interactions.db` database to a CSV file named `interactions_export.csv`.

To run the script:

```bash
# Navigate to the project's root directory
cd /path/to/llm_lab

# Activate the backend virtual environment
source backend/backend_venv/bin/activate

# Run the export script
python backend/export_to_csv.py
```
A file named `interactions_export.csv` will be created in the `backend` directory.
