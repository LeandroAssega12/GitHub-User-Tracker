"""
Background refresh module
Handles periodic updates of stored user data
"""

import threading
import time
import schedule
from datetime import datetime, timedelta

class BackgroundRefresh:
    """Class to handle background data refresh"""
    
    def __init__(self, user_storage, github_api, refresh_interval_hours=24):
        self.user_storage = user_storage
        self.github_api = github_api
        self.refresh_interval_hours = refresh_interval_hours
        self.running = False
        self.thread = None
    
    def start(self):
        """Start the background refresh process"""
        if not self.running:
            self.running = True
            self.thread = threading.Thread(target=self._run_scheduler, daemon=True)
            self.thread.start()
            print(f"Background refresh started - will refresh every {self.refresh_interval_hours} hours")
    
    def stop(self):
        """Stop the background refresh process"""
        self.running = False
        if self.thread:
            self.thread.join()
    
    def _run_scheduler(self):
        """Run the scheduler in a separate thread"""
        # Schedule refresh job
        schedule.every(self.refresh_interval_hours).hours.do(self._refresh_all_users)
        
        # Run scheduler
        while self.running:
            schedule.run_pending()
            time.sleep(60)  # Check every minute
    
    def _refresh_all_users(self):
        """Refresh data for all stored users"""
        try:
            print("Starting background refresh of all users...")
            users_data = self.user_storage.get_all_users()
            
            for username in users_data.keys():
                try:
                    print(f"Refreshing data for user: {username}")
                    
                    # Fetch fresh data from GitHub
                    repositories = self.github_api.get_user_repositories(username)
                    
                    if repositories:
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
                        
                        # Update stored data
                        self.user_storage.save_user(username, repo_data)
                        print(f"Successfully refreshed data for {username}")
                    
                    # Small delay to respect rate limits
                    time.sleep(1)
                    
                except Exception as e:
                    print(f"Error refreshing data for {username}: {str(e)}")
                    continue
            
            print("Background refresh completed")
            
        except Exception as e:
            print(f"Error during background refresh: {str(e)}")
    
    def force_refresh(self):
        """Manually trigger a refresh of all users"""
        self._refresh_all_users()
