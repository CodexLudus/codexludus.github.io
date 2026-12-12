"""Avisa en el canal de Telegram de cada vídeo nuevo del canal de YouTube.

Lo lanza .github/workflows/youtube.yml cada hora. Lee el RSS público del canal,
que solo muestra vídeos públicos: un vídeo programado no aparece (ni se avisa)
hasta que YouTube lo hace público.
Los vídeos ya avisados se apuntan en .github/youtube-enviados.txt para no repetir.
Si ese archivo no existe (primera ejecución), se apuntan todos los vídeos que haya
en el feed SIN avisar, para no publicar en Telegram los vídeos antiguos.
Necesita el secreto TELEGRAM_BOT_TOKEN; el canal de Telegram se toma de TELEGRAM_CANAL en build.py.
"""
import html, json, os, pathlib, re, sys, time, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

CANAL_YOUTUBE = "UC_ucVUl0HPjRj8sdE-w-9vg"  # @codexludus
FEED = f"https://www.youtube.com/feeds/videos.xml?channel_id={CANAL_YOUTUBE}"
ROOT = pathlib.Path(__file__).resolve().parents[2]
ENVIADOS = ROOT / ".github" / "youtube-enviados.txt"
REGISTRO = ROOT / ".github" / "youtube-registro.tsv"  # fecha, id, título y enlace de cada vídeo avisado
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015",
      "media": "http://search.yahoo.com/mrss/"}

def leer_feed():
    for intento in range(3):
        try:
            req = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0 (aviso Codex Ludus)"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except (urllib.error.URLError, TimeoutError) as err:
            print(f"Intento {intento + 1}: no se pudo leer el feed ({err}).")
            time.sleep(20)
    return None

datos = leer_feed()
if datos is None:
    print("::warning::El feed de YouTube no responde; se volverá a intentar en la próxima hora.")
    sys.exit(0)

videos = []
for entry in ET.fromstring(datos).findall("a:entry", NS):
    vid = entry.findtext("yt:videoId", namespaces=NS)
    if not vid:
        continue
    link = entry.find("a:link[@rel='alternate']", NS)
    thumb = entry.find("media:group/media:thumbnail", NS)
    videos.append({
        "id": vid,
        "titulo": entry.findtext("a:title", default="", namespaces=NS),
        "fecha": entry.findtext("a:published", default="", namespaces=NS),
        "url": link.get("href") if link is not None else f"https://www.youtube.com/watch?v={vid}",
        "miniatura": thumb.get("url") if thumb is not None else f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
    })

if not ENVIADOS.exists():
    ENVIADOS.write_text("".join(v["id"] + "\n" for v in videos), encoding="utf-8")
    print(f"Primera ejecución: {len(videos)} vídeos apuntados como ya avisados, sin publicar nada.")
    sys.exit(0)

hechos = set(ENVIADOS.read_text(encoding="utf-8").split())
nuevos = sorted((v for v in videos if v["id"] not in hechos), key=lambda v: v["fecha"])
if not nuevos:
    print("No hay vídeos nuevos.")
    sys.exit(0)

token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
m = re.search(r'^TELEGRAM_CANAL\s*=\s*"([^"]*)"', (ROOT / "build.py").read_text(encoding="utf-8"), re.M)
canal = m.group(1).strip() if m else ""
if not token or not canal:
    print("::notice::Falta TELEGRAM_BOT_TOKEN o TELEGRAM_CANAL; no se avisa de nada.")
    sys.exit(0)

def telegram(metodo, datos):
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/{metodo}",
                                 data=urllib.parse.urlencode(datos).encode())
    with urllib.request.urlopen(req, timeout=30) as r:
        res = json.load(r)
    if not res.get("ok"):
        raise RuntimeError(res)

e = lambda s: html.escape(s, quote=False)
for v in nuevos:
    texto = f"Nuevo vídeo en el canal\n\n<b>{e(v['titulo'])}</b>\n\n<a href=\"{v['url']}\">Verlo en YouTube</a>"
    try:
        telegram("sendPhoto", {"chat_id": "@" + canal, "photo": v["miniatura"], "caption": texto, "parse_mode": "HTML"})
    except Exception as err:
        print(f"::warning::sendPhoto falló ({err}); se envía como texto.")
        telegram("sendMessage", {"chat_id": "@" + canal, "text": texto, "parse_mode": "HTML"})
    with ENVIADOS.open("a", encoding="utf-8") as f:
        f.write(v["id"] + "\n")
    with REGISTRO.open("a", encoding="utf-8") as f:
        f.write("\t".join([v["fecha"], v["id"], v["titulo"].replace("\t", " "), v["url"]]) + "\n")
    print(f"Avisado: {v['id']} {v['titulo']}")
    time.sleep(3)
