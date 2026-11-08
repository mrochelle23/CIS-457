import socket
import threading

# Create the server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Set the server address and port
host = "127.0.0.1"
port = 5008

# Bind the socket and wait for a client connection
server.bind((host, port))
server.listen(1)

print("Server is waiting for a client...")
connection, address = server.accept()
print(f"Connection established with {address}")

# Receive a message from the client
def receive_messages():
    while True:
        try:
            client_message = connection.recv(1024).decode()
            if not client_message:
                break
            print(f"Message from client: {client_message}")
        except:
            break

# Type and send a message to the client
def send_messages():
    while True:
        server_message = input("Enter a message to send to the client: ")
        connection.sendall(server_message.encode())
#Create and run threads for receiving and sending messages
receiver_thread = threading.Thread(target=receive_messages)
sender_thread = threading.Thread(target=send_messages)

receiver_thread.start()
sender_thread.start()
