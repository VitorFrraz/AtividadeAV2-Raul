# Importa o módulo socket
from socket import *
import sys 

# Cria o socket TCP
serverSocket = socket(AF_INET, SOCK_STREAM)


# Prepara a porta (Fill in start)

serverPort = 6789
serverSocket.bind(('', serverPort))
serverSocket.listen(1)
# -----------------------------------------------------

while True:
    print('Ready to serve...')
    
   
    # Aceitar conexão (Fill in start)
   
    connectionSocket, addr = serverSocket.accept()

    try:
        
        # Recebe pedido (Fill in start)
        
        message = connectionSocket.recv(1024).decode()
       

        filename = message.split()[1]
        f = open(filename[1:]) 
        
        
        # Ler o arquivo (Fill in start)
        
        outputdata = f.read()
        

       
        # Envia Cabeçalho OK (Fill in start)
       
        # Avisa o navegador que o arquivo foi encontrado (Código 200)
        connectionSocket.send("HTTP/1.1 200 OK\r\n\r\n".encode())
        

        # Envia o conteúdo do arquivo ao cliente
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
        
        connectionSocket.send("\r\n".encode())
        connectionSocket.close()

    except IOError:
      
        # Erro 404 (Fill in start)
        # Avisa o navegador que deu erro (Código 404)
        connectionSocket.send("HTTP/1.1 404 Not Found\r\n\r\n".encode())
        connectionSocket.send("<html><body><h1>404 Not Found</h1></body></html>".encode())
       

        
        # Fechar conexão do erro (Fill in start)
       
        connectionSocket.close()

serverSocket.close()
sys.exit()