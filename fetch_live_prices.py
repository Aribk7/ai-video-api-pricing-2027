#!/usr/bin/env python3
"""Fetch live 2027 AI video, image & audio API prices from https://api.revana.si/v1/models (no API key required)."""
import json, urllib.request
data = json.loads(urllib.request.urlopen("https://api.revana.si/v1/models", timeout=20).read().decode("utf-8"))
models = data.get("data") or data.get("models") or []
print(f"Live models: {len(models)}")
for m in models[:25]:
    print(f"  {m.get('id',''):30s} | {str(m.get('kind','')):6s} | {m.get('price')}")
