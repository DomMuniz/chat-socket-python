import tkinter as tk
from tkinter import simpledialog
from client_core import ChatClient


class ChatGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Chat Socket - Python")

        self.chat_area = tk.Text(self.window, state='disabled')
        self.chat_area.pack(padx=10, pady=10)
        
        self.chat_area.tag_config("self", foreground="blue")
        self.chat_area.tag_config("system", foreground="green")
        
        self.msg_entry = tk.Entry(self.window)
        self.msg_entry.pack(fill='x', padx=10)
        self.msg_entry.bind("<Return>", self.send_message)

        nickname = simpledialog.askstring("Nickname", "Digite seu nickname:")
        self.client = ChatClient(
            host="127.0.0.1",
            port=5555,
            nickname=nickname,
            message_callback=self.display_message
        )
        self.client.connect()

        self.window.protocol("WM_DELETE_WINDOW", self.on_close)

    def display_message(self, message):
        self.chat_area.config(state='normal')

        # Mensagens do sistema
        if message.startswith("[SYSTEM]"):
            self.chat_area.insert('end', message, "system")

        # Mensagens do próprio usuário
        elif message.startswith(self.client.nickname + ":"):
            self.chat_area.insert('end', message, "self")

        # Mensagens de outros usuários
        else:
            self.chat_area.insert('end', message)

        self.chat_area.insert('end', "\n")
        self.chat_area.config(state='disabled')
        self.chat_area.see('end')

    def send_message(self, event=None):
        message = self.msg_entry.get()
        self.client.send_message(message)
        self.msg_entry.delete(0, 'end')

    def on_close(self):
        self.client.disconnect()
        self.window.destroy()

    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    gui = ChatGUI()
    gui.run()