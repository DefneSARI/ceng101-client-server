Defne SARI 250444013

Two separate terminals are used. First, we opened the terminal for "python server.py", followed by the terminal for "python client.py." It asked us to enter two numbers; we entered them into the system, and the system performed the addition and displayed the result on the screen.

1. bind: binds the server socket to a specific IP address and port.

listen: The socket starts listening and becomes ready to accept incoming connection requests.

accept: Accepts the incoming client's connection, pauses the program until a connection arrives, and uses a new socket (client) to communicate with that client.

2\. As we tested in our first experiment while recording the video, when python client.py is run without running python server.py first, it gives the following error: ConnectionRefusedError: \[WinError 10061] No connection could be made because the target machine actively refused it.

3\. As we did in the 2nd experiment, first "python server.py" is started, second "python client.py" is run but no number is entered, and third "python client.py" is run. The 3rd terminal prints "Connected to the server." and waits without receiving a message. Numbers are entered in the 2nd terminal and the 1st client finishes. The server does not accept a new connection and closes. The 3rd terminal gives an error: "ConnectionResetError: \[WinError 10054] An existing connection was forcibly closed by the remote host."

