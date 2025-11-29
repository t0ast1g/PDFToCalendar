# PDF to Google Calendar

Automatically extract events from PDF academic calendars and add them to Google Calendar using AI.

## Features

- 📄 **PDF Text Extraction** - Extracts text from any PDF calendar
- 🤖 **AI-Powered Parsing** - Uses OpenAI GPT to intelligently identify events, dates, and details
- 📊 **Spreadsheet Format Support** - Optimized for calendars in table/spreadsheet format
- 📅 **Google Calendar Integration** - Automatically adds events to your Google Calendar
- ⏰ **All-Day Events** - All events are created as all-day events (no specific times)
- 🎯 **Smart Date Handling** - Properly handles single-day events and multi-day ranges
- 📋 **Preview Mode** - Review events before adding them to your calendar
- 💾 **JSON Export** - Save extracted events as JSON for further processing

## Prerequisites

- Python 3.8 or higher
- OpenAI API account (for AI parsing)
- Google Cloud account (for Calendar API access)

## Installation

### 1. Clone or Download This Repository

```bash
git clone <your-repo-url>
cd PDFToCalendar
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up OpenAI API

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in
3. Navigate to API keys section
4. Create a new API key
5. Copy the `.env.example` file to `.env`:
   ```bash
   cp .env.example .env
   ```
6. Edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-api-key-here
   ```

### 4. Set Up Google Calendar API

#### A. Create a Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Navigate to **APIs & Services** > **Library**
4. Search for "Google Calendar API"
5. Click on it and press **Enable**

#### B. Create OAuth Credentials

1. Go to **APIs & Services** > **Credentials**
2. Click **Create Credentials** > **OAuth client ID**
3. If prompted, configure the OAuth consent screen:
   - Choose **External** user type
   - Fill in app name (e.g., "PDF to Calendar")
   - Add your email as developer contact
   - Skip optional scopes
   - Add yourself as a test user
4. Back in **Create OAuth client ID**:
   - Choose **Desktop app** as application type
   - Name it (e.g., "PDF Calendar Desktop")
   - Click **Create**
5. Download the credentials JSON file
6. Rename it to `credentials.json` and place it in the project root directory

## Usage

### Basic Usage

Extract events from a PDF and add to your primary calendar:

```bash
python main.py path/to/calendar.pdf
```

### With Specific Year

If the PDF doesn't include the year, you can specify it:

```bash
python main.py calendar.pdf --year 2024
```

### Preview Events Without Adding

Preview what events will be extracted:

```bash
python main.py calendar.pdf --preview-only
```

### Add to Specific Calendar

Add events to a specific Google Calendar:

```bash
python main.py calendar.pdf --calendar "School Events"
```

### List Available Calendars

See all your Google Calendars:

```bash
python main.py --list-calendars
```

### Save Events as JSON

Export extracted events to a JSON file:

```bash
python main.py calendar.pdf --output-json events.json
```

### Combined Options

```bash
python main.py calendar.pdf --year 2025 --calendar "Academic" --output-json events.json
```

## First Time Authentication

The first time you run the application, it will:
1. Open your web browser
2. Ask you to log in to your Google account
3. Request permission to access Google Calendar
4. Save the authentication token locally (`token.json`)

After this, you won't need to authenticate again unless the token expires.

## How It Works

1. **PDF Extraction**: Uses `pdfplumber` to extract all text from the PDF (including spreadsheet/table formats)
2. **AI Parsing**: Sends the text to OpenAI GPT with instructions to identify:
   - Event names/titles from spreadsheet columns
   - Start and end dates (handling various date formats)
   - Event descriptions
   - Multi-day vs single-day events
3. **Calendar Creation**: Uses Google Calendar API to create **all-day events** with proper formatting

**Note:** All events are created as all-day events (no specific times), which is perfect for academic calendars with holidays, breaks, and important dates.

See [SPREADSHEET_FORMAT.md](SPREADSHEET_FORMAT.md) for details on the optimal calendar format.

