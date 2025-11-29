"""
Event Parser Module
Uses AI to intelligently parse calendar events from extracted PDF text.
"""
import json
import os
from typing import List, Dict, Optional
from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()


class EventParser:
    """Uses OpenAI to parse calendar events from text."""
    
    def __init__(self, api_key: Optional[str] = None, model: Optional[str] = None):
        """
        Initialize the event parser.
        
        Args:
            api_key: OpenAI API key (defaults to OPENAI_API_KEY env var)
            model: OpenAI model to use (defaults to OPENAI_MODEL env var or gpt-4o-mini)
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        
        if not self.api_key:
            raise ValueError(
                "OpenAI API key required. Set OPENAI_API_KEY environment variable "
                "or pass api_key parameter."
            )
        
        self.client = OpenAI(api_key=self.api_key)
    
    def parse_events(self, text: str, year: Optional[int] = None) -> List[Dict]:
        """
        Parse calendar events from text using AI.
        
        Args:
            text: Extracted text from PDF containing calendar information
            year: Optional year to use for events (helps with ambiguity)
            
        Returns:
            List of event dictionaries with keys:
                - summary: Event name/title
                - start_date: Start date (YYYY-MM-DD format)
                - end_date: End date (YYYY-MM-DD format, same as start for single-day events)
                - description: Additional details about the event
                - all_day: Boolean indicating if it's an all-day event
        """
        print("Parsing events using AI...")
        
        year_hint = f"\nThe calendar is for the year {year}." if year else ""
        
        system_prompt = """You are an expert at parsing academic calendar information.
Your task is to extract all calendar events (holidays, breaks, important dates, etc.) 
from the provided text and format them as structured JSON data.

IMPORTANT: The calendar may be in spreadsheet/table format with columns like:
- Term/Semester
- Event Name
- Event Date(s)
- Dates header

Extract each event carefully, matching event names with their corresponding dates.

For each event, determine:
- The event name/summary
- Start date and end date (in YYYY-MM-DD format)
- Any additional description or notes

ALL EVENTS MUST BE ALL-DAY EVENTS (set "all_day": true for every event).
Academic calendar events are always all-day events with no specific times.

Be smart about date ranges. For example:
- "Spring Break: March 10-14" or "March 10-14" should create ONE event from March 10 to March 14
- "Thanksgiving Break: Nov 27-29" should be ONE event spanning those dates
- "First Day of School: September 5" is a single-day event (start_date equals end_date)
- If only one date is given, use that same date for both start_date and end_date

Return ONLY valid JSON in this exact format:
{
  "events": [
    {
      "summary": "Event Name",
      "start_date": "YYYY-MM-DD",
      "end_date": "YYYY-MM-DD",
      "description": "Additional details",
      "all_day": true
    }
  ]
}

If you cannot determine the year from context, use the current year or make a reasonable inference.
Remember: EVERY event must have "all_day": true."""

        user_prompt = f"""Parse all calendar events from this academic calendar text:{year_hint}

{text}

Remember to return ONLY valid JSON with the events array."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.1,  # Lower temperature for more consistent parsing
                response_format={"type": "json_object"}  # Ensure JSON response
            )
            
            result_text = response.content if hasattr(response, 'content') else response.choices[0].message.content
            result = json.loads(result_text)
            
            events = result.get("events", [])
            print(f"Successfully parsed {len(events)} events")
            
            # Validate events
            validated_events = []
            for event in events:
                if self._validate_event(event):
                    validated_events.append(event)
                else:
                    print(f"Warning: Skipping invalid event: {event}")
            
            return validated_events
            
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse AI response as JSON: {str(e)}")
        except Exception as e:
            raise Exception(f"Failed to parse events with AI: {str(e)}")
    
    def _validate_event(self, event: Dict) -> bool:
        """
        Validate that an event has required fields.
        
        Args:
            event: Event dictionary to validate
            
        Returns:
            True if valid, False otherwise
        """
        required_fields = ["summary", "start_date", "end_date"]
        
        for field in required_fields:
            if field not in event:
                return False
            if not event[field]:
                return False
        
        # Validate date format (basic check)
        try:
            start = event["start_date"]
            end = event["end_date"]
            
            # Check format YYYY-MM-DD
            if len(start) != 10 or len(end) != 10:
                return False
            if start[4] != "-" or start[7] != "-":
                return False
            if end[4] != "-" or end[7] != "-":
                return False
            
            # Ensure all_day is set to True
            if "all_day" not in event:
                event["all_day"] = True
            elif event["all_day"] != True:
                event["all_day"] = True  # Force all-day events
                
        except (TypeError, IndexError):
            return False
        
        return True

