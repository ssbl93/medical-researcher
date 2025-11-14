# Google Sheets Setup Guide

## Overview
The Google Sheets integration allows you to export query results and KOL lists directly to your Google Sheet.

## Step-by-Step Setup

### Step 1: Create a Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click "Select a project" → "New Project"
3. Enter a project name (e.g., "Medical Research Assistant")
4. Click "Create"

### Step 2: Enable Required APIs

1. In your Google Cloud project, go to **APIs & Services** → **Library**
2. Search for and enable:
   - **Google Sheets API**
   - **Google Drive API**

### Step 3: Create Service Account Credentials

1. Go to **APIs & Services** → **Credentials**
2. Click **+ CREATE CREDENTIALS** → **Service Account**
3. Fill in:
   - **Service account name**: `medical-research-assistant` (or any name)
   - **Service account ID**: (auto-generated)
   - **Description**: (optional)
4. Click **CREATE AND CONTINUE**
5. Skip the optional steps (Grant access, etc.) and click **DONE**

### Step 4: Create and Download JSON Key

1. In the **Credentials** page, find your service account
2. Click on the service account email
3. Go to the **Keys** tab
4. Click **ADD KEY** → **Create new key**
5. Select **JSON** format
6. Click **CREATE** (this downloads the JSON file)

### Step 5: Save the Credentials File

1. Create the credentials directory:
   ```bash
   mkdir -p backend/credentials
   ```

2. Move the downloaded JSON file to:
   ```
   backend/credentials/google_sheets_credentials.json
   ```

   **Important**: The filename must match exactly what's in your `.env` file!

### Step 6: Share Your Google Sheet

1. Open your Google Sheet: https://docs.google.com/spreadsheets/d/17_yY2YNnv8yxLLom-CiAwDDJAYC1X0D2sFT00f-iios/edit
2. Click the **Share** button (top right)
3. Get the service account email from the JSON file:
   ```bash
   cat backend/credentials/google_sheets_credentials.json | grep "client_email"
   ```
   It will look like: `medical-research-assistant@your-project.iam.gserviceaccount.com`
4. Paste the service account email in the "Add people" field
5. Give it **Editor** permissions
6. Click **Send** (you can uncheck "Notify people")

### Step 7: Update Your .env File

Your `.env` file should already have:
```bash
GOOGLE_SHEETS_CREDENTIALS_PATH=./credentials/google_sheets_credentials.json
GOOGLE_SHEETS_SPREADSHEET_ID=17_yY2YNnv8yxLLom-CiAwDDJAYC1X0D2sFT00f-iios
```

**Verify the path is correct:**
- The path is relative to the `backend/` directory
- Make sure the JSON file exists at that location

## Quick Setup Script

Run this to verify your setup:

```bash
cd backend

# Check if credentials file exists
if [ -f "credentials/google_sheets_credentials.json" ]; then
    echo "✅ Credentials file found"
    
    # Extract service account email
    EMAIL=$(grep -o '"client_email": "[^"]*' credentials/google_sheets_credentials.json | cut -d'"' -f4)
    echo "📧 Service Account Email: $EMAIL"
    echo ""
    echo "⚠️  Make sure to share your Google Sheet with this email!"
else
    echo "❌ Credentials file not found"
    echo "   Expected location: credentials/google_sheets_credentials.json"
fi

# Check .env configuration
if grep -q "GOOGLE_SHEETS_CREDENTIALS_PATH" .env; then
    echo "✅ .env file configured"
else
    echo "❌ .env file not configured"
fi
```

## Testing the Integration

Once set up, you can test it:

1. Start your backend server
2. Make a query through the API or frontend
3. Click "Export to Google Sheets" in the frontend
4. Check your Google Sheet - you should see the results!

## Troubleshooting

### Error: "File not found"
- Check that `credentials/google_sheets_credentials.json` exists
- Verify the path in `.env` is correct (relative to `backend/` directory)

### Error: "Permission denied" or "The caller does not have permission"
- Make sure you shared the Google Sheet with the service account email
- Verify the service account has **Editor** permissions (not just Viewer)

### Error: "API not enabled"
- Go to Google Cloud Console → APIs & Services
- Make sure **Google Sheets API** and **Google Drive API** are enabled

### Error: "Invalid credentials"
- Re-download the JSON key file
- Make sure the JSON file is not corrupted
- Verify the service account still exists in Google Cloud Console

## Security Notes

⚠️ **Important**: 
- Never commit the `credentials/google_sheets_credentials.json` file to git
- It's already in `.gitignore` for safety
- Keep your credentials file secure and private
- If you accidentally commit it, rotate the key immediately

## Alternative: Using OAuth (For Personal Use)

If you prefer OAuth instead of service account:

1. Create OAuth 2.0 credentials in Google Cloud Console
2. Download the client secret JSON
3. Update the code to use OAuth flow
4. This requires user authentication each time

Service account is recommended for automated/background use.

