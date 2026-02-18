import socket
import threading


class ChatClient:
    def __init__(self, host, port, nickname, message_callback):
        self.host = host
        self.port = port
        self.nickname = nickname
        self.message_callback = message_callback
        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def connect(self):
        self.client.connect((self.host, self.port))
        self.client.recv(1024)  # recebe pedido de nickname
        self.client.send(self.nickname.encode())

        threading.Thread(target=self.receive_messages, daemon=True).start()

    def receive_messages(self):
        while True:
            try:
                message = self.client.recv(1024).decode('utf-8')
                self.message_callback(message)
            except:
                self.client.close()
                break

    def send_message(self, message):
        self.client.send(message.encode())

    def disconnect(self):
        self.client.close()