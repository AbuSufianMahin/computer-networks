import socket
import threading

port = 5000

format = "utf-8"
buffer = 16
disconnected = "End"


hostname = socket.gethostname()
host_ip = socket.gethostbyname(hostname)

print(hostname)
print(host_ip)

server_socket_address = (host_ip, port)
print("Server socket address is:", server_socket_address)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

print("Before bind:", server)
server.bind(server_socket_address)
print("After bind:", server)
server.listen()
print("Server is listening")

# (TASK 1 and 2)
# while True:
#     conn, addr = server.accept()
#     print("Connected to", addr)

# (TASK 1, 2, and 3)
def helper(conn, addr):
    connected = True

    while connected:
        message_length = conn.recv(buffer).decode(format)
        print("Length of the message is", message_length)


        if message_length:
            message_length = int(message_length)
            msg = conn.recv(message_length).decode(format)
            # (TASK 1)
            # if msg == disconnected:
            #     conn.send("Goodbye. It was nice to serve you.".encode(format))
            #     print("Terminating connection with", addr)
            #     connected = False
            # else:
            #     print(msg)
            #     conn.send("I have received your message".encode(format))

            # (TASK 2)
            if msg == disconnected:
                conn.send("Goodbye. It was nice to serve you.".encode(format))
                print("Terminating connection with", addr)
                connected = False
            else: 
                vowels = "aeiouAEIOU"
                total = 0
                for i in msg:
                    if i in vowels:
                        total += 1
                if total == 0:
                    conn.send("Not enough vowels".encode(format))
                elif total <= 2:
                    conn.send("Enough Enough vowels I guess".encode(format))
                else:
                    conn.send("Too many vowels".encode(format))


    conn.close()

# (TASK 3)
while True:
    conn, addr = server.accept()
    print("Connected to", addr)
    thread = threading.Thread(target = helper, args = (conn, addr))
    thread.start()
