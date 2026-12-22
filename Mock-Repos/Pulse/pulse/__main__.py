"""Replay the local support team's sample requests."""
import json
from pathlib import Path

from .api import API

api = API()
source = Path(__file__).with_name("sample.json")
for request in json.loads(source.read_text(encoding="utf-8")):
    status, body = api.request(**request)
    print(request["method"], request["path"], status, json.dumps(body))
