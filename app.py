#!/bin/python3

from http.server import BaseHTTPRequestHandler, HTTPServer

class HelloHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)  # HTTP status 200 OK
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"Hello, World! from inside Docker ")

if __name__ == "__main__":
    # Run the server on port 8000
    server = HTTPServer(("0.0.0.0", 8000), HelloHandler)
    print("Server running on http://0.0.0.0:8000")
    server.serve_forever()
