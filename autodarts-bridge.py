"""Brücke zwischen Autodarts und dem Dartmanager (Windows-PC am Board).

Start:  Doppelklick auf diese Datei  (oder: python autodarts-bridge.py)
Dann im Browser AUF DIESEM PC öffnen:  http://localhost:3181

- Liefert die App-Dateien aus diesem Ordner aus (nur die App-Dateien, sonst nichts).
- Reicht /ad/api/state an den Autodarts-Board-Manager (http://127.0.0.1:3180) weiter.
- Datenschutz: nur auf diesem PC erreichbar (127.0.0.1), nicht im Heimnetz und nicht im Internet.
  Andere Webseiten dürfen die Würfe nicht mitlesen (keine Freigabe für fremde Seiten).
- Anderer Board-Manager:  python autodarts-bridge.py http://192.168.1.50:3180
Nur Python 3 nötig, keine Zusatzpakete. Beenden mit Strg+C oder Fenster schließen.
"""
import http.server, os, sys, urllib.request, re

ZIEL = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:3180").rstrip("/")
if not re.match(r"^http://[A-Za-z0-9.\-]+(:\d+)?$", ZIEL):
    sys.exit("Ungültige Adresse des Board-Managers: " + ZIEL)
PORT = 3181
ORDNER = os.path.dirname(os.path.abspath(__file__))
ERLAUBT = {"/": "index.html", "/index.html": "index.html", "/sw.js": "sw.js", "/manifest.webmanifest": "manifest.webmanifest",
           "/icon-180.png": "icon-180.png", "/icon-192.png": "icon-192.png", "/icon-512.png": "icon-512.png"}
TYPEN = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".webmanifest": "application/manifest+json",
         ".png": "image/png", ".woff2": "font/woff2", ".json": "application/json"}

class Bruecke(http.server.BaseHTTPRequestHandler):
    server_version = "Dartmanager-Bruecke"
    sys_version = ""

    def log_message(self, *a):
        pass

    def antwort(self, code, daten, typ):
        self.send_response(code)
        self.send_header("Content-Type", typ)
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Content-Length", str(len(daten)))
        self.end_headers()
        self.wfile.write(daten)

    def do_GET(self):
        pfad = self.path.split("?")[0]
        # Nur Anfragen an localhost annehmen (Schutz gegen DNS-Rebinding)
        host = (self.headers.get("Host") or "").split(":")[0]
        if host not in ("localhost", "127.0.0.1"):
            return self.antwort(403, b"Nicht erlaubt", "text/plain; charset=utf-8")
        if pfad == "/ad/api/state":
            try:
                with urllib.request.urlopen(ZIEL + "/api/state", timeout=2) as r:
                    daten = r.read(2_000_000)
                return self.antwort(200, daten, "application/json")
            except Exception:
                return self.antwort(502, b'{"fehler": "Board-Manager nicht erreichbar"}', "application/json")
        datei = ERLAUBT.get(pfad)
        if not datei and re.match(r"^/fonts/[a-z0-9\-]+\.woff2$", pfad):
            datei = pfad[1:]
        if not datei:
            return self.antwort(404, b"Nicht gefunden", "text/plain; charset=utf-8")
        voll = os.path.join(ORDNER, datei)
        if not os.path.isfile(voll):
            return self.antwort(404, b"Nicht gefunden", "text/plain; charset=utf-8")
        with open(voll, "rb") as f:
            daten = f.read()
        self.antwort(200, daten, TYPEN.get(os.path.splitext(datei)[1], "application/octet-stream"))

    def do_POST(self):
        self.antwort(405, b"Nicht erlaubt", "text/plain; charset=utf-8")
    do_PUT = do_DELETE = do_OPTIONS = do_POST

print(f"Dartmanager: http://localhost:{PORT}   (Autodarts: {ZIEL})")
print("Nur auf diesem PC erreichbar. Fenster offen lassen, solange du spielst.")
http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Bruecke).serve_forever()
