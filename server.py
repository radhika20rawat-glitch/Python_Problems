
import socket
import threading

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 12345))
server.listen()

clients = []

def broadcast(message, sender):
    for client in clients:
        if client != sender:
            client.send(message)

def handle_client(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message, client)
        except:
            clients.remove(client)
            client.close()
            break

print("Chat Server Started...")

while True:
    client, address = server.accept()
    clients.append(client)
    print("Connected:", address)

    thread = threading.Thread(target=handle_client, args=(client,))
    thread.start()
