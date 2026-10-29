import socket

port = 5000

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

while True:
    conn, addr = server.accept()
    print("Server is connected client with:", addr)
    connected = True