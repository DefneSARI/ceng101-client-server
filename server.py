import socket
IP="127.0.0.1" #address, string
Port=5000 #number, int
server_socket=socket.socket(socket.AF_INET, socket.SOCK_STREAM)#newsocket=socket.socket(...) and (1. , 2.)=> 1.= Which address type should I use? 2.= How will I communicate?
server_socket.bind((IP, Port)) #connects the socket to the address
server_socket.listen() #listen to the socket 
print(f"Server is listening on {IP}:{Port}...") #Sunucu 127.0.0.1:5000 adresinde dinliyor...
client_socket, client_address = server_socket.accept() #Accepts the client connection.
print(f" Connection received: {client_address}")
client_socket.send("Welcome to the addition server!".encode())
client_socket.recv(1024)
client_socket.send("Enter the first number:".encode())
num1=client_socket.recv(1024).decode()
client_socket.send("Enter the second number:".encode())
num2=client_socket.recv(1024).decode()
total=int(num1) + int(num2)
client_socket.send(str(total).encode())
print(f"Received numbers: {num1} and {num2}-> Result: {total}")
client_socket.close() 
server_socket.close()
print("Client connection closed.")
      


  
