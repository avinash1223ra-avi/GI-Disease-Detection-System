# Upload Button Not Working - Troubleshooting Guide

## Why the Button Might Not Work

The "Upload & Analyze" button requires **BOTH** conditions to be met:

### ✅ Required:
1. **Patient Name** must be filled in
2. **At least 1 file** must be selected

### How to Test:

1. **Open Browser Console** (F12 or Right-click → Inspect → Console)
2. **Upload a file** - You should see:
   ```
   File selected: polyps_case.jpg.jpg
   updateUploadButton: { hasFiles: true, hasName: false, filesCount: 1, patientName: '' }
   ```

3. **Enter Patient Name** - You should see:
   ```
   updateUploadButton: { hasFiles: true, hasName: true, filesCount: 1, patientName: 'John Doe' }
   ```

4. **Button should now be enabled** (blue, clickable)

## Common Issues:

### Issue 1: Button is Disabled (Grayed Out)
**Cause:** Missing patient name or no files selected  
**Fix:** Fill in patient name AND select at least one file

### Issue 2: Button Doesn't Respond to Click
**Cause:** JavaScript error or event listener not attached  
**Fix:** Check browser console for errors

### Issue 3: Page Doesn't Navigate After Upload
**Cause:** Detection page not loading  
**Fix:** Check if `showPage('detection')` function exists

## Quick Test:

Open browser console and run:
```javascript
// Check if button exists
console.log('Button:', document.getElementById('uploadBtn'));

// Check if handler is attached
console.log('Files:', selectedFiles);

// Manually trigger upload (after filling form)
handleUpload();
```

## Temporary Fix (For Testing):

If you want to test without patient name requirement, open browser console and run:
```javascript
// Enable button manually
document.getElementById('uploadBtn').disabled = false;
```

## Current Behavior:

1. User uploads file → Button stays disabled
2. User enters patient name → Button becomes enabled
3. User clicks button → Shows "Uploading..." for 2 seconds
4. Navigates to Detection page
5. Shows success toast

## Need Help?

Check browser console (F12) for any red error messages and share them.
