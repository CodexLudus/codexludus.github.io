"""Descarga las imagenes que el blog necesita: promocionales oficiales de tiendas y fotos libres de Wikimedia Commons.
Busca rutas assets/img/steam-APPID-TIPO.jpg (TIPO = header o shotN) en los .html
y en .github/image-requests.txt, y descarga las que falten desde la API publica de Steam."""
import json, pathlib, re, urllib.request

UA = {"User-Agent": "codexludus-blog-bot/1.0 (https://codexludus.github.io)"}
PAT = re.compile(r"assets/img/steam-(\d+)-(header|shot\d+)\.jpg")
root = pathlib.Path(".")

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read()

wanted = set()
for f in list(root.rglob("*.html")) + [root / ".github/image-requests.txt"]:
    if f.exists():
        wanted.update(PAT.findall(f.read_text(encoding="utf-8", errors="ignore")))

# Imagenes de tiendas oficiales por URL directa: lineas "url: assets/img/NOMBRE URL"
OFICIALES = ("https://image.api.playstation.com/", "https://assets.nintendo.com/", "https://store-images.s-microsoft.com/",
             "https://www.nintendo.com/eu/media/", "https://img-eshop.cdn.nintendo.net/", "https://upload.wikimedia.org/")
req = root / ".github/image-requests.txt"
if req.exists():
    for line in req.read_text().splitlines():
        if line.startswith("url: "):
            dest, url = line[5:].split()
            dest = root / dest
            if dest.exists() or not url.startswith(OFICIALES) or not str(dest).startswith("assets/img/"):
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            try:
                dest.write_bytes(get(url))
                print("OK", dest, dest.stat().st_size)
            except Exception as e:
                print("ERROR", url, e)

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
