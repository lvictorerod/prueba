#!/usr/bin/env python3
"""Serve "hello world!" at GET /hello, on this machine only."""
import http.server

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.partition("?")[0] != "/hello":
            self.send_error(404)
            return
        body = b"hello world!"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

def make_server(port=8765):
    return http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler)

def main():
    with make_server() as server:
        print(f"http://127.0.0.1:{server.server_port}/hello (Ctrl+C to stop)", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    main()
