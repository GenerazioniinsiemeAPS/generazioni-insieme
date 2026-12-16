#!/usr/bin/env python3
"""Anteprima locale, sola lettura, del candidato Excellence collaudato n. 97."""
import argparse
import hashlib
import mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

COMMIT = "143f3f71400d6d2007dd5e161d318c80b611db94"
# Impronte Git blob (SHA-1) dal tree del commit sopra; nessun contenuto privato.
MANIFEST = {
    "aprilia-si-racconta.html": "7ee69b7a04b44c35679e52c8cbfe9ba36de278ad",
    "archivio.html": "edf99cd3f30936cc846a74ebfb50a811910eb07b",
    "assets/copertina-pensare-aprilia.jpg": "e07d56192bd452342af9f39926c6a31dffd7bf56",
    "assets/copertina-societa-longevita.jpg": "42d9a8ea789c2868d0a0b87ee992c589439ba83c",
    "assets/fiorella-terrinoni.jpg": "a5c84eae234ffd393c7ee8e169d578321a4c6cbe",
    "assets/giancarlo-tesone.jpg": "a5c84eae234ffd393c7ee8e169d578321a4c6cbe",
    "assets/incontro-generazioni.png": "c4b5a900c4c5c8148fa8b8fce379a56ce6ea012c",
    "assets/incontro-generazioni.webp": "c930343b4922ddb3aacc53d2cfe969f7ce50677f",
    "assets/logo-istituzionale.jpg": "52e90101a1912e10a365ec6747818049943a74ea",
    "assets/logo-web.webp": "63d8c7e60dc3412c51ccf356541dc5b08ee209fa",
    "assets/logo.png": "80f672b7500b5088639f594efd9a450f7ed122df",
    "assets/massimo-di-franco.jpg": "a5c84eae234ffd393c7ee8e169d578321a4c6cbe",
    "assets/maurizio-pecatelli.jpg": "a5c84eae234ffd393c7ee8e169d578321a4c6cbe",
    "assets/maurizio-todaro.jpg": "a5c84eae234ffd393c7ee8e169d578321a4c6cbe",
    "assets/mondo.svg": "54abc41bf30aba160b5e104077f731adff2afa17",
    "assets/paolo-terrinoni.jpg": "3ceab87b80a1a4c1e5c6371f7f96794084a6c192",
    "assets/paolo-terrinoni.png": "e4ac1871cf10dbd2d90f1bdbdb6c772d7f582146",
    "assets/pietro-fazio.jpg": "100e9510b5ecef4d300b2c20b7ad83ac385c2c4a",
    "assets/portale.js": "c22604779f57ab896d03273fae685ef6f37c6107",
    "assets/presidente.png": "e4ac1871cf10dbd2d90f1bdbdb6c772d7f582146",
    "assets/site.js": "6c4b62ab219fdc3e94423b59a9d622d648d25e55",
    "assets/style.css": "6559a9aef1bbe84779b8909c4984f7c169bd4deb",
    "associazione.html": "4641e42cdb88dd0040b821f9d15a5e1dccb7dac5",
    "attivita.html": "aa3d8f3b0a268a722674ffee52a752b6d09134a6",
    "bandi.html": "040ca163bc396e646e73a6f2e30cba74af5d69f4",
    "cerca.html": "cd4d81d8d2f44be2e0f00b88ef7efd007f5be1ee",
    "collaborazioni.html": "20ee932902f47320d9cd551f4c404f27b9323734",
    "consiglio-direttivo.html": "ce13018afe4ebe79b57a4d8471ac197efc3cd6b9",
    "contatti.html": "969f7f9b015de0d276f1d8ca33662a85b48f611f",
    "dati/bandi-manuali.json": "fe51488c7066f6687ef680d6bfaa4f7768ef205c",
    "dati/bandi.json": "adad97fa9a9c30e5384532f3085490f7d903f8db",
    "dati/catalogo-pubblico.json": "e24ecc4d1fd747ccf73fa64307aaf9f94ab4d356",
    "dati/coordinate-sedi.json": "be29ff655666e432865fcb10bc683c4a82161658",
    "dati/indice-pagine.json": "6b5082d4b5adcfeecd30a6d7c029729e02606486",
    "dati/indice-ricerca.json": "5216335b188454639383827c73676158d92580c2",
    "dati/sedi.json": "31131dcfcb07eed72e4f8d65d607879b14b13534",
    "dati/sito.json": "17f8a7e486de4dca40692104f53ba2c5f03e90e1",
    "diventa-socio.html": "ef3f0c664b5461e1a3be1f8e72b0991cf8441af8",
    "documenti/statuto-generazioni-insieme-aps-2025.pdf": "5427d06808258e0e35ed81c21770a3bf411b9daa",
    "index.html": "a6ddbe29fe6f1acc47cc660426f73473850ee736",
    "intervista.html": "e9ec69347aac0345d3056e667a3b43cbd18b4355",
    "libri.html": "c7243795695ae68cf3884a7eb532e1c8a406afd7",
    "link-utili.html": "1b23a05b9c52b5b0cacc0bbb0dfc13d7dec306f7",
    "missione-valori.html": "5e9e68446c36012fc829c8fc0aac3b65e6b56ed7",
    "modulistica.html": "65d4b58a7a79bacf9c54fe2f33e0e6eec62682c5",
    "nel-mondo.html": "8f8cadbc026ecc76814b7ebcae59af6047121cc8",
    "partecipa.html": "fac7687e7372b03af47c048c818dd9a1e08fe010",
    "privacy.html": "efea515bdfaca7dc2d5a921ed3d77a2bca3645c4",
    "progettazione-europea.html": "c70bbe503bb0b8a1d41927ebf7895f799459df82",
    "redazione.html": "6f1a653a9c7dac5d3d2e500c6a90df9b7a913524",
    "sala-stampa.html": "50027841593ad6e9e347ca25eb20a5a071d191b6",
    "scrivici.html": "3aac5025c28f8ccacb8cb3162768049eb9c8108f",
    "sedi.html": "c25a1993ae8d3d17d1069ba0d1b08e1410ada0c3",
    "trasparenza.html": "9a8ff0147adaac7a0675c3594df434083c73203d",
    "volontariato.html": "58532fe1bea5b091ae463cf5285375b40106de12"
}
PDF = "documenti/statuto-generazioni-insieme-aps-2025.pdf"
PDF_SHA256 = "77270327212dbf3593af54a90a81e4033d180af90666a67b2f2c2894a20ad2ec"
TYPES = {".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8",
         ".js": "text/javascript; charset=utf-8", ".json": "application/json; charset=utf-8",
         ".svg": "image/svg+xml", ".pdf": "application/pdf", ".webp": "image/webp"}

