# Secure Authentication Lab
Name: Subhadeep Mondal

## Features Implemented
1. Password Hashing: PBKDF2-HMAC-SHA256 with random salt, plain password never stored
2. Server-side Validation: Username 3+ chars, password 8+ chars
3. Rate Limiting: After 5 failed logins, account is blocked temporarily
4. Generic Error: Always shows "Invalid username or password", does not reveal which one is wrong

## Secure Session / Cookie Settings
- HttpOnly: JavaScript cannot steal cookie
- Secure: Cookie only sent on HTTPS
- SameSite=Strict: Stops CSRF attack
- Session Expiry: 30 minutes
- Logout: Session deleted from server
