# How to Fix Your Login Issue

## Quick Fix Steps:

### Step 1: Open the Application
Run `start_web.bat` or open `http://localhost:8080` in your browser

### Step 2: Open Browser Console
Press **F12** (or Ctrl+Shift+I) to open Developer Tools, then click the **Console** tab

### Step 3: Check Your Account
In the console, type this command and press Enter:
```javascript
checkUser('Srii3456@gmail.com')
```

This will show if your account exists and display your stored password.

### Step 4: Test Your Login
In the console, type this command and press Enter:
```javascript
testLogin('Srii3456@gmail.com', 'Saii@1223')
```

This will test if your password matches and show you exactly what's wrong if it doesn't.

### Step 5: View All Users (Optional)
To see all registered users, type:
```javascript
viewUsers()
```

## What These Commands Do:

- **checkUser()** - Checks if your email is registered and shows your stored password
- **testLogin()** - Tests if your password matches and shows character-by-character comparison
- **viewUsers()** - Shows all registered users in the system
- **clearAllData()** - Deletes all users (use only if you want to start fresh)

## Common Solutions:

### Solution 1: Password Has Extra Spaces
The system now automatically trims email addresses. Just try logging in again.

### Solution 2: Account Not Found
If `checkUser()` says "User not found", you need to sign up again:
1. Click "Sign Up" on the login page
2. Fill in your details
3. Use the same email and password

### Solution 3: Password Doesn't Match
If `testLogin()` shows the passwords don't match:
1. Check the "Stored Password" in the console output
2. Use that exact password to login
3. Or sign up again with a new password

### Solution 4: Start Fresh
If nothing works, clear all data and start over:
1. In console, type: `clearAllData()`
2. Confirm the action
3. Refresh the page
4. Sign up again

## Still Having Issues?

After running the debug commands, share the console output with me. The detailed information will help me identify the exact problem.

## Test with Demo Account

To verify the system works, try logging in with:
- **Email**: doctor@gidiagnosis.com
- **Password**: doctor123

---

**Note**: I've added extensive debugging to help identify the issue. The console will show detailed information about what's happening during login.
