from .TrieNode import TrieNode

class Router:
    def __init__(self):
        self.root = TrieNode()


    def add(self, method :str, path, func : function):
        curr = self.root

        
        paths = path.split("/")[1: ]
        for path in paths:
            if path not in curr.children:
                curr.children[path] = TrieNode(path)
                
            curr = curr.children[path]
        
        curr.func = func


    def find(self, path):
        curr = self.root
        paths = path.split("/")[1: ]

        for path in paths:
            if path in curr.children:
                curr = curr.children[path]
            else:
                raise Exception("Path not found 404")
        if curr.func:
            return curr.func
        raise Exception("Path not found 404")
                


