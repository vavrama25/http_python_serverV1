from .server import Server
from .router import Router
from .response import Response
from socket import socket

server = Server()

def home(req, res: Response):
    res.status(500)
    res.send("<h1>Home</h1>")

def test(req, res: Response):
    res.status(200)
    res.send("<h1>Test</h1>")

def page_404(req, res: Response):
    res.status(404)
    res.send("<h1>404 Not Found</h1>")


server.router.add("GET", "/", home)
server.router.add("GET", "/test", test)
server.set_404_handler(page_404)




server.listen(port=80)
