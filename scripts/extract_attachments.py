from pathlib import Path
import re
import base64
import html

source = Path("loot/ctz-extracted/Journal.ctd")
text = source.read_text(errors="ignore")

matches = re.findall(
    r'<encoded_png[^>]*filename="([^"]+)"[^>]*>(.*?)</encoded_png>',
    text,
    flags=re.S
)

for filename, data in matches:
    filename = html.unescape(filename)
    data = "".join(data.split())
    raw = base64.b64decode(data)

    output = Path("loot") / Path(filename).name
    output.parent.mkdir(exist_ok=True)
    output.write_bytes(raw)

    print("[+] Extracted:", output)
    print("[+] Size:", len(raw), "bytes")

if not matches:
    print("[-] No embedded attachments found")
