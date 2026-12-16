"""Brücke zwischen Autodarts und dem Trainings-Zähler (Windows-PC am Board).

Start:  python autodarts-bridge.py        (im Ordner mit index.html)
Dann im Browser auf diesem PC öffnen:  http://localhost:3181

- Liefert die App-Dateien aus diesem Ordner aus.
- Reicht /ad/api/state an den Autodarts-Board-Manager (http://127.0.0.1:3180) weiter.
  So kann die App die Würfe lesen, ohne dass der Browser sie wegen fremder Adresse blockiert.
- Andere Board-Manager-Adresse:  python autodarts-bridge.py http://192.168.1.50:3180
Nur Python 3 nötig, keine Zusatzpakete. Beenden mit Strg+C.
"""
import http.server, os, sys, urllib.request

ZIEL = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:3180").rstrip("/")
PORT = 3181
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class Bruecke(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.end_headers()

    def do_GET(self):
        if self.path.startswith("/ad/"):
            try:
                with urllib.request.urlopen(ZIEL + self.path[3:], timeout=2) as r:
                    daten = r.read()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(daten)
            except Exception as e:
                self.send_response(502)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(('{"fehler": "Board-Manager nicht erreichbar: %s"}' % str(e).replace('"', "'")).encode())
            return
        super().do_GET()

print(f"Trainings-Zähler: http://localhost:{PORT}   (Autodarts: {ZIEL})")
http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Bruecke).serve_forever()
