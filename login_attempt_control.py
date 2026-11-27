import time
import getpass

# Configuration
USERS = {
    "admin": "Cyber@2026",
    "deepika": "Secure#123"
}
MAX_ATTEMPTS = 3
LOCKOUT_DURATION = 15  # Seconds (can be increased to 60 or 300 in production)

def login_system():
    failed_attempts = {}
    lockout_until = {}

    print("=== Login Attempt Control System ===")
    print(f"Policy: Account locks for {LOCKOUT_DURATION}s after {MAX_ATTEMPTS} failed attempts.\n")

    while True:
        username = input("Enter username (or 'exit' to quit): ").strip()
        
        if username.lower() == "exit":
            print("Exiting system.")
            break

        current_time = time.time()

        # Check if the user is currently locked out
        if username in lockout_until:
            remaining_time = lockout_until[username] - current_time
            if remaining_time > 0:
                print(f"[LOCKED] Too many failed attempts. Try again in {int(remaining_time)} seconds.\n")
                continue
            else:
                # Lockout period expired; reset tracking
                del lockout_until[username]
                failed_attempts[username] = 0

        # Use getpass so password typing is hidden (fallback to input if running in basic IDEs)
        try:
            password = getpass.getpass("Enter password: ")
        except Exception:
            password = input("Enter password: ")

        # Verify credentials
        if username in USERS and USERS[username] == password:
            print(f"\n[SUCCESS] Welcome, {username}! Access granted.\n")
            failed_attempts[username] = 0  # Reset counter on successful login
            break
        else:
            # Track failed attempts
            failed_attempts[username] = failed_attempts.get(username, 0) + 1
            attempts_left = MAX_ATTEMPTS - failed_attempts[username]

            if attempts_left > 0:
                print(f"[FAILED] Invalid credentials. {attempts_left} attempt(s) remaining.\n")
            else:
                lockout_until[username] = time.time() + LOCKOUT_DURATION
                print(f"[ALERT] Maximum attempts reached! Access restricted for {LOCKOUT_DURATION} seconds.\n")

if __name__ == "__main__":
    login_system()
