import importlib.util
import tempfile
import threading
import unittest
from pathlib import Path
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
spec = importlib.util.spec_from_file_location('preview', Path(__file__).with_name('avvia-collaudo-locale.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

class Tests(unittest.TestCase):
    def test_hash_and_exclusions(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/'index.html').write_bytes(b'<html>ok</html>')
            (root/'secret.txt').write_bytes(b'private')
            manifest={'index.html':m.blob_sha(b'<html>ok</html>')}
            self.assertEqual(m.verified_files(root,manifest),{'/index.html':b'<html>ok</html>'})
            (root/'index.html').write_bytes(b'altered')
            with self.assertRaises(ValueError): m.verified_files(root,manifest)
            (root/'index.html').unlink()
            with self.assertRaises(OSError): m.verified_files(root,manifest)
    def test_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/'real').write_bytes(b'foo'); (root/'index.html').symlink_to(root/'real')
            with self.assertRaises(ValueError): m.verified_files(root,{'index.html':m.blob_sha(b'foo')})
    def test_http(self):
        s=ThreadingHTTPServer(('127.0.0.1',0),m.handler_for({'/index.html':b'html','/dati/indice-ricerca.json':b'[]'}))
        t=threading.Thread(target=s.serve_forever,daemon=True); t.start()
        def request(path,method='GET',headers={}):
            c=HTTPConnection('127.0.0.1',s.server_port); c.request(method,path,headers=headers)
            r=c.getresponse(); result=(r.status,dict(r.getheaders()),r.read()); c.close(); return result
        try:
            status,headers,body=request('/')
            self.assertEqual((status,body),(200,b'html'))
            self.assertIn('noindex',headers['X-Robots-Tag'])
            self.assertEqual(request('/index.html','HEAD')[2],b'')
            self.assertEqual(request('/dati/indice-ricerca.json')[2],b'[]')
            self.assertIn(b'Disallow: /',request('/robots.txt')[2])
            for path in ('/.git/config','/scripts/test.py','/dati/fonti-rassegna.json','/../index.html','/%2e%2e/index.html','/assets/'):
                self.assertEqual(request(path)[0],404)
            self.assertEqual(request('/',headers={'Host':'external.invalid'})[0],403)
            self.assertEqual(request('/','POST')[0],501)
        finally:
            s.shutdown(); s.server_close(); t.join()

if __name__ == '__main__': unittest.main()
