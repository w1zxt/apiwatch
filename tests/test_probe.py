import unittest
from http.server import HTTPServer,BaseHTTPRequestHandler
from threading import Thread
from apiwatch.probe import probe

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200);self.end_headers();self.wfile.write(b'{"ready":true}')

class ProbeTests(unittest.TestCase):
    def test_json(self):
        server=HTTPServer(('127.0.0.1',0),Handler)
        thread=Thread(target=server.serve_forever);thread.start()
        try:
            url=f'http://127.0.0.1:{server.server_port}'
            self.assertTrue(probe({'url':url,'json_key':'ready','json_value':True})['ok'])
            self.assertFalse(probe({'url':url,'status':201})['ok'])
        finally:
            server.shutdown();thread.join();server.server_close()
