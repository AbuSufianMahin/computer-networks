import socket

port = 5000

hostname = socket.gethostname()
host_ip = socket.gethostbyname(hostname)

print(hostname)
print(host_ip)

server_socket_address = (host_ip, port)
print("Server socket address is:", server_socket_address)


client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("Before connect:", client)
client.connect(server_socket_address)
print("After connect:", client)

