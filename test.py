import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(('example.com', 80))

# Send HTTP GET request (as bytes)
s.send(b'GET / HTTP/1.1\r\nHost: example.com\r\n\r\n')

# Receive response (bytes)
response = s.recv(1024)
print(response[:50])  # first 50 bytes
