import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 12345))

while True:
    msg = input("Enter message (or 'quit' to exit): ")
    if msg.lower() == 'quit':
        break
    client.sendall(msg.encode())
    print("Server echoed:", client.recv(1024).decode())

client.close()