## Example Output

```
======================================================================
PDF to Google Calendar
======================================================================

📄 Step 1: Extracting text from PDF...
Processing PDF: calendar.pdf
Total pages: 2
Extracting page 1...
Extracting page 2...
Successfully extracted 3421 characters

🤖 Step 2: Parsing events with AI...
Parsing events using AI...
Successfully parsed 15 events

📅 Found 15 events:
----------------------------------------------------------------------
 1. First Day of School
    Date: 2024-09-05
 2. Labor Day - No School
    Date: 2024-09-02
 3. Fall Break
    Date: 2024-10-14 to 2024-10-18
 4. Thanksgiving Break
    Date: 2024-11-27 to 2024-11-29
...
----------------------------------------------------------------------

📆 Step 3: Adding events to Google Calendar...
Using primary calendar

Adding 15 events to Google Calendar...
✓ [1/15] Added: First Day of School
✓ [2/15] Added: Labor Day - No School
✓ [3/15] Added: Fall Break
...

======================================================================
RESULTS
======================================================================
✓ Successfully added: 15 events

✨ Done! Check your Google Calendar.
```

## Troubleshooting

### "No module named 'google'"

Install the required packages:
```bash
pip install -r requirements.txt
```

### "OPENAI_API_KEY not set"

Make sure you've created a `.env` file with your OpenAI API key:
```
OPENAI_API_KEY=sk-your-key-here
```

### "Credentials file not found: credentials.json"

Download your OAuth credentials from Google Cloud Console and save as `credentials.json` in the project directory.

### "No text could be extracted from the PDF"

The PDF might be image-based. Try using a PDF with selectable text, or use OCR preprocessing.

### Events Have Wrong Dates

Use the `--year` flag to help the AI understand which year the calendar is for:
```bash
python main.py calendar.pdf --year 2024
```

## Project Structure

```
PDFToCalendar/
├── main.py                 # Main application entry point
├── pdf_extractor.py        # PDF text extraction module
├── event_parser.py         # AI-powered event parsing module
├── calendar_manager.py     # Google Calendar integration module
├── config.py              # Configuration management
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore           # Git ignore rules
├── README.md            # This file
├── credentials.json     # Google OAuth credentials (you provide)
└── token.json          # Google auth token (auto-generated)
```

## API Usage & Costs

### OpenAI API

This application uses OpenAI's API which incurs costs based on tokens processed:
- **Model**: gpt-4o-mini (default, cost-effective)
- **Typical cost**: ~$0.01-0.05 per calendar PDF
- You can change the model in `.env`:
  ```
  OPENAI_MODEL=gpt-4o
  ```

### Google Calendar API

The Google Calendar API is free for normal usage under their quota limits.

## Security & Privacy

- **API Keys**: Keep your `.env` file and `credentials.json` private
- **Authentication**: `token.json` contains your Google Calendar access token
- **Git**: The `.gitignore` file prevents sensitive files from being committed
- **Data**: PDF text is sent to OpenAI for processing; review their [privacy policy](https://openai.com/privacy/)

## Use as a Module

You can also use this application as a Python module in other projects:

```python
from pdf_extractor import PDFExtractor
from event_parser import EventParser
from calendar_manager import CalendarManager

# Extract text
extractor = PDFExtractor("calendar.pdf")
text = extractor.extract_text()

# Parse events
parser = EventParser()
events = parser.parse_events(text, year=2024)

# Add to calendar
manager = CalendarManager()
results = manager.create_events_batch(events)
```

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## License

MIT License - feel free to use this in your own projects!

## Support

If you encounter any issues:
1. Check the Troubleshooting section
2. Review the [Google Calendar API documentation](https://developers.google.com/calendar)
3. Review the [OpenAI API documentation](https://platform.openai.com/docs)

## Acknowledgments

- **pdfplumber** - PDF text extraction
- **OpenAI** - AI-powered event parsing
- **Google Calendar API** - Calendar integration

