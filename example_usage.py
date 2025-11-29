"""
Example Usage of PDF to Calendar as a Python Module

This demonstrates how to use the PDF to Calendar components
programmatically in your own Python scripts.
"""

from pdf_extractor import PDFExtractor
from event_parser import EventParser
from calendar_manager import CalendarManager
import json


def example_basic_usage():
    """Basic example: Extract events from PDF and add to calendar."""
    print("Example 1: Basic Usage\n" + "=" * 50)
    
    # Step 1: Extract text from PDF
    pdf_path = "path/to/your/calendar.pdf"
    extractor = PDFExtractor(pdf_path)
    text = extractor.extract_text()
    print(f"Extracted {len(text)} characters from PDF\n")
    
    # Step 2: Parse events using AI
    parser = EventParser()
    events = parser.parse_events(text, year=2024)
    print(f"Found {len(events)} events\n")
    
    # Step 3: Add to Google Calendar
    calendar = CalendarManager()
    results = calendar.create_events_batch(events)
    
    print(f"\nSuccess: {results['success']}")
    print(f"Failed: {results['failed']}")


def example_preview_events():
    """Example: Extract and preview events without adding to calendar."""
    print("\nExample 2: Preview Events Only\n" + "=" * 50)
    
    pdf_path = "path/to/your/calendar.pdf"
    
    # Extract and parse
    extractor = PDFExtractor(pdf_path)
    text = extractor.extract_text()
    
    parser = EventParser()
    events = parser.parse_events(text, year=2024)
    
    # Display events
    for i, event in enumerate(events, 1):
        print(f"\n{i}. {event['summary']}")
        print(f"   {event['start_date']} to {event['end_date']}")
        if event.get('description'):
            print(f"   {event['description']}")


def example_save_to_json():
    """Example: Extract events and save to JSON file."""
    print("\nExample 3: Save to JSON\n" + "=" * 50)
    
    pdf_path = "path/to/your/calendar.pdf"
    
    # Extract and parse
    extractor = PDFExtractor(pdf_path)
    text = extractor.extract_text()
    
    parser = EventParser()
    events = parser.parse_events(text, year=2024)
    
    # Save to JSON
    output = {
        'calendar_source': pdf_path,
        'total_events': len(events),
        'events': events
    }
    
    with open('calendar_events.json', 'w') as f:
        json.dump(output, f, indent=2)
    
    print(f"Saved {len(events)} events to calendar_events.json")


def example_specific_calendar():
    """Example: Add events to a specific Google Calendar."""
    print("\nExample 4: Add to Specific Calendar\n" + "=" * 50)
    
    pdf_path = "path/to/your/calendar.pdf"
    
    # Extract and parse
    extractor = PDFExtractor(pdf_path)
    text = extractor.extract_text()
    
    parser = EventParser()
    events = parser.parse_events(text, year=2024)
    
    # Add to specific calendar
    calendar = CalendarManager()
    
    # List available calendars
    calendars = calendar.list_calendars()
    print("Available calendars:")
    for cal in calendars:
        print(f"  - {cal['summary']}")
    
    # Get specific calendar ID
    calendar_id = calendar.get_calendar_id("School Events")
    
    # Add events
    results = calendar.create_events_batch(events, calendar_id)
    print(f"\nAdded {results['success']} events to 'School Events' calendar")


def example_custom_processing():
    """Example: Extract events and do custom processing."""
    print("\nExample 5: Custom Processing\n" + "=" * 50)
    
    pdf_path = "path/to/your/calendar.pdf"
    
    # Extract and parse
    extractor = PDFExtractor(pdf_path)
    text = extractor.extract_text()
    
    parser = EventParser()
    all_events = parser.parse_events(text, year=2024)
    
    # Filter only holidays (as an example)
    holidays = [
        event for event in all_events
        if 'holiday' in event['summary'].lower() or 
           'break' in event['summary'].lower() or
           'no school' in event['summary'].lower()
    ]
    
    print(f"Found {len(holidays)} holidays out of {len(all_events)} total events")
    
    # Add only holidays to calendar
    calendar = CalendarManager()
    results = calendar.create_events_batch(holidays)
    
    print(f"Added {results['success']} holidays to calendar")


def example_error_handling():
    """Example: Proper error handling."""
    print("\nExample 6: Error Handling\n" + "=" * 50)
    
    try:
        pdf_path = "path/to/your/calendar.pdf"
        
        # Extract
        extractor = PDFExtractor(pdf_path)
        text = extractor.extract_text()
        
        # Parse
        parser = EventParser()
        events = parser.parse_events(text, year=2024)
        
        if not events:
            print("Warning: No events found in PDF")
            return
        
        # Add to calendar
        calendar = CalendarManager()
        results = calendar.create_events_batch(events)
        
        if results['failed'] > 0:
            print(f"Warning: {results['failed']} events failed to add")
            for error in results['errors']:
                print(f"  - {error}")
        
        print(f"\nSuccessfully added {results['success']} events")
        
    except FileNotFoundError as e:
        print(f"Error: PDF file not found - {e}")
    except ValueError as e:
        print(f"Error: Configuration issue - {e}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == '__main__':
    print("PDF to Calendar - Example Usage\n")
    print("NOTE: Replace 'path/to/your/calendar.pdf' with your actual PDF path")
    print("=" * 70 + "\n")
    
    # Uncomment the example you want to run:
    
    # example_basic_usage()
    # example_preview_events()
    # example_save_to_json()
    # example_specific_calendar()
    # example_custom_processing()
    # example_error_handling()
    
    print("\nUncomment an example in the code to run it!")

