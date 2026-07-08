# Secure Network Programming & Authentication

This repository focuses on socket-based network applications and secure authentication utilities built with Python. It contains custom client-server communication channels and an email-based Multi-Factor Authentication (MFA) system.

## Projects & Labs Included

### 1. Password Strength Checker & OTP Verification (`password_strength_otp_verification.py`)
* **Description:** A security utility that evaluates password complexity and implements a One-Time Password (OTP) verification flow.
* **Features:**
  - Evaluates password length, uppercase/lowercase usage, numbers, and special characters to rank strength (Weak, Moderate, Strong).
  - Flags passwords listed in a common weak-password dictionary (e.g. `123456`, `qwerty`).
  - Generates a random 6-digit OTP code and dispatches it using SMTP connection over TLS.
  - Prompts for user verification to complete the authentication sequence.
  - **Security Notice:** Sanitized of credentials. Uses environment configuration placeholders.

### 2. Client-Server Socket Programming Suite
A series of custom Python client-server network applications highlighting socket setup, data processing, and security layers.

* **`handshake/`**
  - Establishes a raw TCP socket connection between `client.py` and `server.py` to confirm connection persistence.
* **`predefined_server/`**
  - `connect.py` establishes network connections to pre-configured host IP addresses and ports to query remote data.
* **`echo_server/`**
  - Standard Echo service where `server.py` echoes client payloads. Used to verify connection speed and packet integrity.
* **`uppercase_server/`**
  - Server-side data processing. `server.py` accepts text strings, converts them to uppercase, and returns them to the client.
* **`reverse_server/`**
  - Character processing. Server receives strings, reverses them, and responds with the reversed text.
* **`encrypted_communication/`**
  - Secure communication. Implements symmetric cryptographic encryption layers on top of raw socket streams to protect payloads against eavesdropping.

## Getting Started

### Password OTP Utility
To run the OTP tool, configure your sender email credentials inside the script or environment:
```python
sender_email = "your_email@example.com"
sender_password = "your_password"
```
Then execute:
```bash
python password_strength_otp_verification.py
```

### Running Socket Clients & Servers
To run any of the socket programs, first start the server in one terminal:
```bash
python server.py
```
Then start the client in a second terminal:
```bash
python client.py
```
See [socket_programming_readme.txt](file:///c:/Users/SUSHMA/Downloads/Cybersecurity%20Lab-20260620T204023Z-3-001/Cybersecurity%20Lab/secure-network-programming-auth/socket_programming_readme.txt) for more details.
