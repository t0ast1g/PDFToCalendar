# Quick Start Guide

Get up and running with PDF to Google Calendar in 5 minutes!

## Step 1: Install Dependencies (1 minute)

```bash
pip install -r requirements.txt
```

## Step 2: Get OpenAI API Key (2 minutes)

1. Visit https://platform.openai.com/api-keys
2. Create an account or sign in
3. Click "Create new secret key"
4. Copy the key that starts with `sk-`
5. Create a `.env` file in the project folder:
   ```bash
   # On Windows
   copy .env.example .env
   
   # On Mac/Linux
   cp .env.example .env
   ```
6. Edit `.env` and paste your key:
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   ```

## Step 3: Get Google Calendar Credentials (2 minutes)

1. Go to https://console.cloud.google.com/
2. Create a new project (or select existing)
3. Enable Google Calendar API:
   - Search for "Google Calendar API" in the search bar
   - Click it and press "Enable"
4. Create credentials:
   - Go to "Credentials" in the left menu
   - Click "Create Credentials" → "OAuth client ID"
   - Choose "Desktop app"
   - Download the JSON file
   - Rename it to `credentials.json`
   - Put it in your project folder (same folder as main.py)

## Step 4: Run the Application!

### Option A: Test with Sample Calendar

Generate a sample calendar PDF to test:
```bash
pip install reportlab
python create_sample_calendar.py
python main.py sample_academic_calendar.pdf --preview-only
```

### Option B: Use Your Own Calendar

```bash
python main.py your-calendar.pdf
```

The first time you run it:
- A browser window will open
- Sign in to your Google account
- Click "Allow" when asked for calendar permissions
- You're done! The app will remember you next time.

**Note:** All events will be created as all-day events (no specific times), perfect for academic calendars!

## Common Commands

**Preview events first:**
```bash
python main.py calendar.pdf --preview-only
```

**Specify the year:**
```bash
python main.py calendar.pdf --year 2024
```

**Add to a specific calendar:**
```bash
python main.py calendar.pdf --calendar "School Events"
```

**See all your calendars:**
```bash
python main.py --list-calendars
```

## That's It!

Your events should now be in Google Calendar. Check your calendar app to see them!

## Need Help?

- See [README.md](README.md) for full documentation
- Check the Troubleshooting section in README.md

