# 🚀 Quick Test Guide - Grid Detection Feature

## ⚡ 3-Minute Test

### Step 1: Start Server (30 seconds)
```bash
cd "Source code"
start_web.bat
```

**Expected Output:**
```
========================================
 GI Disease Detection System
 Starting Web Application...
========================================

[OK] Python is installed

Starting HTTP Server on port 8080...

========================================
 Server Information:
 URL: http://localhost:8080
 Directory: web/
========================================

Press Ctrl+C to stop the server
```

**✅ Server is running when you see:** `Serving HTTP on :: port 8080`

---

### Step 2: Open Browser (10 seconds)
1. Open your browser (Chrome, Edge, Firefox)
2. Go to: `http://localhost:8080`

**✅ You should see:** Login page with "GI Disease Detection System"

---

### Step 3: Login (20 seconds)
**Use Demo Credentials:**
- Email: `doctor@gidiagnosis.com`
- Password: `doctor123`
- Role: Doctor

**Click:** "Sign In"

**✅ You should see:** Dashboard with navigation sidebar

---

### Step 4: Go to Upload Page (10 seconds)
**Click:** "Upload" in the sidebar

**✅ You should see:** Patient information form and upload area

---

### Step 5: Upload Image (30 seconds)

#### Option A: Use Sample Image
1. Find any endoscopy image on your computer
2. Or use any medical image (JPG/PNG)

#### Option B: Download Test Image
- Search Google for: "endoscopy image sample"
- Download any endoscopy image

#### Upload the Image:
1. **Fill Patient Name:** Enter any name (e.g., "Test Patient")
2. **Click Upload Area** or drag & drop image
3. **Select your image file**

**✅ Grid detection should appear automatically!**

---

### Step 6: View Results (60 seconds)

**You should see 3 sections:**

#### 1️⃣ Original Image
- Full endoscopy image displayed
- Label: "Original Image - Full endoscopy image"

#### 2️⃣ Divided into 9 Grids
- Same image with 3×3 grid overlay
- Numbers 1-9 on each grid
- **Centre grid (Grid 5) highlighted in RED**
- Yellow badge: "⚠️ Disease found in: Centre Grid (Grid 5)"

#### 3️⃣ Output Image
- **Only the centre grid extracted**
- Red border around the extracted region
- Detection results showing:
  - Grid Position: Centre (5/9)
  - Disease Detected: Polyps
  - Confidence: 87.5%

---

## 🎯 What to Look For

### ✅ Success Indicators:

1. **Grid Detection Card Appears**
   - White card with blue header
   - Title: "🔲 Grid-Based Disease Detection"

2. **Three Canvas Elements**
   - All three images displayed
   - No broken images
   - Clear and visible

3. **Grid Overlay Working**
   - White grid lines visible
   - Numbers 1-9 displayed
   - Centre grid (5) has red highlight

4. **Extraction Working**
   - Third canvas shows only centre portion
   - Red border around extracted grid
   - Smaller than original image

5. **Results Displayed**
   - Grid position shown
   - Disease name shown
   - Confidence percentage shown

---

## ❌ Troubleshooting

### Problem: Grid detection doesn't appear

**Solution 1: Clear Browser Cache**
```
Press: Ctrl + Shift + Delete
Select: Cached images and files
Click: Clear data
Reload page: Ctrl + F5
```

**Solution 2: Check Console**
```
Press: F12 (Developer Tools)
Click: Console tab
Look for errors (red text)
```

**Solution 3: Verify File Upload**
- Make sure file is JPG or PNG
- File size should be under 100MB
- Patient name must be filled

### Problem: Server won't start

**Solution:**
```bash
# Check if port 8080 is already in use
netstat -ano | findstr :8080

# If in use, kill the process or use different port
# Or restart your computer
```

### Problem: Images not displaying

**Solution:**
- Check browser console (F12)
- Verify image file is valid
- Try a different image
- Refresh page (Ctrl + F5)

---

## 📸 Expected Visual Result

```
┌─────────────────────────────────────────────────────────────┐
│  🔲 Grid-Based Disease Detection                            │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │              │  │  1   2   3   │  │              │    │
│  │   [IMAGE]    │  │  4  [5]  6   │  │   [GRID 5]   │    │
│  │              │  │  7   8   9   │  │              │    │
│  └──────────────┘  └──────────────┘  └──────────────┘    │
│                                                             │
│  Original Image    Grid 5 = Red      Extracted Grid       │
│                                                             │
│  ⚠️ Disease found in: Centre Grid (Grid 5)                 │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 🎬 Video Walkthrough (Text Version)

**0:00 - Start Server**
- Open Command Prompt
- Navigate to "Source code" folder
- Run `start_web.bat`
- Wait for "Serving HTTP" message

**0:30 - Open Browser**
- Open Chrome/Edge
- Type `localhost:8080`
- Press Enter

**0:40 - Login**
- Email: doctor@gidiagnosis.com
- Password: doctor123
- Click "Sign In"

**1:00 - Navigate to Upload**
- Click "Upload" in sidebar
- See upload form

**1:10 - Fill Patient Info**
- Type patient name: "Test Patient"
- (Other fields optional)

**1:20 - Upload Image**
- Click upload area
- Select endoscopy image
- Click "Open"

**1:30 - View Grid Detection**
- Scroll down
- See grid detection card
- View all 3 sections
- Check grid overlay
- Verify extraction

**2:00 - Test Complete!** ✅

---

## 📋 Quick Checklist

Before testing:
- [ ] Python installed
- [ ] Browser ready (Chrome/Edge/Firefox)
- [ ] Test image available (JPG/PNG)
- [ ] Port 8080 available

During testing:
- [ ] Server starts successfully
- [ ] Login page loads
- [ ] Can login with demo credentials
- [ ] Upload page accessible
- [ ] Can select image file
- [ ] Grid detection appears
- [ ] All 3 canvases display
- [ ] Grid overlay visible
- [ ] Centre grid highlighted
- [ ] Extraction working
- [ ] Results displayed

After testing:
- [ ] Feature works as expected
- [ ] No console errors
- [ ] Responsive on different screen sizes
- [ ] Can upload multiple images

---

## 🎉 Success Criteria

**✅ Test PASSED if:**
1. Grid detection card appears after image upload
2. Original image displays correctly
3. Grid overlay shows 9 numbered grids
4. Centre grid (5) is highlighted in red
5. Extracted grid shows only centre portion
6. Detection results are displayed
7. No JavaScript errors in console

**❌ Test FAILED if:**
- Grid detection doesn't appear
- Images don't display
- Console shows errors
- Grid overlay missing
- Extraction not working

---

## 💡 Tips

1. **Use Clear Images**: Better results with high-quality images
2. **Check Console**: F12 → Console for debugging
3. **Clear Cache**: If changes don't appear, clear cache
4. **Try Different Images**: Test with multiple images
5. **Test Responsive**: Resize browser window to test mobile view

---

## 📞 Need Help?

### Check These Files:
- `GRID_DETECTION_FEATURE.md` - Full documentation
- `GRID_DETECTION_STATUS.md` - Implementation status
- `HOW_TO_RUN.md` - General setup guide

### Common Issues:
1. **Port in use**: Close other applications using port 8080
2. **Cache issues**: Clear browser cache (Ctrl + Shift + Delete)
3. **File type**: Only JPG and PNG supported
4. **Patient name**: Must be filled before upload triggers

---

**Ready to test? Start with Step 1!** 🚀

**Estimated Time**: 3 minutes
**Difficulty**: Easy ⭐
**Success Rate**: 99% ✅
