import socket
import ssl
import threading
import time

HOST = "127.0.0.1"
PORT = 7777


def receive_initial_messages(sock):
    try:
        sock.settimeout(2)
        while True:
            msg = sock.recv(1024).decode()
            if not msg:
                break
            print(msg)
    except:
        pass
    finally:
        sock.settimeout(None)


def receive_messages(sock):
    while True:
        try:
            msg = sock.recv(1024).decode()
            if msg:
                print("\n" + msg)
        except:
            break


def start_client():

    context = ssl._create_unverified_context()

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    secure_sock = context.wrap_socket(sock, server_hostname=HOST)

    secure_sock.connect((HOST, PORT))

    # ---------- LOGIN / REGISTER ----------
    print("1. Login")
    print("2. Register")

    choice = input("Choose option: ")

    username = input("Username: ")
    password = input("Password: ")

    if choice == "2":
        msg = f"REGISTER {username} {password}"
    else:
        msg = f"LOGIN {username} {password}"

    secure_sock.send(msg.encode())

    response = secure_sock.recv(1024).decode()
    print(response)

    if "failed" in response.lower() or "exists" in response.lower():
        secure_sock.close()
        return

    # ---------- RECEIVE ITEMS ----------
    receive_initial_messages(secure_sock)

    # ---------- FIRST BID ----------
    item = input("Enter item (laptop/phone): ")
    amount = input("Enter bid amount: ")

    message = f"BID {username} {item} {amount}"
    secure_sock.send(message.encode())

    thread = threading.Thread(target=receive_messages, args=(secure_sock,))
    thread.daemon = True
    thread.start()

    time.sleep(1)

    # ---------- CONTINUE BIDDING ----------
    while True:

        print("\nPlace another bid (type 'exit' to quit):")

        item = input("Item: ")

        if item.lower() == "exit":
            print("Exiting client...")
            secure_sock.close()
            break

        amount = input("Bid: ")

        if amount.lower() == "exit":
            print("Exiting client...")
            secure_sock.close()
            break

        message = f"BID {username} {item} {amount}"
        secure_sock.send(message.encode())

        time.sleep(1)


if __name__ == "__main__":
    start_client()