# Test Account Persistence - Step by Step

## Quick Test (5 minutes)

### Step 1: Start the Application
```
Double-click: start_web.bat
```
Browser opens at: http://localhost:8080

### Step 2: Sign Up New Account
1. Click "Sign Up" button
2. Fill in the form:
   - Name: `Test User`
   - Email: `test@example.com`
   - Password: `test123`
   - Confirm Password: `test123`
   - Role: `Doctor`
3. Click "Create Account"

**Expected Result:**
- ✅ Success message: "Account created and saved permanently! You can now login anytime."
- ✅ Login form appears with email pre-filled: `test@example.com`

### Step 3: Login
1. Email should already show: `test@example.com`
2. Enter password: `test123`
3. Click "Sign In"

**Expected Result:**
- ✅ Login successful
- ✅ Dashboard appears
- ✅ User name shows: "Test User"

### Step 4: Logout
1. Click user dropdown (top right)
2. Click "Logout"

**Expected Result:**
- ✅ Logged out successfully
- ✅ Login page appears
- ✅ Green box shows: "1 account saved. Your credentials are stored permanently."
- ✅ Email pre-filled: `test@example.com`

### Step 5: Login Again
1. Email already filled: `test@example.com`
2. Enter password: `test123`
3. Click "Sign In"

**Expected Result:**
- ✅ Login successful again!
- ✅ Dashboard appears
- ✅ Same user: "Test User"

### Step 6: Close Browser Test
1. Close the browser completely
2. Open browser again
3. Go to: http://localhost:8080

**Expected Result:**
- ✅ Login page appears
- ✅ Green box shows: "1 account saved. Your credentials are stored permanently."
- ✅ Email pre-filled: `test@example.com`

### Step 7: Login After Browser Close
1. Email already filled: `test@example.com`
2. Enter password: `test123`
3. Click "Sign In"

**Expected Result:**
- ✅ Login successful!
- ✅ Account still works perfectly!

## Advanced Test: Multiple Accounts

### Test Multiple Users
1. **Create Account A:**
   - Email: `doctor1@hospital.com`
   - Password: `doc123`
   - Login → Logout

2. **Create Account B:**
   - Email: `doctor2@hospital.com`
   - Password: `doc456`
   - Login → Logout

3. **Check Status:**
   - Green box shows: "2 accounts saved. Your credentials are stored permanently."

4. **Test Account A:**
   - Login with: `doctor1@hospital.com` / `doc123`
   - ✅ Should work

5. **Test Account B:**
   - Logout
   - Login with: `doctor2@hospital.com` / `doc456`
   - ✅ Should work

## Console Verification Test

### Open Browser Console
Press **F12** → Click "Console" tab

### Test Commands:

#### 1. View All Accounts
```javascript
viewUsers()
```

**Expected Output:**
```
=== REGISTERED USERS ===
Total users: 1

Email: test@example.com
  Name: Test User
  Password: test123
  Password Length: 7
  Role: doctor
  User ID: 1234567890
```

#### 2. Check Specific Account
```javascript
checkUser('test@example.com')
```

**Expected Output:**
```
=== USER FOUND ===
Email: test@example.com
Name: Test User
Password: test123
Password Length: 7
Role: doctor
```

#### 3. Test Login Credentials
```javascript
testLogin('test@example.com', 'test123')
```

**Expected Output:**
```
=== LOGIN TEST ===
Email: test@example.com
Stored Password: test123
Entered Password: test123
Match: ✅ YES
```

#### 4. Test Wrong Password
```javascript
testLogin('test@example.com', 'wrong')
```

**Expected Output:**
```
=== LOGIN TEST ===
Email: test@example.com
Stored Password: test123
Entered Password: wrong
Match: ❌ NO

Character comparison:
  [0] ✅ stored: "t" (116) vs entered: "w" (119)
  [1] ❌ stored: "e" (101) vs entered: "r" (114)
  ...
```

## Visual Checklist

### What You Should See:

#### On Login Page:
- [ ] Green info box visible
- [ ] Shows: "X account(s) saved. Your credentials are stored permanently."
- [ ] Last used email pre-filled
- [ ] Demo credentials shown

#### After Signup:
- [ ] Success toast: "Account created and saved permanently!"
- [ ] Login form appears
- [ ] Email pre-filled with new account

#### After Logout:
- [ ] Success toast: "Logged out successfully"
- [ ] Login page appears
- [ ] Green info box shows account count
- [ ] Email pre-filled

#### In Console:
- [ ] Debug helpers loaded message
- [ ] Available commands listed
- [ ] `viewUsers()` works
- [ ] `checkUser()` works
- [ ] `testLogin()` works

## Troubleshooting Tests

### If Login Fails:

1. **Check Account Exists:**
   ```javascript
   checkUser('your-email@example.com')
   ```

2. **Test Credentials:**
   ```javascript
   testLogin('your-email@example.com', 'your-password')
   ```

3. **View All Accounts:**
   ```javascript
   viewUsers()
   ```

4. **Check Console for Errors:**
   - Look for red error messages
   - Check login debug output

### If Account Not Found:

1. **Verify localStorage:**
   ```javascript
   localStorage.getItem('registeredUsers')
   ```

2. **Re-register:**
   - Sign up again with same email
   - Should work after re-registration

## Success Criteria

✅ **All tests pass if:**
1. Account created successfully
2. Login works after signup
3. Logout doesn't delete account
4. Login works after logout
5. Green info box shows account count
6. Email pre-filled on return
7. Account persists after browser close
8. Console commands work correctly
9. Multiple accounts supported
10. Debug tools provide accurate information

## Test Results Template

```
Test Date: ___________
Browser: ___________

[ ] Step 1: Application started
[ ] Step 2: Signup successful
[ ] Step 3: Login successful
[ ] Step 4: Logout successful
[ ] Step 5: Login again successful
[ ] Step 6: Browser close test passed
[ ] Step 7: Login after browser close successful
[ ] Console commands work
[ ] Visual indicators correct

Overall Result: PASS / FAIL
Notes: _______________________
```

---

**Expected Time:** 5-10 minutes
**Difficulty:** Easy
**Result:** All tests should PASS ✅
