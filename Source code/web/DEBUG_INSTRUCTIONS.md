# Debug Instructions - Upload Button Issue

## What I Fixed

1. **Corrected Field IDs** - The JavaScript was looking for wrong field IDs:
   - Changed `dateOfBirth` → `patientDOB`
   - Changed `contactNumber` → `patientPhone`
   - Changed `address` → `patientAddress`
   - Changed `notes` → `additionalNotes`
   - Removed non-existent fields: `city`, `state`, `zipCode`

2. **Added Debug Logging** - Console logs now show:
   - When `handleUpload()` is called
   - Form values being captured
   - Upload button state changes
   - Patient data being saved

3. **Updated Cache Version** - Changed to `script.js?v=3`

## How to Test

### Step 1: Hard Refresh Browser
**CRITICAL**: Press `Ctrl + Shift + R` to force reload the new JavaScript

### Step 2: Open Browser Console
Press `F12` to open Developer Tools and go to Console tab

### Step 3: Login
- Go to http://localhost:8080
- Login with: `admin@gidiagnosis.com` / `admin123`

### Step 4: Go to Upload Page
- Click "Upload" from navigation or user dropdown

### Step 5: Fill Form & Upload
1. **Patient Name** - Type anything (e.g., "Test Patient")
   - Console should show: `updateUploadButton: {hasFiles: false, hasName: true, ...}`
   
2. **Select a File** - Click the dropzone and select any image
   - Console should show: `updateUploadButton: {hasFiles: true, hasName: true, ...}`
   - Button should become ENABLED (blue, not gray)

3. **Click "Upload & Analyze"**
   - Console should show:
     ```
     handleUpload called
     Form values: {patientName: "Test Patient", ...}
     Saving patient data to localStorage: {...}
     Patient data saved successfully
     ```
   - Button should show spinner: "Uploading..."
   - After 2 seconds, should redirect to Detection page

### Step 6: Check Detection Page
- Should automatically show your entered data
- Console should show:
  ```
  loadDetectionData called
  Patient data from localStorage: {...}
  Scan details updated successfully
  ```

## Troubleshooting

### Button Still Disabled?
Check console for `updateUploadButton` logs:
- If `hasName: false` → Patient Name field is empty
- If `hasFiles: false` → No files selected

### Button Doesn't Respond to Click?
1. Check console for errors (red text)
2. Verify `handleUpload called` appears when you click
3. If nothing appears, the event listener isn't attached

### Still Showing Static Data on Detection Page?
1. Check console for `loadDetectionData called`
2. Check if localStorage has data:
   ```javascript
   console.log(localStorage.getItem('currentPatientData'))
   ```
3. If null, upload process didn't save data

### Clear Everything and Start Fresh
Run in console:
```javascript
localStorage.clear();
location.reload();
```

## Expected Console Output (Full Flow)

```
// When typing patient name:
updateUploadButton: {hasFiles: false, hasName: true, filesCount: 0, patientName: "Test"}

// When selecting file:
updateUploadButton: {hasFiles: true, hasName: true, filesCount: 1, patientName: "Test"}

// When clicking Upload button:
handleUpload called
Form values: {patientName: "Test", patientAge: "", patientGender: "", filesCount: 1}
Saving patient data to localStorage: {patientId: "PT-12345678-123", ...}
Patient data saved successfully

// After redirect to Detection page:
loadDetectionData called
Patient data from localStorage: {"patientId":"PT-12345678-123",...}
Parsed patient data: {patientId: "PT-12345678-123", ...}
Found scan-info-grid element: <div class="scan-info-grid">...</div>
Updating scan details with: {name: "Test", id: "PT-12345678-123", ...}
Scan details updated successfully
```

## Quick Test Commands

Run these in browser console to test:

```javascript
// Check if button exists
document.getElementById('uploadBtn')

// Check if handleUpload function exists
typeof handleUpload

// Manually trigger upload (after filling form and selecting file)
handleUpload()

// Check localStorage
localStorage.getItem('currentPatientData')

// Check if detection page can find element
document.querySelector('.scan-info-grid')
```

## Server Status
- URL: http://localhost:8080
- Process ID: 2
- Status: Running

## Files Modified
- `web/script.js` - Fixed field IDs, added debugging
- `web/index.html` - Updated cache version to v=3
