# 🎬 YouTube Bulk Unsubscriber

<div align="center">

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![YouTube API](https://img.shields.io/badge/YouTube%20API-v3-red.svg)

**A simple desktop tool that allows you to bulk-unsubscribe from YouTube channels using your own Google account.**

Built with Python, Tkinter, YouTube API v3, and OAuth 2.0 authentication.

</div>

---

## 📖 Overview

This tool fetches all your subscriptions, categorizes them, displays thumbnails, allows search/filtering, and lets you unsubscribe from multiple channels at once.

## ✨ Features

- ✅ **Google OAuth 2.0 Login** (secure, local only)
- 📺 **Fetch all YouTube channel subscriptions**
- 🖼️ **Thumbnail preview**
- 📁 **Category-based filtering**
- 🔍 **Search bar** (title + description)
- ☑️ **Select All / Unselect All**
- 🗑️ **Bulk Unsubscribe**
- 🎨 **Smooth scrolling UI**

---

## ⚠️ Security Notice

> [!WARNING]
> This app requires a `client_secret.json` file generated from your own Google Cloud Console.
>
> **Do NOT share, upload, commit, or expose your `client_secret.json`.**
> 
> It contains sensitive OAuth credentials.

---

## 🚀 How to Use This Tool (Step-by-Step)

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/SarshijKarn/YouTube-Bulk-Unsubscriber-Python-Tkinter-GUI-.git
cd YouTube-Bulk-Unsubscriber-Python-Tkinter-GUI--main
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

**Tkinter Note:**
- Tkinter is built into Python on Windows/macOS
- Linux users may need to install it:

```bash
sudo apt install python3-tk
```

### 3️⃣ Create Your Google Cloud Project

> [!IMPORTANT]
> You **must** generate your own OAuth credentials.
> This tool cannot and will not run without them.

#### Steps:

1. **Go to Google Cloud Console**
   
   [https://console.cloud.google.com/](https://console.cloud.google.com/)

2. **Create a new project**
   
   Example name: `YouTubeBulkUnsubscriber`

3. **Enable YouTube Data API v3**
   
   Navigate to:
   ```
   APIs & Services → Library → Search "YouTube Data API v3" → Enable
   ```

4. **Create OAuth 2.0 Credentials**
   
   Navigate to:
   ```
   APIs & Services → Credentials → Create Credentials → OAuth Client ID
   ```
   
   Configure:
   - **Application type:** `Desktop App`
   - **Name:** Any name (e.g., `YouTube Unsubscriber`)

5. **Download the JSON file**
   
   Click the download button (⬇️) next to your newly created OAuth client

6. **Rename and place the file**
   
   - Rename it to: `client_secret.json`
   - Place it in the same folder as `update_unsub.py`

   ```
   YouTube-Bulk-Unsubscriber-Python-Tkinter-GUI--main/
   ├── update_unsub.py
   ├── client_secret.json  ← Place here
   └── requirements.txt
   ```

### 4️⃣ Run the App

```bash
python update_unsub.py
```

A browser window will open asking you to authorize access to YouTube.

**First-time setup:**
1. Sign in with your Google account
2. Click "Allow" to grant permissions
3. The app will save a token locally for future use

---

## 📂 Folder Structure

```
YouTube-Bulk-Unsubscriber-Python-Tkinter-GUI--main/
│
├── update_unsub.py          # Main application script
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── client_secret.json      # ⚠️ NOT INCLUDED — user must add this
└── token.pickle            # Auto-generated after first login
```

---

## 🖥️ System Requirements

### Supported Platforms

| Platform | Status |
|----------|--------|
| ✅ Windows | Fully Supported |
| ✅ macOS | Fully Supported |
| ✅ Linux | Fully Supported |

### Requirements

- **Python:** 3.7 or higher
- **Internet connection:** Required for API calls
- **Google Account:** With YouTube subscriptions

---

## 📦 Dependencies

The following Python packages are required:

```
google-auth
google-auth-oauthlib
google-auth-httplib2
google-api-python-client
Pillow
requests
```

All dependencies are listed in `requirements.txt`.

---

## 🎮 Usage Guide

### Application Workflow

1. **Launch the app**
   ```bash
   python update_unsub.py
   ```

2. **Authenticate**
   - Browser opens automatically
   - Sign in with your Google account
   - Grant YouTube Data API permissions

3. **Browse subscriptions**
   - View all your subscribed channels
   - See thumbnails and channel info
   - Use search to filter channels

4. **Select channels**
   - Click checkboxes to select individual channels
   - Use "Select All" for bulk selection
   - Use filters to narrow down choices

5. **Unsubscribe**
   - Click "Bulk Unsubscribe" button
   - Confirm your action
   - Wait for the operation to complete

### Tips & Tricks

- 💡 Use the search bar to quickly find specific channels
- 💡 Category filters help organize large subscription lists
- 💡 The app saves your login token for future sessions
- 💡 You can interrupt bulk operations with Ctrl+C

---

## 🔐 Privacy & Security

### What Data is Collected?

**None.** This application:
- Runs entirely on your local machine
- Does not send data to any external servers (except Google's official APIs)
- Does not collect, store, or transmit your personal information
- Only accesses YouTube data you explicitly authorize

### OAuth Token Storage

- Your OAuth token is stored locally in `token.pickle`
- This file allows the app to access your YouTube data without re-authentication
- **Keep this file secure** and never share it
- Delete `token.pickle` to revoke access

### Recommended .gitignore

If you're version-controlling this project, add these to `.gitignore`:

```gitignore
# OAuth credentials (NEVER commit these)
client_secret.json
token.pickle
*.json

# Python
__pycache__/
*.pyc
*.pyo
*.egg-info/
```

---

## 🛠️ Troubleshooting

### "ModuleNotFoundError: No module named 'tkinter'"

**Solution (Linux):**
```bash
sudo apt install python3-tk
```

### "FileNotFoundError: client_secret.json"

**Solution:**
- Make sure you've created OAuth credentials in Google Cloud Console
- Download the JSON file and rename it to `client_secret.json`
- Place it in the same directory as `update_unsub.py`

### "Invalid client_secret.json"

**Solution:**
- Ensure you created **Desktop App** credentials (not Web App)
- Re-download the file from Google Cloud Console
- Make sure the file is not corrupted

### "Access blocked: This app's request is invalid"

**Solution:**
- Your OAuth consent screen might need configuration
- Go to Google Cloud Console → OAuth Consent Screen
- Add your email as a test user
- Make sure YouTube Data API v3 is enabled

### App crashes or freezes

**Solution:**
- Check your internet connection
- Verify YouTube API quota hasn't been exceeded
- Try restarting the application
- Delete `token.pickle` and re-authenticate

---

## 📊 API Quota Limits

YouTube Data API v3 has daily quota limits:

- **Default quota:** 10,000 units per day
- **Listing subscriptions:** ~1 unit per request
- **Unsubscribe action:** ~50 units per channel

**Estimated capacity:** ~200 unsubscribes per day with default quota.

If you need more, you can request a quota increase in Google Cloud Console.

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. 🐛 Report bugs
2. 💡 Suggest new features
3. 🔧 Submit pull requests
4. 📖 Improve documentation

### Development Setup

```bash
# Clone the repo
git clone https://github.com/SarshijKarn/YouTube-Bulk-Unsubscriber-Python-Tkinter-GUI-.git

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python update_unsub.py
```

---

## 🙏 Acknowledgments

- **Google** for YouTube Data API v3
- **Python Community** for amazing libraries
- **Tkinter** for the GUI framework

---

<div align="center">

### Created with ❤️ by Sarshij Karn

[![Website](https://img.shields.io/badge/Website-sarshijkarn.com.np-8a2be2?style=for-the-badge&logo=google-chrome&logoColor=white)](https://sarshijkarn.com.np)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/sarshij-karn-1a7766236/)

</div>

---
