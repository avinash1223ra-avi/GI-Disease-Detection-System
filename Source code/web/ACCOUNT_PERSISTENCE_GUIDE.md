# Account Persistence Guide

## How User Accounts Are Stored

### ✅ Your Credentials Are Saved Permanently

When you create an account (Sign Up), your credentials are **automatically saved permanently** in your browser's localStorage. This means:

- ✅ You can logout and login anytime
- ✅ Your account persists even after closing the browser
- ✅ Your account remains saved even after system restart
- ✅ No need to sign up again

### What Gets Saved

When you sign up, the system saves:
- Your name
- Your email address
- Your password (encrypted in production)
- Your role (Doctor/Admin/Technician)
- Unique user ID

### What Gets Cleared on Logout

When you logout, ONLY these items are cleared:
- ❌ Authentication token (session)
- ❌ Current user session data

Your account credentials remain saved! ✅

## Visual Indicators

### On Login Page
You'll see a green info box showing:
- "1 account saved. Your credentials are stored permanently."
- Or "X accounts saved. Your credentials are stored permanently."

This confirms your account is saved and ready to use.

### After Signup
You'll see a success message:
- "✅ Account created and saved permanently! You can now login anytime."

### Last Used Email
The system remembers your last login email and pre-fills it for convenience.

## How It Works

### 1. Sign Up Process
```
User fills signup form
  ↓
System validates data
  ↓
Account saved to localStorage
  ↓
Success message shown
  ↓
Login form pre-filled with email
```

### 2. Login Process
```
User enters credentials
  ↓
System checks localStorage for registered users
  ↓
Validates email and password
  ↓
Creates session token
  ↓
User logged in
```

### 3. Logout Process
```
User clicks logout
  ↓
Session token removed
  ↓
User redirected to login
  ↓
Account credentials still saved ✅
  ↓
User can login again anytime
```

## Testing Account Persistence

### Test 1: Basic Persistence
1. Sign up with new account
2. Login successfully
3. Logout
4. Login again with same credentials
5. ✅ Should work without issues

### Test 2: Browser Close
1. Sign up and login
2. Close browser completely
3. Open browser again
4. Navigate to application
5. Login with your credentials
6. ✅ Should work without issues

### Test 3: Multiple Accounts
1. Sign up with Account A
2. Logout
3. Sign up with Account B
4. Logout
5. Login with Account A
6. Logout
7. Login with Account B
8. ✅ Both accounts should work

## Troubleshooting

### Issue: "Invalid credentials" after logout

**Possible Causes:**
1. Typo in email or password
2. Extra spaces in email (now auto-trimmed)
3. Wrong password

**Solutions:**
1. Use debug commands in console:
   ```javascript
   checkUser('your-email@example.com')
   testLogin('your-email@example.com', 'your-password')
   ```

2. Check the stored password:
   ```javascript
   viewUsers()
   ```

3. If password doesn't match, sign up again with correct password

### Issue: Account not found

**Possible Causes:**
1. Account wasn't saved during signup
2. localStorage was cleared manually
3. Different browser/device

**Solutions:**
1. Check if account exists:
   ```javascript
   checkUser('your-email@example.com')
   ```

2. If not found, sign up again

3. Check browser console for errors during signup

### Issue: Want to start fresh

**Solution:**
Clear all data and start over:
```javascript
clearAllData()
```
Then refresh page and sign up again.

## Data Storage Location

### Where Is Data Stored?
- **Location**: Browser's localStorage
- **Key**: `registeredUsers`
- **Format**: JSON object
- **Persistence**: Permanent (until manually cleared)

### Example Data Structure
```json
{
  "doctor@example.com": {
    "user_id": 1234567890,
    "name": "Dr. John Smith",
    "email": "doctor@example.com",
    "password": "securepass123",
    "role": "doctor"
  },
  "admin@example.com": {
    "user_id": 1234567891,
    "name": "Admin User",
    "email": "admin@example.com",
    "password": "adminpass456",
    "role": "admin"
  }
}
```

## Security Notes

### Current Implementation (Demo)
- Passwords stored in plain text in localStorage
- Suitable for demo/development only
- Easy to debug and test

### Production Recommendations
- Hash passwords before storing
- Use secure backend authentication
- Implement token expiration
- Add password reset functionality
- Use HTTPS only

## Debug Commands

Open browser console (F12) and use these commands:

### View All Accounts
```javascript
viewUsers()
```
Shows all registered users with their details.

### Check Specific Account
```javascript
checkUser('your-email@example.com')
```
Checks if account exists and shows details.

### Test Login
```javascript
testLogin('your-email@example.com', 'your-password')
```
Tests if credentials match, shows character comparison if they don't.

### Clear All Data
```javascript
clearAllData()
```
Deletes all accounts (requires confirmation).

## Summary

✅ **Your accounts are saved permanently**
✅ **Logout does NOT delete your account**
✅ **You can login anytime after logout**
✅ **Multiple accounts supported**
✅ **Visual indicators show account status**
✅ **Debug tools available for troubleshooting**

The system is designed to persist your credentials safely so you never lose access to your account!
