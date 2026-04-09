# Online Auction Engine – Real-Time Bidding System

## 1. Project Overview

The **Online Auction Engine** is a real-time distributed system that allows multiple clients to participate in an auction over a network.
Users (bidders) connect to a centralized server and place bids on items in real time.

The server maintains the auction state, validates bids, and broadcasts updates to all connected clients.

The system demonstrates the use of:

* TCP socket programming
* Secure communication using SSL/TLS
* Concurrent client handling
* Real-time state synchronization

This project is implemented using **Python socket programming**.

---

# 2. System Architecture

The system follows a **Client–Server Architecture**.

Server responsibilities:

* Maintain auction items
* Track highest bids
* Handle multiple clients concurrently
* Broadcast updates
* Close auction after a fixed time

Client responsibilities:

* Connect to auction server
* View available items
* Submit bids
* Receive real-time updates

```
           +----------------------+
           |    Auction Server    |
           |----------------------|
           | Item database        |
           | Highest bid tracker  |
           | Client threads       |
           +----------+-----------+
                      |
     -----------------------------------------
     |                 |                     |
+-----------+    +-----------+        +-----------+
| Client 1  |    | Client 2  |        | Client 3  |
| Bidder    |    | Bidder    |        | Bidder    |
+-----------+    +-----------+        +-----------+
```

---

# 3. Technologies Used

Programming Language:

* Python 3

Networking:

* TCP sockets

Security:

* SSL/TLS encrypted communication

Concurrency:

* Python threading

---

# 4. Project Structure

```
auction-project
│
├── server.py          # Auction server
├── client.py          # Auction client
├── generate_cert.py   # SSL certificate generator
├── cert.pem           # SSL certificate
├── key.pem            # SSL private key
└── README.md
```

---

# 5. Features

* Multiple clients can connect simultaneously
* Real-time bidding system
* Secure communication using SSL
* Server broadcasts highest bids
* Fair bid processing using thread locks
* Auction automatically terminates after timer expires

---

# 6. Communication Protocol

Clients communicate with the server using the following command format:

```
BID <username> <item> <amount>
```

Example:

```
BID Alice laptop 2000
```

Server responses:

```
NEW BID: Alice bids 2000 on laptop
Bid too low
Auction closed
```

---

# 7. How to Run the Project

## Step 1 – Install Python

Ensure Python 3 is installed.

Check version:

```
python --version
```

---

## Step 2 – Install Required Package

```
python -m pip install pyopenssl
```

---

## Step 3 – Generate SSL Certificates

Run:

```
python generate_cert.py
```

This will create:

```
cert.pem
key.pem
```

---

## Step 4 – Start the Server

```
python server.py
```

Output:

```
Auction Server Running...
Auction will end in 60 seconds
```

---

## Step 5 – Start Clients

Open another terminal:

```
python client.py
```

Multiple clients can be started to simulate multiple bidders.

---

# 8. Example Execution

Client 1:

```
Enter your username: Alice
Item: laptop
Bid: 2000
```

Client 2:

```
Enter your username: Bob
Item: laptop
Bid: 2500
```

All clients receive:

```
NEW BID: Bob bids 2500 on laptop
```

When the auction ends:

```
=== AUCTION CLOSED ===
laptop won by Bob for 2500
phone received no bids
```

---

# 9. Key Networking Concepts Demonstrated

## TCP Socket Programming

Used for reliable communication between server and clients.

## SSL/TLS Encryption

Ensures secure communication between clients and server.

## Concurrency

Each client connection is handled using a separate thread.

## Synchronization

Thread locks prevent race conditions during bid updates.

## Real-Time Communication

Bid updates are broadcast to all connected clients.

---

# 10. Future Improvements

Possible enhancements include:

* Web-based interface
* Persistent database storage
* Authentication system for bidders
* Auction timer countdown display
* Performance monitoring and logging

---

# 11. Conclusion

The Online Auction Engine demonstrates the design and implementation of a secure distributed application using low-level socket programming.
It effectively handles multiple clients, ensures fair bidding, and maintains real-time synchronization of auction data.

This project showcases fundamental concepts of **computer networks, concurrency, and secure communication**.

---
