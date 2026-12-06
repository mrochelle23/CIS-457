import socket
import threading

# Establish host and port
host = "192.168.0.112"
port = 5008


# Receive messages from the server and display to user
def receive_messages(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                print("\n[Disconnected from server]")
                break
            print(f"\n{data.decode()}")
            print("Enter message: ", end="", flush=True)
        except:
            break


# Send messages to the server
def send_messages(sock, username):
    while True:
        try:
            msg = input("Enter message: ")
            if msg == "":
                continue
            elif msg == "/quit":
                print("You have disconnected from the chat")
                quitmessage = f"{username} has left the chat"
                sock.sendall(quitmessage.encode())
                quit()
            else:
                formatted = f"{username}: {msg}"
                sock.sendall(formatted.encode())
        except:
            break

    try:
        sock.close()
    except:
        pass


def main():
    # Get username and establish connection to server
    username = input("Please input a username: ").strip()
    if not username:
        username = "Anonymous"

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((host, port))

    # Notify the group chat that the user has joined
    join_notice = f"{username} has joined the chat."
    client.sendall(join_notice.encode())

    # Create and run threads
    recv_thread = threading.Thread(target=receive_messages, args=(client,))
    send_thread = threading.Thread(target=send_messages, args=(client, username))

    recv_thread.start()
    send_thread.start()

    # Keep client running until user exits, then close connection
    try:
        send_thread.join()
    except KeyboardInterrupt:
        print("\nLeaving chat...")
    finally:
        try:
            client.close()
        except:
            pass


if __name__ == "__main__":
    main()