"""
Data storage module
Handles saving and retrieving user data using JSON files
"""

import json
import os
from datetime import datetime

class UserStorage:
    """Class to handle user data storage and retrieval"""
    
    def __init__(self, storage_file="storage/users.json"):
        self.storage_file = storage_file
        self._ensure_storage_directory()
        self._ensure_storage_file()
    
    def _ensure_storage_directory(self):
        """Create storage directory if it doesn't exist"""
        storage_dir = os.path.dirname(self.storage_file)
        if not os.path.exists(storage_dir):
            os.makedirs(storage_dir)
    
    def _ensure_storage_file(self):
        """Create storage file if it doesn't exist"""
        if not os.path.exists(self.storage_file):
            with open(self.storage_file, 'w') as f:
                json.dump({}, f)
    
    def save_user(self, username, repositories):
        """
        Save or update user data
        
        Args:
            username (str): GitHub username
            repositories (list): List of repository data
        """
        try:
            # Load existing data
            users_data = self._load_data()
            
            # Update user data
            users_data[username] = {
                'repositories': repositories,
                'last_updated': datetime.now().isoformat(),
                'total_repos': len(repositories)
            }
            
            # Save back to file
            self._save_data(users_data)
            
        except Exception as e:
            raise Exception(f"Error saving user data: {str(e)}")
    
    def get_user(self, username):
        """
        Get user data by username
        
        Args:
            username (str): GitHub username
            
        Returns:
            dict: User data or None if not found
        """
        try:
            users_data = self._load_data()
            return users_data.get(username)
        except Exception as e:
            raise Exception(f"Error retrieving user data: {str(e)}")
    
    def get_all_users(self):
        """
        Get all stored users
        
        Returns:
            dict: All user data
        """
        try:
            return self._load_data()
        except Exception as e:
            raise Exception(f"Error retrieving all users: {str(e)}")
    
    def _load_data(self):
        """Load data from storage file"""
        try:
            with open(self.storage_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}
    
    def _save_data(self, data):
        """Save data to storage file"""
        with open(self.storage_file, 'w') as f:
            json.dump(data, f, indent=2)
