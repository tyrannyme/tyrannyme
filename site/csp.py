"""Allow the page's one inline script in public/_headers by its hash. Run after editing the script: python3 csp.py"""
import base64, hashlib, pathlib, re

public = pathlib.Path(__file__).parent / "public"
script = re.search(r"<script>(.*?)</script>", (public / "index.html").read_text(), re.S)[1]
digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
headers = public / "_headers"
headers.write_text(re.sub(r"script-src 'sha256-[^']*'", f"script-src 'sha256-{digest}'", headers.read_text()))
print(digest)
