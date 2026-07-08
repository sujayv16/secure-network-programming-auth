import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 12345))
server.listen(1)
print("Server is waiting for a connection...")

conn, addr = server.accept()
print(f"Connected to {addr}")
conn.sendall(b"Hello, Client!")
message = conn.recv(1024).decode()
print(f"Client says: {message}")
conn.close()
server.close()
