"""Descarga imagenes promocionales oficiales (Steam) y las guarda en el repo.
Uso: python fetch_images.py LISTA SALIDA
LISTA: un id por linea con formato steam:APPID:header (o steam:APPID:shotN)."""
import json, sys, urllib.request, pathlib

UA = {"User-Agent": "codexludus-blog-bot"}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read()

lista, salida = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
salida.mkdir(parents=True, exist_ok=True)
for line in lista.read_text().split():
    src, appid, kind = line.split(":")
    if src != "steam":
        continue
    data = json.loads(get(f"https://store.steampowered.com/api/appdetails?appids={appid}&l=spanish"))[appid]["data"]
    if kind == "header":
        url = data["header_image"]
    else:
        url = data["screenshots"][int(kind.replace("shot", ""))]["path_full"]
    dest = salida / f"steam-{appid}-{kind}.jpg"
    dest.write_bytes(get(url))
    print("OK", line, "->", dest, dest.stat().st_size, "bytes")
