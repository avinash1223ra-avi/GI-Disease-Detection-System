# How to Run GI Disease Detection System

## Quick Start (Easiest Method)

### Option 1: Double-Click to Run
1. Simply **double-click** `start_web.bat`
2. A command window will open
3. Wait for "Serving HTTP on..." message
4. Open your browser and go to: **http://localhost:8080**

### Option 2: Run from Command Prompt
1. Open **Command Prompt** (CMD)
2. Navigate to project folder:
   ```cmd
   cd path\to\gi-disease-detection
   ```
3. Run the batch file:
   ```cmd
   start_web.bat
   ```
4. Open browser: **http://localhost:8080**

### Option 3: Manual Command
1. Open **Command Prompt** (CMD)
2. Navigate to web folder:
   ```cmd
   cd path\to\gi-disease-detection\web
   ```
3. Start Python HTTP server:
   ```cmd
   python -m http.server 8080
   ```
4. Open browser: **http://localhost:8080**

## Login Credentials

### Admin Login
- Click the purple **"Admin"** button
- **Username**: `Avinash`
- **Password**: `Avinash@1223`

### Doctor Login (Demo)
- Click **"Login"** button
- **Email**: `doctor@gidiagnosis.com`
- **Password**: `doctor123`

### Create New Account
- Click **"Sign Up"** button
- Fill in your details
- Login with your new credentials

## Stopping the Server

### If running from batch file:
- Press `Ctrl + C` in the command window
- Type `Y` and press Enter
- Or simply close the command window

### If running manually:
- Press `Ctrl + C` in the command prompt
- Type `Y` and press Enter

## Requirements

- **Python 3.x** must be installed
- No additional packages needed (uses built-in Python HTTP server)
- Works on Windows, Mac, and Linux

## Troubleshooting

### "Python is not installed" error
- Install Python from: https://www.python.org/downloads/
- During installation, check "Add Python to PATH"
- Restart your computer after installation

### Port 8080 already in use
- Another application is using port 8080
- Change the port in `start_web.bat`:
  - Change `8080` to another port like `8081` or `3000`
  - Update the URL accordingly

### Browser shows "Connection refused"
- Make sure the server is running (check CMD window)
- Wait a few seconds after starting
- Try refreshing the browser (F5)

## Features

✅ Patient data upload with validation  
✅ AI disease detection simulation  
✅ Comprehensive report generation  
✅ Admin panel with user management  
✅ Dynamic reports and statistics  
✅ Profile management with photo upload  
✅ Password change functionality  
✅ Secure admin access  

## Project Structure

```
gi-disease-detection/
├── web/                    # Main web application
│   ├── index.html         # Main HTML file
│   ├── styles.css         # Styles
│   ├── script.js          # JavaScript
│   └── ...
├── start_web.bat          # Quick start script
└── HOW_TO_RUN.md         # This file
```

## Support

For issues or questions, check the console (F12 in browser) for error messages.

---

**Enjoy using the GI Disease Detection System!** 🏥
