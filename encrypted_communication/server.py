import socket
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes

# Generate RSA keys
private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public_key = private_key.public_key()

# Serialize public key
public_pem = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 12345))
server.listen(1)
print("Server is waiting for a connection...")

conn, addr = server.accept()
print(f"Connected to {addr}")

# Send public key
conn.sendall(public_pem)

# Receive encrypted message
encrypted_msg = conn.recv(1024)
decrypted_msg = private_key.decrypt(
    encrypted_msg,
    padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
)
print(f"Decrypted message: {decrypted_msg.decode()}")

conn.close()
server.close()
