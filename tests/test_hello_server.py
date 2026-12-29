import pathlib, sys, threading, unittest, urllib.error, urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import hello_server

class HelloServerTest(unittest.TestCase):
    def setUp(self):
        server = hello_server.make_server(port=0)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.url = f"http://127.0.0.1:{server.server_port}"
        # Ignore proxy variables: the request must stay on this machine.
        self.open = urllib.request.build_opener(urllib.request.ProxyHandler({})).open

    def test_hello_answers_plain_text(self):
        with self.open(self.url + "/hello", timeout=5) as r:
            self.assertEqual((r.status, r.read()), (200, b"hello world!"))
            self.assertEqual(r.headers["Content-Type"], "text/plain; charset=utf-8")

    def test_query_string_is_ignored(self):
        with self.open(self.url + "/hello?name=test", timeout=5) as r:
            self.assertEqual((r.status, r.read()), (200, b"hello world!"))

    def test_other_paths_are_not_found(self):
        for path in ("/", "/hello/x"):
            with self.subTest(path=path):
                with self.assertRaises(urllib.error.HTTPError) as caught:
                    self.open(self.url + path, timeout=5)
                self.addCleanup(caught.exception.close)
                self.assertEqual(caught.exception.code, 404)

if __name__ == "__main__":
    unittest.main()
