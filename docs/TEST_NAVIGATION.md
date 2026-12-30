# Navigation System Testing Guide

## Quick Test Commands (Run in Browser Console)

### 1. Test Valid Navigation
```javascript
// Test each page
showPage('home');
showPage('dashboard');
showPage('upload');
showPage('detection');
showPage('reports');
showPage('admin');
showPage('profile');
showPage('help');
```

### 2. Test Invalid Navigation
```javascript
// Should show error toast and fallback to home
showPage('invalid-page');
showPage('');
showPage(null);
showPage(undefined);
```

### 3. Test Page Validation
```javascript
// Should return true
console.log('home valid:', isValidPage('home'));
console.log('dashboard valid:', isValidPage('dashboard'));

// Should return false
console.log('invalid valid:', isValidPage('invalid'));
console.log('null valid:', isValidPage(null));
```

### 4. Check Current State
```javascript
// View current page
console.log('Current page:', currentPage);

// View page mappings
console.log('Page ID Map:', PAGE_ID_MAP);

// View valid pages
console.log('Valid pages:', VALID_PAGES);
```

### 5. Test Error Handling
```javascript
// Test with missing DOM element (temporarily)
const originalGetElementById = document.getElementById;
document.getElementById = function(id) {
    if (id === 'dashboardPage') return null;
    return originalGetElementById.call(document, id);
};

// This should show error and fallback
showPage('dashboard');

// Restore function
document.getElementById = originalGetElementById;
```

---

## Manual Testing Checklist

### Basic Navigation
- [ ] Click Home in navigation - should show home page
- [ ] Click Dashboard - should show dashboard
- [ ] Click Upload - should show upload page
- [ ] Click Detection - should show detection page
- [ ] Click Reports - should show reports page
- [ ] Click Admin - should show admin page (if admin)
- [ ] Click Profile - should show profile page
- [ ] Click Help - should show help page

### Navigation States
- [ ] Active navigation item should be highlighted
- [ ] Page title should update correctly
- [ ] Only one page should be visible at a time
- [ ] Previous page should be hidden

### Error Scenarios
- [ ] Navigate to invalid page via console - should show error toast
- [ ] Rapid clicking between pages - should not break
- [ ] Navigate while page is loading - should handle gracefully

### Authentication-Based Navigation
- [ ] Without login: Admin page should redirect to login
- [ ] With doctor login: Admin page should redirect to login
- [ ] With admin login: Admin page should be accessible
- [ ] Profile page should load user data when logged in

### Browser Navigation
- [ ] Browser back button should work
- [ ] Browser forward button should work
- [ ] Refresh page should maintain state (if logged in)

### Console Checks
- [ ] No JavaScript errors in console
- [ ] Navigation warnings should be informative
- [ ] Error messages should be clear

---

## Expected Behaviors

### Success Cases
✅ **Valid Navigation**
- Page changes smoothly
- Navigation item highlights
- Page title updates
- Content loads correctly
- No console errors

✅ **Page Data Loading**
- Profile page loads user data
- Detection page loads patient data
- Reports page loads reports
- Admin page loads users
- Upload page initializes form

### Error Cases
❌ **Invalid Page Name**
- Error toast appears: "Page 'xxx' not found"
- Console error logged
- Fallback to home page
- No app crash

❌ **Missing DOM Element**
- Error toast appears: "Navigation failed"
- Console error logged
- Fallback to home page
- No app crash

❌ **Missing Navigation Item**
- Console warning logged
- Page still changes
- No active highlight
- No app crash

---

## Performance Checks

### Load Times
- [ ] Page transitions are smooth (< 100ms)
- [ ] No visible lag when switching pages
- [ ] Data loading doesn't block UI

### Memory
- [ ] No memory leaks from event listeners
- [ ] Event listeners properly removed/added
- [ ] No duplicate listeners

---

## Regression Testing

### Before Fix Issues (Should NOT occur now)
- ❌ Function override causing circular reference
- ❌ Silent failures on invalid pages
- ❌ Inconsistent page ID resolution
- ❌ Race conditions with setTimeout
- ❌ State mismatch (currentPage vs actual page)
- ❌ Missing navigation validation

### After Fix Verification (Should occur now)
- ✅ Clean function implementation
- ✅ Error messages and user feedback
- ✅ Consistent page ID mapping
- ✅ Centralized data loading
- ✅ Correct state management
- ✅ Full validation and error handling

---

## Debug Commands

### View All Registered Users
```javascript
viewUsers();
```

### Clear All Data
```javascript
clearAllData();
```

### View Activity Log
```javascript
const log = JSON.parse(localStorage.getItem('activityLog') || '[]');
console.table(log);
```

### Force Navigation
```javascript
// Force navigate even if invalid (for testing)
currentPage = 'test';
console.log('Forced currentPage to:', currentPage);
```

---

## Common Issues & Solutions

### Issue: Page doesn't change
**Check:**
1. Is the page name valid? `console.log(VALID_PAGES)`
2. Does the page element exist? `console.log(document.getElementById('homePage'))`
3. Are there console errors?

**Solution:**
```javascript
// Verify page exists
const pageId = PAGE_ID_MAP['home'];
console.log('Page ID:', pageId);
console.log('Element exists:', !!document.getElementById(pageId));
```

### Issue: Navigation item not highlighting
**Check:**
1. Does nav item have `data-page` attribute?
2. Is the selector correct?

**Solution:**
```javascript
// Check navigation items
document.querySelectorAll('.nav-item').forEach(item => {
    console.log('Nav item:', item.dataset.page);
});
```

### Issue: Data not loading
**Check:**
1. Is the page name in the switch statement?
2. Does the load function exist?
3. Are there console errors?

**Solution:**
```javascript
// Test data loading directly
loadPageData('profile');
```

---

## Success Criteria

All tests pass when:
- ✅ All valid pages navigate correctly
- ✅ Invalid pages show error and fallback
- ✅ No console errors during normal use
- ✅ Navigation state is always consistent
- ✅ User receives feedback on errors
- ✅ Event listeners don't duplicate
- ✅ Browser navigation works
- ✅ Authentication-based navigation works

---

## Report Issues

If you find any issues:
1. Note the exact steps to reproduce
2. Check browser console for errors
3. Note the current page and target page
4. Check if user is logged in
5. Note any error messages shown

Example bug report:
```
Steps: 
1. Login as doctor
2. Click Admin in navigation
3. Expected: Redirect to login
4. Actual: [describe what happened]
5. Console errors: [paste errors]
```
