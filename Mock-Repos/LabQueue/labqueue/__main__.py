"""Optional, local-only HTTP adapter for manual practice."""
import json
from http import HTTPStatus
from wsgiref.simple_server import make_server

from .api import API
from .store import connect


def application(api):
    def handle(env, start_response):
        try:
            size = int(env.get("CONTENT_LENGTH") or 0)
            if not 0 <= size <= 65536:
                raise ValueError
            body = json.loads(env["wsgi.input"].read(size)) if size else None
        except (ValueError, UnicodeError):
            status, response = 400, {"error": "invalid_body"}
        else:
            status, response = api.request(env["REQUEST_METHOD"], env["PATH_INFO"], body)
        data = json.dumps(response).encode("utf-8")
        start_response(f"{status} {HTTPStatus(status).phrase}", [
            ("Content-Type", "application/json"), ("Content-Length", str(len(data)))
        ])
        return [data]
    return handle


if __name__ == "__main__":
    db = connect()
    try:
        with make_server("127.0.0.1", 8765, application(API(db))) as server:
            print("LabQueue at http://127.0.0.1:8765 | Ctrl+C to stop")
            server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        db.close()
