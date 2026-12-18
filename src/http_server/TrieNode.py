class TrieNode:
    def __init__(self, value = ""):
        self.children : dict = {}
        self.value : str = ""
        self.func : function
