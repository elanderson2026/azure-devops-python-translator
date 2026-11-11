import json
import os
from urllib.request import Request, urlopen

key = os.environ.get("TRANSLATOR_KEY")
if not key:
    raise SystemExit("TRANSLATOR_KEY is missing")

text = "Hello, how are you?"
url = "https://api.cognitive.microsofttranslator.com/translate?api-version=3.0&to=es"

request = Request(
    url,
    data=json.dumps([{"Text": text}]).encode("utf-8"),
    headers={
        "Ocp-Apim-Subscription-Key": key,
        "Content-Type": "application/json",
    },
    method="POST",
)

with urlopen(request, timeout=30) as response:
    result = json.load(response)

print("English:", text)
print("Spanish:", result[0]["translations"][0]["text"])