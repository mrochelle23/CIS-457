# Simple Python Socket Client-Server App

This project is a minimal Python networking example that demonstrates two-way client/server communication using Python's `socket` module and threads.

## Overview

The application establishes a TCP connection between:

- `server.py` — waits for one incoming client connection, receives messages, and sends responses indefinitely
- `Client.py` — asks for a username, connects to the server, sends messages, and displays responses indefinitely

This project is useful for learning the fundamentals of socket programming in Python, especially local communication on `127.0.0.1`.

## Project Files

- `server.py` — server-side script
- `Client.py` — client-side script

## Requirements

- Python 3.x
- No external libraries required

## How It Works

1. The server binds to `127.0.0.1:5008` and waits for one client.
2. The client connects and sends a username notification.
3. The client and server use separate threads to send and receive messages.
4. The server receives and displays client messages, then sends replies from its terminal.

## Run the Project

### Start the server

```bash
python3 server.py
```

### Run the client

In a second terminal, from the project directory:

```bash
python3 Client.py
```

Enter a username when prompted, then type messages in either terminal. Start the server before starting the client.

## Example Flow

- Terminal 1: the server starts and waits for a client.
- Terminal 2: the client connects to `127.0.0.1:5008`.
- The client prompts for a username and sends a connection message.
- The client can send messages with the username prefix.
- The server displays incoming messages and prompts for replies.
- The client displays messages sent by the server.
