#!/usr/bin/env python3
"""Serve the local CampusEats page for a repeatable browser Network-panel exercise."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os
import time

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        # A small, intentional delay makes the API call easy to identify as the slowest resource.
        if self.path.split('?', 1)[0] == '/api/menu.json':
            time.sleep(0.22)
        return super().do_GET()

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, max-age=0')
        self.send_header('Pragma', 'no-cache')
        super().end_headers()

if __name__ == '__main__':
    address = ('127.0.0.1', 8765)
    print(f'CampusEats demo running at http://{address[0]}:{address[1]}/')
    print('Press Ctrl+C to stop.')
    ThreadingHTTPServer(address, Handler).serve_forever()
