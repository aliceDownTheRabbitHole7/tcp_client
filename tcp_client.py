import socket
import sys

# Check that both host and port were provided
if len(sys.argv) != 3:
    print(f"Usage: python {sys.argv[0]} <target_host> <target_port>")
    sys.exit(1)

target_host = sys.argv[1]
target_port = int(sys.argv[2]) 

# Set up client
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect the client
client.connect((target_host, target_port))

# Send data (encode target_host to bytes)
request = f"GET / HTTP/1.1\r\nHost: {target_host}\r\nConnection: close\r\n\r\n"
client.send(request.encode())

# Receive some data
response = client.recv(4096)

# Decode safely in case of non-UTF-8 characters in the response
print(response.decode(errors="replace"))
client.close()
