
import socket

ip = input("Enter IP address: ")
port = int(input("Enter port number: "))

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(3)

result = s.connect_ex((ip, port))

if result == 0:
    print("Port", port, "is OPEN")
else:
    print("Port", port, "is CLOSED")

s.close()
