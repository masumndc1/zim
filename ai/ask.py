#!/usr/bin/env python3
import json
import sys
import urllib.parse
import urllib.request

q = " ".join(sys.argv[1:])
if not q:
    sys.exit("Usage: ask.py your question")

url = "http://127.0.0.1:8888/search?" + urllib.parse.urlencode(
    {"q": q, "format": "json"}
)
with urllib.request.urlopen(url, timeout=30) as r:
    results = json.load(r)["results"][:4]

text = "\n\n".join(
    f"[{i}] {x['title']}\n{x.get('content', '')[:500]}\n{x['url']}"
    for i, x in enumerate(results, 1)
)

prompt = (
    f"Answer the question using only these search results. "
    f"Cite them as [1], [2].\n\n{text}\n\nQuestion: {q}"
)

body = json.dumps({"model": "llama3.2:1b", "prompt": prompt, "stream": False}).encode()
req = urllib.request.Request(
    "http://127.0.0.1:11434/api/generate", body, {"Content-Type": "application/json"}
)
with urllib.request.urlopen(req, timeout=600) as r:
    print(json.load(r)["response"])

print("\nSources:")
for i, x in enumerate(results, 1):
    print(f"[{i}] {x['url']}")
