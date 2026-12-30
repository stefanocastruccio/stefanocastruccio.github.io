"""Combine src/ into one self-contained index.html. Run: python3 build.py"""
import base64, os, pathlib, re
root = pathlib.Path(__file__).parent; src = root / "src"
read = lambda n: (src / n).read_text(encoding="utf-8")
css = read("style.css").replace("/*FONT*/", base64.b64encode((src / "f.woff2").read_bytes()).decode())
js = read("site.js")
if not os.environ.get("TEST"):  # drop the test hooks from the published file
    js = re.sub(r"(?m)^window\.__.*\}$", "}", js)
page = read("page.html").replace("/*CSS*/", css).replace("/*COAST*/", read("coast.json")).replace("/*STREETS*/", read("streets.json")).replace("/*SF*/", read("sf.json")).replace("/*SAUDI*/", read("saudi.json")).replace("/*PLACES*/", read("places.json")).replace("/*JS*/", js).replace("/*SATS*/", read("online.json"))
page = re.sub(r'src="(photos/[^"]+)"', lambda m: 'src="data:image/' + m[1].rsplit(".")[-1].replace("jpg", "jpeg") + ';base64,' + base64.b64encode((src / m[1]).read_bytes()).decode() + '"', page)
(root / "index.html").write_text(page, encoding="utf-8")
print(len(page) // 1024, "KB")
