"""
PDF to Google Calendar - Main Application
Extracts events from PDF academic calendars and adds them to Google Calendar.
"""
import argparse
import sys
from datetime import datetime
from pdf_extractor import PDFExtractor
from event_parser import EventParser
from calendar_manager import CalendarManager


def main():
    """Main application entry point."""
    parser = argparse.ArgumentParser(
        description='Extract events from PDF academic calendar and add to Google Calendar',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Process a PDF calendar
  python main.py calendar.pdf
  
  # Process with specific year
  python main.py calendar.pdf --year 2024
  
  # Add to specific calendar
  python main.py calendar.pdf --calendar "School Events"
  
  # Preview events without adding to calendar
  python main.py calendar.pdf --preview-only
  
  # Show available calendars
  python main.py --list-calendars
        """
    )
    
    parser.add_argument(
        'pdf_file',
        nargs='?',
        help='Path to the PDF calendar file'
    )
    
    parser.add_argument(
        '--year',
        type=int,
        help='Year for the calendar (helps with date ambiguity)'
    )
    
    parser.add_argument(
        '--calendar',
        help='Name of Google Calendar to add events to (default: primary calendar)'
    )
    
    parser.add_argument(
        '--preview-only',
        action='store_true',
        help='Preview extracted events without adding to calendar'
    )
    
    parser.add_argument(
        '--list-calendars',
        action='store_true',
        help='List all available Google Calendars and exit'
    )
    
    parser.add_argument(
        '--output-json',
        help='Save extracted events to JSON file'
    )
    
    args = parser.parse_args()
    
    try:
        # Handle list calendars request
        if args.list_calendars:
            list_calendars()
            return
        
        # Validate PDF file argument
        if not args.pdf_file:
            parser.print_help()
            print("\nError: PDF file required (or use --list-calendars)")
            sys.exit(1)
        
        # Run the main workflow
        process_calendar(
            pdf_file=args.pdf_file,
            year=args.year,
            calendar_name=args.calendar,
            preview_only=args.preview_only,
            output_json=args.output_json
        )
        
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {str(e)}", file=sys.stderr)
        sys.exit(1)


def process_calendar(
    pdf_file: str,
    year: int = None,
    calendar_name: str = None,
    preview_only: bool = False,
    output_json: str = None
):
    """
    Main workflow to process PDF calendar.
    
    Args:
        pdf_file: Path to PDF file
        year: Optional year for calendar
        calendar_name: Optional calendar name
        preview_only: If True, only preview events without adding
        output_json: Optional path to save events as JSON
    """
    print("=" * 70)
    print("PDF to Google Calendar")
    print("=" * 70)
    
    # Step 1: Extract text from PDF
    print("\n📄 Step 1: Extracting text from PDF...")
    extractor = PDFExtractor(pdf_file)
    text = extractor.extract_text()
    
    # Step 2: Parse events using AI
    print("\n🤖 Step 2: Parsing events with AI...")
    parser = EventParser()
    events = parser.parse_events(text, year=year)
    
    if not events:
        print("\n⚠️  No events found in the PDF.")
        return
    
    # Display found events
    print(f"\n📅 Found {len(events)} events:")
    print("-" * 70)
    for i, event in enumerate(events, 1):
        start = event['start_date']
        end = event['end_date']
        date_str = start if start == end else f"{start} to {end}"
        print(f"{i:2d}. {event['summary']}")
        print(f"    Date: {date_str}")
        if event.get('description'):
            print(f"    Note: {event['description']}")
    print("-" * 70)
    
    # Save to JSON if requested
    if output_json:
        import json
        with open(output_json, 'w') as f:
            json.dump({'events': events}, f, indent=2)
        print(f"\n💾 Events saved to {output_json}")
    
    # Preview only mode
    if preview_only:
        print("\n✓ Preview mode - not adding to calendar")
        return
    
    # Step 3: Add to Google Calendar
    print("\n📆 Step 3: Adding events to Google Calendar...")
    calendar_manager = CalendarManager()
    
    # Get calendar ID
    calendar_id = calendar_manager.get_calendar_id(calendar_name)
    if calendar_name:
        print(f"Using calendar: {calendar_name}")
    else:
        print("Using primary calendar")
    
    # Add events
    results = calendar_manager.create_events_batch(events, calendar_id)
    
    # Display results
    print("\n" + "=" * 70)
    print("RESULTS")
    print("=" * 70)
    print(f"✓ Successfully added: {results['success']} events")
    if results['failed'] > 0:
        print(f"✗ Failed: {results['failed']} events")
        if results['errors']:
            print("\nErrors:")
            for error in results['errors']:
                print(f"  {error}")
    
    print("\n✨ Done! Check your Google Calendar.")


def list_calendars():
    """List all available Google Calendars."""
    print("=" * 70)
    print("Available Google Calendars")
    print("=" * 70)
    
    calendar_manager = CalendarManager()
    calendars = calendar_manager.list_calendars()
    
    if not calendars:
        print("No calendars found.")
        return
    
    print(f"\nFound {len(calendars)} calendar(s):\n")
    for i, cal in enumerate(calendars, 1):
        primary = " (PRIMARY)" if cal.get('primary') else ""
        print(f"{i}. {cal['summary']}{primary}")
        print(f"   ID: {cal['id']}")
    
    print("\nTo use a specific calendar, use the --calendar option with the calendar name.")


if __name__ == '__main__':
    main()

