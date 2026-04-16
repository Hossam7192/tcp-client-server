import socket
import time
import random

HOST = "127.0.0.1"
PORT = 12345

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

while True:
    temperature = round(random.uniform(20.0, 30.0), 1)
    message = f"Temperature: {temperature} C"
    
    client.send(message.encode())
    print("Sent:", message)
    
    time.sleep(5)