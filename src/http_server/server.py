import socket
# from http_server.request import Request
from .request import Request
from .response import Response
from .router import Router


class Server:

    def __init__(self):
        self.soc: socket.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)       
        self.router: Router = Router()

    def set_404_handler(self, func: Callable):
        self.not_found_handler = func

    def listen(self, host = '127.0.0.1', port = 80):     
        self.soc.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) 
        self.soc.bind((host, port))
        self.soc.listen(1)
        conn, addr = self.soc.accept()
        with conn:
            print('Connected by', addr)
            recv = conn.recv(1460)
            request : Request = Request(recv)
            response = Response()

            try:
                handler = self.router.find(request.path)
            except Exception:
                 handler = self.not_found_handler
    
            handler(request, response)

            conn.sendall(response.responseStructer())

server = Server()
