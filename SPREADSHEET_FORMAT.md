# Spreadsheet Calendar Format Guide

This application is optimized to handle academic calendars in spreadsheet/table format.

## Supported Format

Your PDF calendar can be organized like a spreadsheet with columns such as:

```
Term/Semester | Event Name           | Date(s)
------------- | -------------------- | ---------------
Fall 2024     | First Day of School  | September 5
Fall 2024     | Labor Day Holiday    | September 2
Fall 2024     | Fall Break          | October 14-18
Fall 2024     | Thanksgiving Break   | November 27-29
Spring 2025   | First Day of School  | January 8
Spring 2025   | Spring Break         | March 10-14
```

Or:

```
Event                      | Dates
-------------------------- | ---------------
First Day of School        | September 5, 2024
Labor Day - No School      | September 2, 2024
Fall Break                 | October 14-18, 2024
Parent-Teacher Conferences | November 12, 2024
Thanksgiving Break         | November 27-29, 2024
Winter Break              | December 23 - January 3
```

## How It Works

The AI parser intelligently:
- **Identifies columns** - Recognizes headers like "Event", "Date", "Term", etc.
- **Matches data** - Associates event names with their corresponding dates
- **Handles date ranges** - Understands formats like "Oct 14-18" or "March 10 to March 14"
- **Processes terms** - Can extract events across multiple terms/semesters

## All-Day Events

**IMPORTANT:** All events are automatically created as **all-day events** in Google Calendar.

This means:
- ✅ Events show at the top of the day (not at a specific time)
- ✅ Multi-day events span the entire range
- ✅ No time zones to worry about
- ✅ Perfect for academic calendars with holidays, breaks, and special days

Example in Google Calendar:
```
┌─────────────────────────────┐
│ Monday, September 2, 2024   │
├─────────────────────────────┤
│ 🎉 Labor Day - No School    │  ← All-day event
├─────────────────────────────┤
│ 9:00 AM  (other events)     │
│ 10:00 AM (with times)       │
└─────────────────────────────┘
```

## Date Format Examples

The parser understands various date formats:

| Input Format | Interpretation |
|-------------|----------------|
| `September 5` | Single day event |
| `Sept 5, 2024` | Single day with year |
| `9/5/2024` | Single day (month/day/year) |
| `October 14-18` | Multi-day range (Oct 14 to Oct 18) |
| `Nov 27-29` | Multi-day range |
| `December 23 - January 3` | Range spanning months |
| `3/10/24 to 3/14/24` | Range with full dates |

## Tips for Best Results

1. **Include the year** - If your PDF doesn't specify the year, use the `--year` flag:
   ```bash
   python main.py calendar.pdf --year 2024
   ```

2. **Clear headers** - The AI works best when your PDF has clear column headers

3. **Consistent formatting** - Try to keep date formats consistent throughout the PDF

4. **Preview first** - Use preview mode to check results before adding:
   ```bash
   python main.py calendar.pdf --preview-only
   ```

## Example Output

When processing a spreadsheet-format calendar:

```
📄 Step 1: Extracting text from PDF...
Processing PDF: school_calendar.pdf
Total pages: 1
Extracting page 1...
Successfully extracted 1247 characters

🤖 Step 2: Parsing events with AI...
Parsing events using AI...
Successfully parsed 12 events

📅 Found 12 events:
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
```

All these events will appear as **all-day events** in your Google Calendar!

## Troubleshooting

**Events are missing?**
- Check if the PDF has selectable text (not just an image)
- Make sure dates are clearly associated with event names
- Use `--preview-only` to see what was extracted

**Wrong dates?**
- Specify the year with `--year 2024`
- Check if date format is ambiguous (e.g., is "3/4" March 4 or April 3?)

**Events show at midnight instead of all-day?**
- This shouldn't happen! All events are forced to be all-day
- If you see this, please check that you're using the latest version

