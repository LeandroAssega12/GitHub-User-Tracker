"""
Main Flask application for GitHub User Repository Tracker
Simple web server that fetches and stores GitHub user repository data
"""

from flask import Flask, render_template, request, jsonify
import os
import sys

# Backend directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from github_api import GitHubAPI
from storage import UserStorage
from background import BackgroundRefresh

app = Flask(__name__)

# Initialize components
github_api = GitHubAPI()
user_storage = UserStorage()
background_refresh = BackgroundRefresh(user_storage, github_api)

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/api/search', methods=['POST'])
def search_user():
    """
    API endpoint to search for a GitHub user's repositories
    Returns first 5 repositories with name, html_url, description, language
    """
    try:
        data = request.get_json()
        username = data.get('username')
        
        if not username:
            return jsonify({'error': 'Username is required'}), 400
        
        # Check if user exists in storage
        existing_user = user_storage.get_user(username)
        is_new_user = existing_user is None
        
        # Fetch repositories from GitHub API
        repositories = github_api.get_user_repositories(username)
        
        if not repositories:
            return jsonify({'error': 'User not found or has no repositories'}), 404
        
        first_five = repositories[:5]
        
        # Extract required fields
        repo_data = []
        for repo in first_five:
            repo_info = {
                'name': repo.get('name', ''),
                'html_url': repo.get('html_url', ''),
                'description': repo.get('description', 'No description'),
                'language': repo.get('language', 'No language specified')
            }
            repo_data.append(repo_info)
        
        # Store/update user data
        user_storage.save_user(username, repo_data)
        
        response = {
            'repositories': repo_data,
            'status': 'new_user' if is_new_user else 'updated_existing_user',
            'username': username
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/users', methods=['GET'])
def get_all_users():
    """API endpoint to get all stored users (for debugging)"""
    try:
        users = user_storage.get_all_users()
        return jsonify(users)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Start background refresh process
    background_refresh.start()
    
    # Run Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
