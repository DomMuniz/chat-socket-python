import socket
import threading


class ChatServer:
    def __init__(self, host='127.0.0.1', port=5555):
        self.host = host
        self.port = port
        self.clients = {}
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def start(self):
        self.server.bind((self.host, self.port))
        self.server.listen()
        print("Servidor iniciado...")

        try:
            while True:
                client_socket, addr = self.server.accept()
                threading.Thread(
                    target=self.handle_new_client,
                    args=(client_socket, addr),
                    daemon=True
                ).start()
        except KeyboardInterrupt:
            print("\nServidor encerrado.")
        finally:
            self.server.close()

    def handle_new_client(self, client_socket, addr):
        client_socket.send("Digite seu nickname: ".encode('utf-8'))
        nickname = client_socket.recv(1024).decode('utf-8').strip()

        self.clients[client_socket] = nickname
        print(f"{nickname} conectado de {addr}")

        self.broadcast(f"[SYSTEM] {nickname} entrou no chat.\n".encode())

        self.handle_client(client_socket)

    def handle_client(self, client_socket):
        nickname = self.clients[client_socket]

        while True:
            try:
                message = client_socket.recv(1024)
                if not message:
                    break

                formatted = f"{nickname}: {message.decode('utf-8')}"
                self.broadcast(formatted.encode())

            except:
                break

        self.disconnect_client(client_socket)

    def broadcast(self, message):
        disconnected_clients = []

        for client in list(self.clients):
            try:
                client.send(message)
            except:
                disconnected_clients.append(client)

        # Remove após terminar o loop
        for client in disconnected_clients:
            self.remove_client(client)

    def remove_client(self, client_socket):
        nickname = self.clients.get(client_socket)

        if nickname:
            print(f"{nickname} desconectado por erro.")

            client_socket.close()
            self.clients.pop(client_socket, None)



    def disconnect_client(self, client_socket):
        nickname = self.clients.get(client_socket)

        if nickname:
            print(f"{nickname} saiu do chat.")

            client_socket.close()
            self.clients.pop(client_socket, None)

            # Aqui pode fazer broadcast porque não está dentro de outro broadcast
            self.broadcast(f"[SYSTEM] {nickname} saiu do chat.\n".encode())


if __name__ == "__main__":
    server = ChatServer()
    server.start()