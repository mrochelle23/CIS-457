import socket
import threading

host = "127.0.0.1"
port = 5008

# setup server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen()

clients = []
lock = threading.Lock()

print("Server started, waiting for clients...")

# send message to everyone connected
def broadcast(msg, sender):
    with lock:
        for client in clients:
            if client != sender:
                try:
                    client.sendall(msg)
                except:
                    pass

# handle each client in its own thread
def handle_client(conn, addr):
    print(f"Connected: {addr}")
    username = None
    with lock:
        clients.append(conn)

    while True:
        try:
            msg = conn.recv(1024)
            if not msg:
                break

            decoded = msg.decode()
            # grab username from the first join message if possible
            if username is None and decoded.endswith(" has joined the chat."):
                username = decoded.replace(" has joined the chat.", "", 1)

            broadcast(msg, conn)
        except:
            break

    # remove client when they disconnect
    with lock:
        if conn in clients:
            clients.remove(conn)
    conn.close()
    print(f"Disconnected: {addr}")

# accept new connections forever
while True:
    conn, addr = server.accept()
    t = threading.Thread(target=handle_client, args=(conn, addr))
    t.start()