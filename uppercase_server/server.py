import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 12345))
server.listen(1)
print("Server is ready to convert messages to uppercase...")

conn, addr = server.accept()
print(f"Connected to {addr}")

while True:
    message = conn.recv(1024).decode()
    if not message:
        break
    conn.sendall(message.upper().encode())

conn.close()
server.close()
