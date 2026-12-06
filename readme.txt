How to Run the Project

Requirements
- Python 3
- No additional packages are required.

Steps
1. Open a terminal in the project directory.
2. Start the server:
   python3 server.py
3. Open a second terminal in the same project directory.
4. Start a client:
   python3 Client.py
5. Enter a username when prompted, then type messages in that terminal.
6. To simulate multiple clients, open another terminal window for each client, change to the project directory, and run `python3 Client.py` in each one. Enter a different username in each terminal.

The server listens on port 5008. The clients connect to 127.0.0.1, so run the server and all client terminals on the same computer. Start the server before connecting clients.
