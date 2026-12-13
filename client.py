
import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 12345))

name = input("Enter your name: ")

def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            print(message)
        except:
            break

def send():
    while True:
        message = input()
        client.send(f"{name}: {message}".encode())

threading.Thread(target=receive).start()
send()
