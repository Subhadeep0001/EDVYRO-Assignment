import hashlib, os, time

users = {}
login_attempts = {}

def hash_password(password):
    salt = os.urandom(16)
    hashed = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
    return salt.hex() + ":" + hashed.hex()

def register(username, password):
    if len(username) < 3 or len(password) < 8:
        return "Invalid input. Password must be 8+ characters."
    users[username] = hash_password(password)
    return "Registered successfully"

def login(username, password):
    # Rate limiting: 5 bar bhul hole block
    attempts = login_attempts.get(username, 0)
    if attempts >= 5:
        return "Too many attempts. Try again later."
    
    if username not in users:
        login_attempts[username] = attempts + 1
        return "Invalid username or password"  # Generic error
    
    salt_hex, hash_hex = users[username].split(":")
    check = hashlib.pbkdf2_hmac('sha256', password.encode(), bytes.fromhex(salt_hex), 100000)
    
    if check.hex() == hash_hex:
        login_attempts[username] = 0
        return "Login successful. Session created."
    else:
        login_attempts[username] = attempts + 1
        return "Invalid username or password"

print(register("subhadeep", "StrongPass123"))
print(login("subhadeep", "wrongpass"))
print(login("subhadeep", "StrongPass123"))
