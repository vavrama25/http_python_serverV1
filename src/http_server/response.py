

class Response:



    def __init__(self):
        resp_codes = {
            200: "OK",
            201: "Created",
            204: "No Content",

            301: "Moved Permanently",
            302: "Found",
            304: "Not Modified",

            400: "Bad Request",
            401: "Unauthorized",
            403: "Forbidden",
            404: "Not Found",
            405: "Method Not Allowed",
            409: "Conflict",
            422: "Unprocessable Entity",
            429: "Too Many Requests",

            500: "Internal Server Error",
            502: "Bad Gateway",
            503: "Service Unavailable",
            504: "Gateway Timeout",
        }

        self.status_code = 200
        self.body = ""


    def status(self, code: int):
        self.status = code

    def send(self, body: str):
        self.body = body

    def responseStructer(self):

        match self.status:
            case 200:
                status_message = "OK"
            case 500:
                status_message = "Bad request"
            case 404:
                status_message = "Not found"


        lenght = len(self.body)
        resp: str = f"""HTTP/1.1 {self.status} {status_message}\r
Content-Type: text/html\r
Content-Lenght: {lenght}\r
\r\n\r\n{self.body}"""
            
        return resp.encode()

########################
#* Route example 
#   **route** = {
#       "/",
#       "/page"
#       "/users"
#   }
#* Id example
#   {id} = int
#
#/**route**{id}
#
########################