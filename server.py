import socket
import ssl
import threading
import time
import os

HOST = "0.0.0.0"
PORT = 7777
AUCTION_TIME = 300

USERS_FILE = "users.txt"

auction_items = {
    "laptop": {"price": 1000, "bidder": None},
    "phone": {"price": 500, "bidder": None}
}

clients = []
lock = threading.Lock()
auction_active = True


# ---------- USER STORAGE ----------

def load_users():
    users = {}
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            for line in f:
                u, p = line.strip().split()
                users[u] = p
    return users


def save_user(username, password):
    with open(USERS_FILE, "a") as f:
        f.write(f"{username} {password}\n")


users = load_users()


# ---------- BROADCAST (SYNCHRONISED) ----------

def broadcast(message):
    with lock:
        for client in clients:
            try:
                client.send(message.encode())
            except:
                pass


# ---------- AUCTION TIMER ----------

def end_auction():
    global auction_active

    time.sleep(AUCTION_TIME)
    auction_active = False

    result = "\n=== AUCTION CLOSED ===\n"

    for item, data in auction_items.items():
        if data["bidder"]:
            result += f"{item} won by {data['bidder']} for {data['price']}\n"
        else:
            result += f"{item} received no bids\n"

    print(result)
    broadcast(result)


# ---------- HANDLE CLIENT ----------

def handle_client(conn, addr):

    global auction_active

    print(f"Client connected: {addr}")

    # ---------- AUTH (REGISTER + AUTO LOGIN) ----------
    try:
        data = conn.recv(1024).decode().split()

        if len(data) != 3:
            conn.send("Invalid command\n".encode())
            conn.close()
            return

        command, username, password = data

        if command == "REGISTER":

            with lock:
                if username in users:
                    conn.send("User already exists\n".encode())
                    conn.close()
                    return

                users[username] = password
                save_user(username, password)

            conn.send("Registration successful. Logged in.\n".encode())

        elif command == "LOGIN":

            if username not in users or users[username] != password:
                conn.send("Authentication failed\n".encode())
                conn.close()
                return

            conn.send("Login successful\n".encode())

        else:
            conn.send("Unknown command\n".encode())
            conn.close()
            return

    except:
        conn.close()
        return

    # ---------- ADD CLIENT ----------
    with lock:
        clients.append(conn)

    conn.send("Connected to Auction Server\n".encode())

    items = "\n".join(
        [f"{item} : {data['price']}" for item, data in auction_items.items()]
    )

    conn.send(f"\nAvailable Items:\n{items}\n".encode())

    try:
        while True:

            data = conn.recv(1024).decode()

            if not data:
                break

            if not auction_active:
                conn.send("Auction closed\n".encode())
                continue

            parts = data.split()

            if len(parts) != 4:
                conn.send("Use: BID <username> <item> <amount>\n".encode())
                continue

            command, user, item, amount = parts
            amount = int(amount)

            if command == "BID":

                # ---------- SYNCHRONISED BID ----------
                with lock:

                    if item not in auction_items:
                        conn.send("Item not found\n".encode())
                        continue

                    current = auction_items[item]["price"]

                    if amount > current:
                        auction_items[item]["price"] = amount
                        auction_items[item]["bidder"] = user

                        message = f"\nNEW BID: {user} bids {amount} on {item}\n"

                        print(message)
                        broadcast(message)

                    else:
                        conn.send(
                            f"Bid too low. Current highest: {current}\n".encode()
                        )

    except:
        pass

    # ---------- REMOVE CLIENT ----------
    with lock:
        if conn in clients:
            clients.remove(conn)

    conn.close()
    print(f"Client disconnected: {addr}")


# ---------- START SERVER ----------

def start_server():

    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)

    print("Auction Server Running...")
    print(f"Auction will end in {AUCTION_TIME} seconds\n")

    threading.Thread(target=end_auction).start()

    with context.wrap_socket(server_socket, server_side=True) as secure_server:
        while True:
            conn, addr = secure_server.accept()

            thread = threading.Thread(
                target=handle_client,
                args=(conn, addr)
            )
            thread.start()


if __name__ == "__main__":
    start_server()