"""Avisa en el canal de Telegram de cada artículo nuevo de posts.json.

Lo lanza .github/workflows/telegram.yml cuando GitHub Pages termina de publicar.
Los artículos ya avisados se apuntan en .github/telegram-enviados.txt para no repetir.
Necesita el secreto TELEGRAM_BOT_TOKEN; el canal se toma de TELEGRAM_CANAL en build.py.
"""
import html, json, os, pathlib, re, sys, time, urllib.error, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
SITE = "https://codexludus.github.io"
ENVIADOS = ROOT / ".github" / "telegram-enviados.txt"

token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
m = re.search(r'^TELEGRAM_CANAL\s*=\s*"([^"]*)"', (ROOT / "build.py").read_text(encoding="utf-8"), re.M)
canal = m.group(1).strip() if m else ""
if not token or not canal:
    print("::notice::Falta TELEGRAM_BOT_TOKEN o TELEGRAM_CANAL; no se avisa de nada.")
    sys.exit(0)

hechos = set(ENVIADOS.read_text(encoding="utf-8").split()) if ENVIADOS.exists() else set()
posts = sorted(json.loads((ROOT / "posts.json").read_text(encoding="utf-8")), key=lambda p: p["date"])
nuevos = [p for p in posts if p["slug"] not in hechos]
if not nuevos:
    print("No hay artículos nuevos.")
    sys.exit(0)

def en_linea(url, intentos=10):
    for _ in range(intentos):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=20) as r:
                if r.status == 200:
                    return True
        except urllib.error.URLError:
            pass
        time.sleep(30)
    return False

def telegram(metodo, datos):
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/{metodo}",
                                 data=urllib.parse.urlencode(datos).encode())
    with urllib.request.urlopen(req, timeout=30) as r:
        res = json.load(r)
    if not res.get("ok"):
        raise RuntimeError(res)

e = lambda s: html.escape(s, quote=False)
fallos = 0
for p in nuevos:
    url = f"{SITE}/articulos/{p['slug']}/"
    if not en_linea(url):
        print(f"::warning::{url} todavía no responde; se avisará en la próxima publicación.")
        fallos += 1
        continue
    texto = f"<b>{e(p['title'])}</b>\n\n{e(p['summary'])}\n\n<a href=\"{url}\">Leer el artículo</a>"
    try:
        telegram("sendPhoto", {"chat_id": "@" + canal, "photo": SITE + p["image"], "caption": texto, "parse_mode": "HTML"})
    except Exception as err:
        print(f"::warning::sendPhoto falló ({err}); se envía como texto.")
        telegram("sendMessage", {"chat_id": "@" + canal, "text": texto, "parse_mode": "HTML"})
    hechos.add(p["slug"])
    with ENVIADOS.open("a", encoding="utf-8") as f:
        f.write(p["slug"] + "\n")
    print(f"Avisado: {p['slug']}")
    time.sleep(3)
sys.exit(1 if fallos else 0)
