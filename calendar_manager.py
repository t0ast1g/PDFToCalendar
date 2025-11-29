"""
Google Calendar Manager Module
Handles authentication and event creation in Google Calendar.
"""
import os
import pickle
from typing import List, Dict, Optional
from datetime import datetime, timedelta
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


# Scopes required for Google Calendar access
SCOPES = ['https://www.googleapis.com/auth/calendar']


class CalendarManager:
    """Manages Google Calendar authentication and event operations."""
    
    def __init__(self, credentials_file: str = "credentials.json", token_file: str = "token.json"):
        """
        Initialize the Calendar Manager.
        
        Args:
            credentials_file: Path to Google OAuth credentials JSON file
            token_file: Path to store/load authentication token
        """
        self.credentials_file = credentials_file
        self.token_file = token_file
        self.service = None
        self.authenticate()
    
    def authenticate(self):
        """
        Authenticate with Google Calendar API.
        
        Uses stored token if available, otherwise initiates OAuth flow.
        """
        creds = None
        
        # Load existing token if available
        if os.path.exists(self.token_file):
            try:
                with open(self.token_file, 'rb') as token:
                    creds = pickle.load(token)
            except Exception as e:
                print(f"Warning: Could not load token file: {e}")
        
        # Refresh or get new credentials if needed
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                print("Refreshing access token...")
                creds.refresh(Request())
            else:
                if not os.path.exists(self.credentials_file):
                    raise FileNotFoundError(
                        f"Credentials file not found: {self.credentials_file}\n"
                        f"Please download your OAuth credentials from Google Cloud Console.\n"
                        f"See README.md for instructions."
                    )
                
                print("Starting OAuth authentication flow...")
                print("A browser window will open for you to authorize the application.")
                
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, SCOPES
                )
                creds = flow.run_local_server(port=0)
            
            # Save credentials for future use
            with open(self.token_file, 'wb') as token:
                pickle.dump(creds, token)
            print("Authentication successful!")
        
        # Build the service
        self.service = build('calendar', 'v3', credentials=creds)
    
    def create_event(self, event_data: Dict, calendar_id: str = 'primary') -> Dict:
        """
        Create a single event in Google Calendar.
        
        Args:
            event_data: Dictionary with event information (from EventParser)
            calendar_id: Calendar ID to add event to (default: 'primary')
            
        Returns:
            Created event data from Google Calendar API
        """
        # Convert our event format to Google Calendar format
        google_event = {
            'summary': event_data['summary'],
            'description': event_data.get('description', ''),
        }
        
        # All events are all-day events for academic calendars
        # Use 'date' instead of 'dateTime' to mark as all-day
        google_event['start'] = {'date': event_data['start_date']}
        google_event['end'] = {
            'date': self._get_end_date_for_calendar(event_data['end_date'])
        }
        
        try:
            event = self.service.events().insert(
                calendarId=calendar_id,
                body=google_event
            ).execute()
            
            return event
            
        except HttpError as e:
            raise Exception(f"Failed to create event '{event_data['summary']}': {str(e)}")
    
    def create_events_batch(self, events: List[Dict], calendar_id: str = 'primary') -> Dict:
        """
        Create multiple events in Google Calendar.
        
        Args:
            events: List of event dictionaries
            calendar_id: Calendar ID to add events to (default: 'primary')
            
        Returns:
            Dictionary with success/failure counts and details
        """
        results = {
            'success': 0,
            'failed': 0,
            'errors': []
        }
        
        print(f"\nAdding {len(events)} events to Google Calendar...")
        
        for i, event_data in enumerate(events, 1):
            try:
                event = self.create_event(event_data, calendar_id)
                results['success'] += 1
                print(f"✓ [{i}/{len(events)}] Added: {event_data['summary']}")
                
            except Exception as e:
                results['failed'] += 1
                error_msg = f"✗ [{i}/{len(events)}] Failed: {event_data['summary']} - {str(e)}"
                results['errors'].append(error_msg)
                print(error_msg)
        
        return results
    
    def _get_end_date_for_calendar(self, end_date: str) -> str:
        """
        Adjust end date for Google Calendar all-day events.
        
        Google Calendar all-day events are exclusive of the end date,
        so we need to add one day.
        
        Args:
            end_date: End date in YYYY-MM-DD format
            
        Returns:
            Adjusted end date in YYYY-MM-DD format
        """
        try:
            date_obj = datetime.strptime(end_date, '%Y-%m-%d')
            adjusted_date = date_obj + timedelta(days=1)
            return adjusted_date.strftime('%Y-%m-%d')
        except ValueError:
            # If parsing fails, return original
            return end_date
    
    def list_calendars(self) -> List[Dict]:
        """
        List all available calendars for the authenticated user.
        
        Returns:
            List of calendar dictionaries with 'id' and 'summary' keys
        """
        try:
            calendar_list = self.service.calendarList().list().execute()
            calendars = calendar_list.get('items', [])
            
            return [
                {
                    'id': cal['id'],
                    'summary': cal.get('summary', 'Unnamed Calendar'),
                    'primary': cal.get('primary', False)
                }
                for cal in calendars
            ]
            
        except HttpError as e:
            raise Exception(f"Failed to list calendars: {str(e)}")
    
    def get_calendar_id(self, calendar_name: Optional[str] = None) -> str:
        """
        Get calendar ID by name, or return 'primary' if no name provided.
        
        Args:
            calendar_name: Name of the calendar to find
            
        Returns:
            Calendar ID string
            
        Raises:
            ValueError: If calendar name not found
        """
        if not calendar_name:
            return 'primary'
        
        calendars = self.list_calendars()
        
        for cal in calendars:
            if cal['summary'].lower() == calendar_name.lower():
                return cal['id']
        
        raise ValueError(
            f"Calendar '{calendar_name}' not found. Available calendars: "
            f"{', '.join(c['summary'] for c in calendars)}"
        )

