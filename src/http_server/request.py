class Request:


    def __init__(self, recv: bytes):

        
        self.recv = recv.decode()
        for i, char in enumerate(self.recv):

            if(self.recv[i:i+4] == "\r\n\r\n"):
                self.header :str = self.recv[:i]
                self.body :str = self.recv[i+4:]
                break
        else:
            print("!!!!!!!! BAD REQUEST !!!!!!!!")


        
        # print(self.header)
        # print("##################################################")
        # print(self.body)
        lines = self.header.split("\r\n")

        method_path_httpVersion = lines.pop(0).split()
        self.method = method_path_httpVersion[0]
        self.path = method_path_httpVersion[1]
        self.httpVersion = method_path_httpVersion[2]

        self.parsedHeaders = {}
        for line in lines:
            if "Host:" in line:
                self.host = line.split()[1]
                print(self.host)
            #self.parsedHeaders.update
            key = line.split(":", 1)[0].strip().lower()
            value = line.split(":", 1)[1].strip()
            self.parsedHeaders.update({key: value})
            
        #     print(line)
        # print(self.parsedHeaders)
        # print(self.path)


