"""Descarga imagenes promocionales oficiales de Steam que el blog necesita.
Busca rutas assets/img/steam-APPID-TIPO.jpg (TIPO = header o shotN) en los .html
y en .github/image-requests.txt, y descarga las que falten desde la API publica de Steam."""
import json, pathlib, re, urllib.request

UA = {"User-Agent": "codexludus-blog-bot"}
PAT = re.compile(r"assets/img/steam-(\d+)-(header|shot\d+)\.jpg")
root = pathlib.Path(".")

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read()

wanted = set()
for f in list(root.rglob("*.html")) + [root / ".github/image-requests.txt"]:
    if f.exists():
        wanted.update(PAT.findall(f.read_text(encoding="utf-8", errors="ignore")))

cache = {}
for appid, kind in sorted(wanted):
    dest = root / f"assets/img/steam-{appid}-{kind}.jpg"
    if dest.exists():
        continue
    if appid not in cache:
        cache[appid] = json.loads(get(f"https://store.steampowered.com/api/appdetails?appids={appid}&l=spanish"))[appid]["data"]
    data = cache[appid]
    url = data["header_image"] if kind == "header" else data["screenshots"][int(kind[4:])]["path_full"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(get(url))
    print("OK", dest, dest.stat().st_size)
