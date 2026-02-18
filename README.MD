# 💬 Chat Cliente-Servidor com Sockets em Python

Aplicação de chat em tempo real desenvolvida em Python utilizando sockets TCP, arquitetura cliente-servidor, programação orientada a objetos e interface gráfica com Tkinter.

O projeto foi desenvolvido com foco em explorar conceitos de redes, concorrência, organização arquitetural e boas práticas de separação de responsabilidades.

---

## 🚀 Funcionalidades

- Conexão de múltiplos clientes simultaneamente
- Identificação por nickname
- Mensagens de entrada e saída do chat
- Broadcast de mensagens em tempo real
- Interface gráfica com Tkinter
- Diferenciação visual de:
  - Mensagens do sistema
  - Mensagens do próprio usuário
  - Mensagens de outros usuários
- Encerramento seguro de conexões
- Tratamento de erros e condições de corrida

---

## Arquitetura do Projeto

chat-socket-python/
│

├── server/

│ └── server.py

│

├── client/

│ ├── client_core.py

│ └── client_gui.pyw

│

└── README.md


### 🔹 Servidor

- Classe `ChatServer`
- Gerencia conexões
- Controla nicknames
- Realiza broadcast
- Trata desconexões
- Evita recursão infinita e problemas de concorrência

### 🔹 Cliente

- Classe `ChatClient` (camada de comunicação)
- Classe `ChatGUI` (interface gráfica)
- Separação entre lógica de rede e camada visual

---

## 🧠 Conceitos Aplicados

- Programação em rede (TCP/IP)
- Sockets em Python
- Arquitetura Cliente-Servidor
- Programação Orientada a Objetos (POO)
- Concorrência com `threading`
- Gerenciamento de recursos compartilhados
- Tratamento de exceções
- Design com separação de responsabilidades (SRP)

---

## Como Executar

### Inicie o servidor

```bash
python server/server.py

### Inicie o cliente

python client/client_gui.pyw

### Autor

Desenvolvido por Dominique Muniz
Projeto para fins de estudo e portfólio.
