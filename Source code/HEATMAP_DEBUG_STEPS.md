# Heatmap Debugging Steps

## Quick Test

I've added extensive debugging and a test button. Follow these steps:

### Step 1: Refresh the Browser
- Hard refresh: `Ctrl + Shift + R` (Windows) or `Cmd + Shift + R` (Mac)

### Step 2: Test the Modal First
1. Go to the Detection page
2. You should see a **purple "Test Modal" button**
3. Click it - this will open the modal with a red test image
4. If this works, the modal rendering is fine
5. If this doesn't work, there's a CSS/React issue

### Step 3: Check Browser Console
Open browser console (F12) and look for:

**When clicking "Test Modal":**
- Should see: "Testing modal with dummy image"
- Modal should appear with red square saying "TEST"

**When clicking "View Heatmap":**
- Should see: "=== HEATMAP DEBUG START ==="
- Should see: "Prediction ID: X"
- Should see: "Requesting URL: /detection/heatmap/X"
- Should see: "Full URL: http://localhost:5000/api/detection/heatmap/X"

### Step 4: Check for Errors

**Common errors and solutions:**

1. **"Network Error" or "ERR_CONNECTION_REFUSED"**
   - Backend is not running
   - Solution: Run `python backend/app_demo.py`

2. **"404 Not Found"**
   - Endpoint not registered
   - Solution: Restart backend server

3. **"401 Unauthorized"**
   - JWT token expired
   - Solution: Log out and log back in

4. **"Heatmap not found"**
   - No explanation record in database
   - Solution: Run analysis again

5. **Modal doesn't appear but no errors**
   - State not updating
   - Check console for "State updated, selectedHeatmap should now be:"

### Step 5: Backend Logs

Check the backend terminal for:
```
[DEMO] Generating heatmap for prediction_id: X
[DEMO] Generating new heatmap at: demo_reports/heatmap_X.jpg
[DEMO] Heatmap generated successfully
```

### Step 6: Verify File Creation

Check if heatmap file was created:
```bash
dir backend\demo_reports
```

Should see files like: `heatmap_1.jpg`, `heatmap_2.jpg`, etc.

## What Each Debug Log Means

### Frontend Console Logs:

```
=== HEATMAP DEBUG START ===
Prediction ID: 1                          <- Which prediction
Requesting URL: /detection/heatmap/1      <- Relative URL
Full URL: http://localhost:5000/api/...   <- Full URL being called
Response received: {...}                   <- Got response
Blob size: 123456                         <- Image size in bytes
Blob type: image/jpeg                     <- Image type
Created blob URL: blob:http://...         <- Temporary URL created
State updated, selectedHeatmap should...  <- React state updated
Heatmap loaded successfully               <- Success!
=== HEATMAP DEBUG END ===
```

### Backend Terminal Logs:

```
[DEMO] Generating heatmap for prediction_id: 1
[DEMO] Generating new heatmap at: demo_reports/heatmap_1.jpg
[DEMO] Heatmap generated successfully
127.0.0.1 - - [date] "GET /api/detection/heatmap/1 HTTP/1.1" 200 -
```

## If Still Not Working

1. **Take a screenshot of:**
   - Browser console (F12 -> Console tab)
   - Backend terminal output
   - The Detection page

2. **Check these files exist:**
   - `backend/app_demo.py` (updated with heatmap endpoint)
   - `frontend/src/pages/Detection.js` (updated with modal)

3. **Verify dependencies:**
   ```bash
   pip install opencv-python numpy matplotlib flask flask-cors flask-jwt-extended
   ```

4. **Try manual API test:**
   - Open browser to: `http://localhost:5000/api/health`
   - Should see: `{"status": "healthy", ...}`
   - Then try: `http://localhost:5000/api/detection/heatmap/1`
   - (Will fail with 401 if not logged in, but should not be 404)

## Remove Test Button Later

Once working, remove the test button by deleting:
- The `testModal` function
- The purple "Test Modal" button from the JSX
