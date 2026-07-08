import re
import random
import smtplib
from email.mime.text import MIMEText

# Function to check password strength
def check_password_strength(password):
    # Commonly used passwords to avoid
    common_passwords = {"password123", "123456", "123456789", "qwerty", "abc123", "password"}
    
    # Check minimum length
    if len(password) < 8:
        return "Weak"
    
    # Check for uppercase, lowercase, digit, and special character
    has_upper = re.search(r'[A-Z]', password)  # Corrected line
    has_lower = re.search(r'[a-z]', password)  # Corrected line
    has_digit = re.search(r'[0-9]', password)  # Corrected line
    has_special = re.search(r'[!@#$%^&*(),.?":{}|<>]', password)  # Corrected line
    
    # Check against common passwords
    if password in common_passwords:
        return "Weak"
    
    # Determine strength
    if all([has_upper, has_lower, has_digit, has_special]):
        return "Strong"
    elif has_upper and has_lower and (has_digit or has_special):
        return "Moderate"
    else:
        return "Weak"

# Function to generate OTP
def generate_otp():
    return f"{random.randint(100000, 999999)}"

# Function to send OTP via email
def send_otp(email, otp):
    try:
        # Replace these with your email credentials
        sender_email = "your_email@example.com"
        sender_password = "your_password"
        subject = "Your OTP Code"
        body = f"Your OTP is: {otp}"

        # Setting up email
        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = sender_email
        msg["To"] = email

        # Sending email via SMTP
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, email, msg.as_string())
        print("OTP sent to your email successfully.")
    except Exception as e:
        print(f"Failed to send email: {e}")
        exit()

# Main function
def main():
    print("Password Strength Checker with OTP Verification")
    
    # Step 1: Check password strength
    password = input("Enter your password: ")
    strength = check_password_strength(password)
    print(f"Password Strength: {strength}")
    
    if strength == "Weak":
        print("Please choose a stronger password.")
        return
    
    # Step 2: Generate and send OTP
    email = input("Enter your email address: ")
    otp = generate_otp()
    send_otp(email, otp)
    
    # Step 3: OTP verification
    user_otp = input("Enter the OTP sent to your email: ")
    if user_otp == otp:
        print("OTP Verification: Success")
    else:
        print("OTP Verification: Failure")

# Entry point
if __name__ == "__main__":
    main()
