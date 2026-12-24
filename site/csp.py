"""Allow the pages' inline scripts in public/_headers by their hashes. Run after editing a script: python3 csp.py"""
import base64, hashlib, pathlib, re

public = pathlib.Path(__file__).parent / "public"
scripts = [s for page in sorted(public.glob("*.html")) for s in re.findall(r"<script>(.*?)</script>", page.read_text(), re.S)]
hashes = " ".join(f"'sha256-{base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()}'" for s in scripts)
headers = public / "_headers"
headers.write_text(re.sub(r"script-src [^;]*;", f"script-src {hashes};", headers.read_text()))
print(hashes)
