
import socket

# Create UDP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Server IP address and port
server_address = ("127.0.0.1", 3344)

# Get message from user
message = input("Enter message to server: ")

# Send message to server
client_socket.sendto(message.encode(), server_address)

# Receive response from server
response, server_address = client_socket.recvfrom(1024)

print("Response from server:", response.decode())

# Close socket
client_socket.close()
