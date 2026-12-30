# Quick Test Guide - Reports Page

## Start the Application

```bash
cd "Source code"
start_web.bat
```

The server will start at: **http://localhost:8080**

## Test Steps

### Step 1: Login
1. Open browser and go to `http://localhost:8080`
2. Use demo credentials:
   - **Email**: `doctor@gidiagnosis.com`
   - **Password**: `doctor123`
3. Click "Sign In"

### Step 2: Create a Test Report (If No Reports Exist)

1. Click **"Upload"** in the sidebar
2. Fill in patient information:
   - Patient Name: `Test Patient`
   - Patient ID: `P001`
   - Age: `45`
   - Gender: `Male`
   - Referring Doctor: `Dr. Smith`
3. Upload an image file (name it with disease keyword like `polyps.jpg`)
4. Click **"Upload & Analyze"**
5. You'll be redirected to Detection page
6. Click **"Start Analysis"** button

### Step 3: View Reports Page

1. Click **"Reports"** in the sidebar
2. You should see your report(s) displayed

### Step 4: Test Report Features

#### A. View Report Details
- Click the **"View"** button (eye icon)
- A dialog will show complete report information
- Click OK to close

#### B. Download Report
- Click the **"Download"** button
- A PDF report will be generated and downloaded
- Check your Downloads folder

#### C. Delete Report
- Click the **"Delete"** button (trash icon)
- Confirm the deletion
- Report should be removed from the list

#### D. Filter Reports
- Click the **"Filter"** button at the top
- Select a filter option (1-5)
- Reports will reload (full filtering coming soon)

#### E. Export All Reports
- Click the **"Export All"** button
- All reports will be downloaded sequentially
- Check your Downloads folder

### Step 5: Verify Visual Elements

Check that reports display:
- ✅ Patient name and ID
- ✅ Referring doctor
- ✅ Date and time
- ✅ Diagnosis name
- ✅ Color-coded confidence badge:
  - 🟢 Green = High confidence (≥90%)
  - 🟡 Yellow = Medium confidence (75-89%)
  - 🔴 Red = Low confidence (<75%)
- ✅ Three action buttons (View, Download, Delete)
- ✅ Hover effect on report items

### Step 6: Test Empty State

1. Delete all reports
2. Verify empty state message appears:
   - Icon displayed
   - "No reports available" message
   - Hint text about uploading scans

## Expected Results

### ✅ Reports Display Correctly
- All patient information visible
- Diagnosis and confidence shown
- Proper date/time formatting
- Color-coded confidence badges

### ✅ Actions Work
- View shows detailed information
- Download generates PDF
- Delete removes report with confirmation
- Filter shows options
- Export All downloads all reports

### ✅ Visual Polish
- Smooth hover effects
- Professional styling
- Responsive layout
- Clear typography

### ✅ Error Handling
- No console errors
- Graceful handling of missing data
- Proper validation messages

## Troubleshooting

### No Reports Showing?
1. Check browser console (F12) for errors
2. Verify localStorage has data:
   ```javascript
   localStorage.getItem('patientReports')
   ```
3. Create a new report via Upload → Detection flow

### Reports Look Wrong?
1. Clear browser cache (Ctrl+Shift+Delete)
2. Hard refresh (Ctrl+F5)
3. Check that `styles.css` loaded correctly

### Download Not Working?
1. Check browser's download settings
2. Allow pop-ups for localhost
3. Verify patient data exists in localStorage

### Delete Not Working?
1. Confirm the deletion dialog appears
2. Check browser console for errors
3. Verify localStorage permissions

## Browser Console Commands

### View All Reports
```javascript
JSON.parse(localStorage.getItem('patientReports'))
```

### Clear All Reports
```javascript
localStorage.removeItem('patientReports')
location.reload()
```

### Add Test Report
```javascript
const reports = JSON.parse(localStorage.getItem('patientReports') || '[]');
reports.push({
  id: Date.now(),
  patientData: {
    patientName: "Test Patient",
    patientId: "P123",
    age: 45,
    gender: "Male",
    referringDoctor: "Dr. Test",
    uploadDate: new Date().toISOString()
  },
  detectedDisease: "polyps",
  analysisDate: new Date().toISOString(),
  status: "completed"
});
localStorage.setItem('patientReports', JSON.stringify(reports));
location.reload();
```

## Success Criteria

- [x] Reports page loads without errors
- [x] Reports display with all information
- [x] Confidence badges are color-coded
- [x] View button shows report details
- [x] Download button generates PDF
- [x] Delete button removes reports
- [x] Filter button shows options
- [x] Export All downloads all reports
- [x] Empty state displays correctly
- [x] Hover effects work smoothly
- [x] No console errors

## Report Issues

If you find any issues:
1. Check browser console (F12)
2. Note the exact steps to reproduce
3. Check localStorage data
4. Verify file versions loaded correctly

---

**All tests passing? The reports page is working correctly! 🎉**
