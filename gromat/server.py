"""Local web server for the Gromat desktop-style interface."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
from .core import Gromat
from .settings import GromatSettings

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
settings = GromatSettings.load(ROOT / "gromat_settings.json")
assistant = Gromat(settings=settings)

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB), **kwargs)

    def _json(self, status, payload):
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        if length > 64_000:
            return self._json(413, {"error": "Request too large"})
        try:
            payload = json.loads(self.rfile.read(length) or b"{}")
        except (ValueError, UnicodeDecodeError):
            return self._json(400, {"error": "Invalid JSON"})
        if self.path == "/api/chat":
            message = payload.get("message", "")
            if not isinstance(message, str):
                return self._json(400, {"error": "message must be a string"})
            return self._json(200, {"reply": assistant.chat(message)})
        if self.path == "/api/settings":
            allowed = {"mode", "tone", "humor", "response_length", "memory_enabled", "model_path"}
            for key, value in payload.items():
                if key in allowed and hasattr(settings, key):
                    setattr(settings, key, value)
            settings.save(ROOT / "gromat_settings.json")
            assistant.settings = settings
            assistant.model = None
            if settings.model_path:
                from .model import LocalModel
                assistant.model = LocalModel(settings.model_path)
            return self._json(200, {"saved": True})
        return self._json(404, {"error": "Not found"})

    def log_message(self, format, *args):
        print("[Gromat]", format % args)

def main():
    print("Gromat is starting: http://127.0.0.1:8765")
    ThreadingHTTPServer(("127.0.0.1", 8765), Handler).serve_forever()

if __name__ == "__main__":
    main()
