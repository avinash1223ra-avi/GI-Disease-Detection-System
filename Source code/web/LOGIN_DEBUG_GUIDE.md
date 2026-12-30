# Login Debug Guide

## Issue: "Invalid credentials" error for registered user

### Steps to Debug:

1. **Open the application in your browser**
   - Run `start_web.bat` or navigate to `http://localhost:8080`

2. **Open Browser Console**
   - Press `F12` or `Ctrl+Shift+I` (Windows)
   - Click on the "Console" tab

3. **Try to login with your registered account**
   - Email: `Srii3456@gmail.com`
   - Password: `Saii@1223`

4. **Check Console Output**
   
   You should see detailed debug information like:
   ```
   === LOGIN DEBUG START ===
   Attempting login for: Srii3456@gmail.com
   Password length: 10
   Registered users: ["Srii3456@gmail.com"]
   Full registeredUsers object: {Srii3456@gmail.com: {...}}
   ```

   If login fails, you'll see:
   ```
   === LOGIN FAILED ===
   Email exists in registeredUsers: true/false
   Stored password: [password from database]
   Entered password: [password you typed]
   Password match: true/false
   Character comparison: [detailed character-by-character comparison]
   ```

5. **What to Look For:**

   - **Email not found**: If "Email exists" shows `false`, the account wasn't saved properly
   - **Password mismatch**: Compare "Stored password" vs "Entered password"
   - **Character issues**: Check the character comparison for hidden spaces or special characters

6. **Common Issues & Solutions:**

   **Issue**: Email not found in registered users
   - **Solution**: Re-register the account (Sign Up again)

   **Issue**: Password has extra spaces
   - **Solution**: The system now trims email addresses automatically. Try logging in again.

   **Issue**: Password characters don't match
   - **Solution**: Check if you're using the correct password. Try resetting by re-registering.

7. **Manual Fix (Advanced)**

   If you need to manually check/fix the stored data:
   
   a. Open Console (F12)
   b. Type: `localStorage.getItem('registeredUsers')`
   c. You'll see the stored user data
   d. To clear and start fresh: `localStorage.removeItem('registeredUsers')`
   e. Then re-register your account

8. **Test with Demo Account**

   To verify the system works, try logging in with:
   - Email: `doctor@gidiagnosis.com`
   - Password: `doctor123`

## What I Changed:

1. **Added email trimming**: Removes accidental spaces from email addresses
2. **Enhanced debugging**: Detailed console logs show exactly what's happening
3. **Character-by-character comparison**: Shows if there are hidden characters causing issues
4. **Password length tracking**: Helps identify if password was stored correctly

## Next Steps:

1. Follow the debug steps above
2. Share the console output with me if the issue persists
3. I can help interpret the debug information and fix the specific issue

---

**Note**: All passwords are stored in plain text in localStorage for this demo. In production, passwords should be hashed for security.
