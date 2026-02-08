from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        print(f"GET {self.path}")
        
        has_async = any('async' in v.lower() 
                       for values in query.values() 
                       for v in values)
        
        if has_async:
            response = "<html><title>Hello from search text:42</title><body>body text..</body></html>"
            print("  Found 'async'")
        else:
            response = "<html><title>Hello from webapp</title><body>body text..</body></html>"
            print("  No 'async'")
        
        self.send_response(200)
        self.end_headers()
        self.wfile.write(response.encode())

    def log_message(self, *args):
        pass

if __name__ == '__main__':
    print("Server running on http://127.0.0.1:12345")
    HTTPServer(('127.0.0.1', 12345), Handler).serve_forever()