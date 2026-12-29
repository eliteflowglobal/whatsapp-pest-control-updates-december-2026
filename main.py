import os
from http.server import SimpleHTTPRequestHandler, HTTPServer
port = int(os.environ.get('PORT', '8000'))
HTTPServer(('0.0.0.0', port), SimpleHTTPRequestHandler).serve_forever()