def blob_sha(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()

def verified_files(root, manifest=MANIFEST):
    root = root.resolve(strict=True)
    files = {}
    for name, expected in manifest.items():
        path = root / name
        resolved = path.resolve(strict=True)
        if resolved != path or not resolved.is_relative_to(root) or not path.is_file():
            raise ValueError(f"Percorso non consentito: {name}")
        content = path.read_bytes()
        if blob_sha(content) != expected:
            raise ValueError(f"File diverso dal commit collaudato: {name}")
        if name == PDF and hashlib.sha256(content).hexdigest() != PDF_SHA256:
            raise ValueError("Impronta SHA256 originale statuto non valida")
        files["/" + name] = content
    return files

def handler_for(files):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.serve(True)

        def do_HEAD(self):
            self.serve(False)

        def serve(self, body):
            # Evita accessi via nomi di dominio diversi dal loopback locale.
            if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}":
                self.send_error(403)
                return
            try:
                url = urlsplit(self.path)
                if url.scheme or url.netloc:
                    raise ValueError("URL assoluto non consentito")
                path = unquote(url.path, errors="strict")
            except (ValueError, UnicodeError):
                self.send_error(400)
                return
            if path == "/":
                path = "/index.html"
            if path == "/robots.txt":
                data = b"User-agent: *\nDisallow: /\n"
                mime = "text/plain; charset=utf-8"
            elif path in files:
                data = files[path]
                mime = TYPES.get(Path(path).suffix.lower(), mimetypes.guess_type(path)[0] or "application/octet-stream")
            else:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("X-Robots-Tag", "noindex, nofollow, noarchive")
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")
            self.end_headers()
            if body:
                self.wfile.write(data)

    return Handler

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cartella", type=Path, help="Cartella estratta dello ZIP del commit 97")
    parser.add_argument("--verifica", action="store_true", help="Controlla impronte senza avviare il server")
    args = parser.parse_args()
    try:
        files = verified_files(args.cartella)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Verifica fallita: {exc}\n")
    print(f"Commit {COMMIT}: {len(files)} risorse integre. Nessuna modifica ai file.", flush=True)
    if args.verifica:
        return
    try:
        server = ThreadingHTTPServer(("127.0.0.1", 8765), handler_for(files))
    except OSError as exc:
        parser.exit(1, f"Server locale non avviato: {exc}\n")
    with server:
        print("Apri http://127.0.0.1:8765/ — SOLO COLLAUDO LOCALE. Ctrl+C per terminare.", flush=True)
        print("Non inserire dati reali, non inviare email e non seguire link esterni durante le prove.", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    main()
