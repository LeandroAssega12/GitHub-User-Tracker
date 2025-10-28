# Software Engineer Interview Project - Leandro Assega - GitHub User Repository Tracker

A simple web application that retrieves and stores GitHub user repository information.

## Features

- Input GitHub username to fetch repository data
- Displays first 5 repositories with name, URL, description, and language
- Stores user data locally in JSON files
- Updates existing user records
- Background refresh of stored data

## Setup

1. Create and activate a virtual environment:
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate virtual environment
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Open your browser and go to `http://localhost:5000`

## Project Structure

```
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── frontend/             # Frontend files
│   ├── index.html        # Main HTML page
│   ├── style.css         # CSS styling
│   └── script.js         # JavaScript functionality
├── backend/              # Backend logic
│   ├── github_api.py     # GitHub API integration
│   ├── storage.py        # Data storage functions
│   └── background.py     # Background refresh process
└── storage/              # Data storage directory
    └── users.json        # User data storage
```
