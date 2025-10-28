"""
GitHub API integration module
Handles communication with GitHub's REST API
"""

import requests
import time

class GitHubAPI:
    """Class to handle GitHub API interactions"""
    
    def __init__(self):
        self.base_url = "https://api.github.com"
        self.rate_limit_remaining = 60  # GitHub's rate limit without auth
        self.last_request_time = 0
    
    def get_user_repositories(self, username):
        """
        Fetch repositories for a given GitHub username
        
        Args:
            username (str): GitHub username
            
        Returns:
            list: List of repository dictionaries
        """
        try:
            # Rate limiting: wait if we've made requests too quickly
            self._handle_rate_limiting()
            
            url = f"{self.base_url}/users/{username}/repos"
            
            # Make request to GitHub API
            response = requests.get(url, timeout=10)
            
            # Update rate limit info
            self.rate_limit_remaining = int(response.headers.get('X-RateLimit-Remaining', 0))
            
            if response.status_code == 404:
                return None  # User not found
            elif response.status_code == 403:
                raise Exception("Rate limit exceeded. Please try again later.")
            elif response.status_code != 200:
                raise Exception(f"GitHub API error: {response.status_code}")
            
            repositories = response.json()
            return repositories
            
        except requests.exceptions.RequestException as e:
            raise Exception(f"Network error: {str(e)}")
        except Exception as e:
            raise Exception(f"Error fetching repositories: {str(e)}")
    
    def _handle_rate_limiting(self):
        """Handle rate limiting by adding delays between requests"""
        current_time = time.time()
        time_since_last_request = current_time - self.last_request_time
        
        # If we've made a request in the last second, wait
        if time_since_last_request < 1:
            time.sleep(1 - time_since_last_request)
        
        self.last_request_time = time.time()
    
    def get_rate_limit_info(self):
        """Get current rate limit information"""
        return {
            'remaining': self.rate_limit_remaining,
            'limit': 60
        }
