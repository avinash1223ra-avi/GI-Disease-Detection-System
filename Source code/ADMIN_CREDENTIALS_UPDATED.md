# Admin Credentials Updated ✅

## New Admin Login Credentials

**Username (Email):** `neeraj@gidiagnosis.com`  
**Password:** `Neeraj@123`  
**Name:** Neeraj  
**Role:** Admin

## What Was Changed

### 1. Login Credentials (`web/script.js`)
- **Old Email:** admin@gidiagnosis.com
- **New Email:** neeraj@gidiagnosis.com
- **Old Password:** admin123
- **New Password:** Neeraj@123

### 2. User Display Name
- **Old Name:** System Admin
- **New Name:** Neeraj

### 3. Report Analyst Name
- All generated reports now show "Analyzed By: Neeraj"

## How to Login

1. Open the application at `http://localhost:8080`
2. Enter credentials:
   - **Email:** neeraj@gidiagnosis.com
   - **Password:** Neeraj@123
3. Click "Sign In"

## Other Demo Accounts (Unchanged)

**Doctor Account:**
- Email: doctor@gidiagnosis.com
- Password: doctor123
- Role: Doctor

## Security Notes

- Password is case-sensitive: `Neeraj@123` (capital N)
- Email must be entered exactly: `neeraj@gidiagnosis.com`
- Admin has full access to all features including:
  - User Management
  - System Statistics
  - Activity Logs
  - All patient records

## Testing

To test the new credentials:

1. **Logout** if currently logged in
2. Go to login page
3. Enter:
   ```
   Email: neeraj@gidiagnosis.com
   Password: Neeraj@123
   ```
4. Should see "Login successful!" message
5. Dashboard should show "Neeraj" as the logged-in user

## Files Modified

- `web/script.js` - Updated login credentials and user name
- All generated reports will now show "Analyzed By: Neeraj"

## Important

⚠️ **Remember to refresh your browser** (Ctrl + Shift + R) after the changes to clear any cached credentials!

If you're currently logged in with the old credentials, you'll need to:
1. Logout
2. Refresh the page
3. Login with new credentials
