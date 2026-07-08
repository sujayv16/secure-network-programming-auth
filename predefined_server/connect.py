import socket

try:
    hostname = "iitj.ac.in"
    ip = socket.gethostbyname(hostname)
    print(f"Resolved IP of {hostname}: {ip}")
    
    # Attempt to connect
    client = socket.create_connection((ip, 80), timeout=5)
    print(f"Successfully connected to {hostname}")
    client.close()
except Exception as e:
    print(f"Connection failed: {e}")
