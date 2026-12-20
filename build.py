"""Genera las páginas de índice del blog a partir de posts.json.

Uso: python3 build.py
Crea o actualiza: index.html (portada), articulos/index.html (archivo con buscador),
categorias/index.html, categorias/<slug>/index.html, sitemap.xml, y actualiza la
cabecera y el pie de cada artículo para que todos compartan el mismo menú.
"""
import html, json, pathlib, re, unicodedata

ROOT = pathlib.Path(__file__).parent
SITE = "https://codexludus.github.io"
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]
CATEGORIAS = {
    "Sagas": "Guías completas de sagas: todos sus juegos, cómo se juegan, dónde jugarlos hoy y qué esperar de sus trofeos.",
    "Historia y desarrollo": "Cómo se hicieron los juegos, los estudios que los crearon y las consolas que marcaron cada época.",
    "Curiosidades": "Detalles poco conocidos, secretos, cameos y anécdotas contrastadas.",
    "Entrevistas": "Conversaciones con quienes hacen los juegos: estudios y desarrolladores cuentan su trabajo con sus propias palabras.",
    "Análisis": "Nuestra opinión sobre juegos que hemos jugado hasta el final. Si la clave nos la ha cedido el estudio, lo decimos desde el principio.",
    "Del cómic al videojuego": "Cada domingo, un cómic y los videojuegos que salieron de él: tebeo europeo y español, cómic americano y manga.",
}
PORTADA_MAX = 10
# Suscripción: canal de Telegram (sin @) y enlace de alta por email de follow.it.
# Si alguno está vacío, esa opción no aparece en /suscribirse/.
TELEGRAM_CANAL = "codexludus"
FOLLOWIT_URL = ""
FEED_TITULO = "Codex Ludus"
FEED_DESC = "Sagas, historias de desarrollo y curiosidades de los videojuegos, contrastadas y con sus fuentes."
FEED_LINK = '<link rel="alternate" type="application/rss+xml" title="Codex Ludus" href="/feed.xml">'

esc = lambda s: html.escape(str(s), quote=True)

def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def fecha(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} de {MESES[int(m) - 1]} de {y}"

def head(title, desc, path, image="/assets/img/logo-canal.jpg", extra=""):
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}{image}">
<meta name="google-site-verification" content="S9ADnGxBc_Ku_GOzrHphLwQ447avkSz921TxTCTraQY">
<link rel="icon" href="/assets/img/logo-canal.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;650&family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{CSS_HREF}">
{FEED_LINK}{extra}
</head>
<body>
"""

# Versión de la hoja de estilos y del script (huella del contenido): GitHub Pages los deja en caché
# 10 minutos, y con ?v= cada cambio llega al momento a todos los navegadores
import hashlib
def _huella(ruta):
    return hashlib.sha1((ROOT / ruta).read_bytes()).hexdigest()[:10]
CSS_HREF = "/assets/css/style.css?v=" + _huella("assets/css/style.css")
JS_SRC = "/assets/js/site.js?v=" + _huella("assets/js/site.js")

# Modo claro/oscuro: se aplica antes de pintar la página para que no parpadee
THEME_INIT = "<script>try{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}catch(e){}</script>"
THEME_BTN = ('<button class="theme-toggle" type="button" aria-label="Cambiar modo de color" hidden>'
             '<svg class="i-moon" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>'
             '<svg class="i-sun" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
             '</button>')

def header(actual):
    items = [("Inicio", "/"), ("Artículos", "/articulos/"), ("Categorías", "/categorias/"), ("Suscríbete", "/suscribirse/")]
    # En móvil se ocultan Inicio (ya lo hace el logo) e YouTube (está en el pie) para que el menú quepa en una línea
    links = "".join(f'<a href="{u}"{" class=\"nav-pc\"" if u == "/" else ""}{" aria-current=\"page\"" if actual == u else ""}>{t}</a>' for t, u in items)
    return (f'<header class="site-head">{THEME_INIT}<div class="wrap"><a class="brand" href="/"><img src="/assets/img/logo-canal.jpg" alt="">Codex Ludus</a>'
            f'<nav class="site-nav" aria-label="Menú principal">{links}<a class="nav-pc" href="https://www.youtube.com/@CodexLudus/shorts">YouTube</a>{THEME_BTN}</nav></div></header>')

# Pie animado: carril con un personaje de píxeles al que le pasan cosas al azar, y debajo el total
# de visitas de un contador propio en Abacus (abacus.jasoncameron.dev), que los bloqueadores no cortan.
# Lo pinta assets/js/site.js; si no hay número, el carril sale igual sin marcador.
ARCADE = ('<div class="arcade" hidden><div class="wrap"><div class="arcade-lane" aria-hidden="true"></div>'
          '<p class="arcade-score" hidden><span class="arcade-label" aria-hidden="true"></span>'
          '<span class="arcade-digits" aria-hidden="true"></span><span class="arcade-sr"></span></p></div></div>')

FOOTER = ('<footer class="site-foot">' + ARCADE + '<div class="wrap"><span>Codex Ludus. La memoria del videojuego, abierta a todos.</span>'
          '<span class="foot-links"><a href="/articulos/">Todos los artículos</a><a href="/suscribirse/">Suscríbete</a><a href="https://www.youtube.com/@CodexLudus/shorts">Canal de YouTube</a></span></div></footer>'
          + '\n<script data-goatcounter="https://codexludus.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
          + f'\n<script src="{JS_SRC}" defer></script>')

def compartir(p):
    """Bloque de compartir de cada artículo. Son enlaces normales de cada red (sin scripts
    de terceros ni API): abren la red con el título y el enlace ya escritos y quien comparte
    solo tiene que publicar. Formatos según la documentación oficial de cada red."""
    from urllib.parse import quote
    url = f"{SITE}/articulos/{p['slug']}/"
    t, u, tu = quote(p["title"]), quote(url, safe=""), quote(f'{p["title"]} {url}')
    redes = [
        ("X", f"https://x.com/intent/tweet?text={t}&url={u}"),
        ("Bluesky", f"https://bsky.app/intent/compose?text={tu}"),
        ("Threads", f"https://www.threads.com/intent/post?text={t}&url={u}"),
        ("WhatsApp", f"https://wa.me/?text={tu}"),
        ("Telegram", f"https://t.me/share/url?url={u}&text={t}"),
    ]
    enlaces = "".join(f'<a class="chip" href="{esc(h)}" target="_blank" rel="noopener">{n}</a>' for n, h in redes)
    return (f'<section class="share" aria-label="Compartir este artículo"><h2>¿Te ha gustado? Compártelo</h2>'
            f'<div class="chips">{enlaces}'
            f'<button type="button" class="chip copy" data-copy="{esc(url)}">Copiar enlace</button>'
            f'<button type="button" class="chip share-native" data-title="{esc(p["title"])}" data-url="{esc(url)}" hidden>Más opciones</button>'
            f'</div></section>')

def tarjeta(p):
    cats = " ".join(f'<a class="chip" href="/categorias/{slugify(c)}/">{esc(c)}</a>' for c in p["categories"])
    return (f'<li><div><h2><a href="/articulos/{p["slug"]}/">{esc(p["title"])}</a></h2><p>{esc(p["summary"])}</p>'
            f'<div class="date">{fecha(p["date"])}</div><div class="chips">{cats}</div></div>'
            f'<a href="/articulos/{p["slug"]}/" tabindex="-1" aria-hidden="true"><img src="{p["image"]}" alt="" width="460" height="215" loading="lazy"></a></li>')

def escribir(rel, contenido):
    f = ROOT / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(contenido, encoding="utf-8")

posts = sorted(json.loads((ROOT / "posts.json").read_text(encoding="utf-8")), key=lambda p: p["date"], reverse=True)
for p in posts:
    for c in p["categories"]:
        assert c in CATEGORIAS, f"Categoría desconocida: {c}"

# Portada
lista = "\n".join(tarjeta(p) for p in posts[:PORTADA_MAX])
mas = f'<p class="more"><a href="/articulos/">Ver los {len(posts)} artículos</a></p>' if len(posts) > PORTADA_MAX else ""
escribir("index.html", head("Codex Ludus | La memoria del videojuego, abierta a todos",
    "Sagas, historias de desarrollo y curiosidades de los videojuegos, contrastadas y con sus fuentes.", "/")
    + header("/") + f"""
<main><div class="wrap">
<h1>La memoria del videojuego, abierta a todos</h1>
<p class="lede">Detrás de cada juego que nos marcó hay una historia que merece quedarse en algún sitio. Aquí las reunimos: de dónde vienen, cómo se hicieron y qué los hace únicos. Todo contrastado, con sus fuentes y sin candados.</p>
<h2 class="section-title">Últimos artículos</h2>
<ul class="post-list">
{lista}
</ul>
{mas}
</div></main>
{FOOTER}
</body>
</html>
""")

# Archivo con buscador
etiquetas = sorted({t for p in posts for t in p["tags"]}, key=str.lower)
por_anio = {}
for p in posts:
    por_anio.setdefault(p["date"][:4], []).append(p)
bloques = []
for anio, ps in por_anio.items():
    filas = "".join(
        f'<li data-text="{esc((p["title"] + " " + p["summary"] + " " + " ".join(p["categories"] + p["tags"] + p.get("keywords", []))).lower())}" data-tags="{esc("|".join(p["tags"]))}">'
        f'<a href="/articulos/{p["slug"]}/">{esc(p["title"])}</a><span class="date">{fecha(p["date"])}</span></li>' for p in ps)
    bloques.append(f'<section class="year" data-year="{anio}"><h2>{anio}</h2><ul class="archive">{filas}</ul></section>')
chips = "".join(f'<button type="button" class="chip" aria-pressed="false" data-tag="{esc(t)}">{esc(t)}</button>' for t in etiquetas)
escribir("articulos/index.html", head("Todos los artículos | Codex Ludus", "Listado completo de artículos de Codex Ludus, con buscador.", "/articulos/")
    + header("/articulos/") + f"""
<main><div class="wrap">
<h1>Todos los artículos</h1>
<p class="lede">El archivo completo del blog. Busca por juego, saga, estudio o plataforma, o filtra con las etiquetas.</p>
<div class="search"><label for="q">Buscar</label><input id="q" type="search" placeholder="Por ejemplo: Star Ocean, PS2, Square Enix" autocomplete="off"></div>
<div class="chips filters" role="group" aria-label="Filtrar por etiqueta">{chips}</div>
<p class="count" id="count" aria-live="polite"></p>
{''.join(bloques)}
<p class="empty" id="empty" hidden>No hay ningún artículo que coincida. Prueba con otra palabra.</p>
</div></main>
{FOOTER}
<script>
{{
const q=document.getElementById('q'),items=[...document.querySelectorAll('.archive li')],years=[...document.querySelectorAll('.year')],btns=[...document.querySelectorAll('.filters .chip')],count=document.getElementById('count'),empty=document.getElementById('empty');
const norm=s=>s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
const total=items.length;
function apply(){{
  const words=norm(q.value).split(/\\s+/).filter(Boolean);
  const tags=btns.filter(b=>b.getAttribute('aria-pressed')==='true').map(b=>b.dataset.tag);
  let n=0;
  items.forEach(li=>{{const t=norm(li.dataset.text),lt=li.dataset.tags.split('|');const ok=words.every(w=>t.includes(w))&&tags.every(x=>lt.includes(x));li.hidden=!ok;if(ok)n++;}});
  years.forEach(y=>{{y.hidden=![...y.querySelectorAll('li')].some(li=>!li.hidden);}});
  count.textContent=n===total?total+(total===1?' artículo':' artículos'):n+' de '+total+(total===1?' artículo':' artículos');
  empty.hidden=n>0;
}}
q.addEventListener('input',apply);
btns.forEach(b=>b.addEventListener('click',()=>{{b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')==='true'?'false':'true');apply();}}));
const p=new URLSearchParams(location.search);if(p.get('q')){{q.value=p.get('q');}}
apply();
}}
</script>
</body>
</html>
""")

# Categorías
cat_items = []
for c, desc in CATEGORIAS.items():
    ps = [p for p in posts if c in p["categories"]]
    s = slugify(c)
    n = f'{len(ps)} artículo' + ("" if len(ps) == 1 else "s")
    cat_items.append(f'<li><h2><a href="/categorias/{s}/">{esc(c)}</a></h2><p>{esc(desc)}</p><div class="date">{n}</div></li>')
    cuerpo = "\n".join(tarjeta(p) for p in ps) if ps else ""
    vacio = "" if ps else '<p class="empty">Todavía no hay artículos en esta categoría. Pronto.</p>'
    escribir(f"categorias/{s}/index.html", head(f"{c} | Codex Ludus", desc, f"/categorias/{s}/")
        + header("/categorias/") + f"""
<main><div class="wrap">
<p class="crumbs"><a href="/categorias/">Categorías</a></p>
<h1>{esc(c)}</h1>
<p class="lede">{esc(desc)}</p>
<ul class="post-list">
{cuerpo}
</ul>
{vacio}
</div></main>
{FOOTER}
</body>
</html>
""")
escribir("categorias/index.html", head("Categorías | Codex Ludus", "Los artículos de Codex Ludus organizados por categorías.", "/categorias/")
    + header("/categorias/") + f"""
<main><div class="wrap">
<h1>Categorías</h1>
<p class="lede">Los artículos del blog, agrupados por lo que cuentan.</p>
<ul class="cat-list">
{''.join(cat_items)}
</ul>
</div></main>
{FOOTER}
</body>
</html>
""")

# Borradores: artículos terminados que aún no se publican. Viven en borradores/<slug>/ y
# borradores.json, que _config.yml excluye de la web. Se listan en BORRADORES.md.
bf = ROOT / "borradores.json"
borradores = json.loads(bf.read_text(encoding="utf-8")) if bf.exists() else []
for b in borradores:
    for c in b["categories"]:
        assert c in CATEGORIAS, f"Categoría desconocida en borrador: {c}"
    assert not (ROOT / "articulos" / b["slug"]).exists(), f"El borrador {b['slug']} ya está publicado"
lineas = ["# Borradores", "", "Artículos terminados que todavía no están publicados (generado por build.py, no editar a mano).", ""]
lineas += [f"- **{b['title']}** (`{b['slug']}`), preparado el {fecha(b['date'])}" for b in borradores] or ["Ninguno."]
escribir("BORRADORES.md", "\n".join(lineas) + "\n")

# Cabecera y pie comunes en cada artículo (y en los borradores, para que la vista previa sea la final)
for p, carpeta in [(x, "articulos") for x in posts] + [(x, "borradores") for x in borradores]:
    f = ROOT / carpeta / p["slug"] / "index.html"
    s = f.read_text(encoding="utf-8")
    if 'type="application/rss+xml"' not in s:
        s = s.replace("</head>", FEED_LINK + "\n</head>", 1)
    s = re.sub(r'href="/assets/css/style\.css[^"]*"', lambda m: f'href="{CSS_HREF}"', s)
    s = re.sub(r'<header class="site-head">.*?</header>', lambda m: header("/articulos/"), s, count=1, flags=re.S)
    s = re.sub(r'<footer class="site-foot">.*?</footer>(\n<script (?:data-goatcounter=|src="/assets/js/site\.js[^"]*")[^\n]*</script>)*', lambda m: FOOTER, s, count=1, flags=re.S)
    cats = " ".join(f'<a class="chip" href="/categorias/{slugify(c)}/">{esc(c)}</a>' for c in p["categories"])
    s = re.sub(r'<div class="meta">(.*?)(?:<span class="chips">.*?</span>)?</div>', lambda m: f'<div class="meta">{m.group(1)}<span class="chips">{cats}</span></div>', s, count=1, flags=re.S)
    # Orden fijo al final de cada artículo: texto, compartir, comentarios y, al final, las fuentes
    # (la mayoría no baja hasta el final, así que la interacción va antes de la lista de fuentes)
    m = re.search(r'<section class="comments".*?</section>\n?', s, flags=re.S)
    if m and '<section class="sources"' in s and s.index('<section class="sources"') < m.start():
        com = m.group(0).rstrip("\n") + "\n"
        s = s[:m.start()] + s[m.end():]
        s = s.replace('<section class="sources"', com + '<section class="sources"', 1)
    s = re.sub(r'<section class="share".*?</section>\n?', '', s, flags=re.S)
    for ancla in ('<section class="comments"', '<section class="sources"', '</article>'):
        if ancla in s:
            s = s.replace(ancla, compartir(p) + "\n" + ancla, 1)
            break
    f.write_text(s, encoding="utf-8")

# Página de suscripción
opciones = []
if TELEGRAM_CANAL:
    opciones.append(f"""<section class="sub-opt">
<h2>Por Telegram</h2>
<p>Cada vez que sale un artículo nuevo, el canal publica un aviso con el enlace. Es un canal de solo lectura: no hay conversaciones ni mensajes de nadie más, solo los artículos. Puedes silenciarlo o salir cuando quieras.</p>
<p><a class="btn" href="https://t.me/{esc(TELEGRAM_CANAL)}">Unirme al canal de Telegram</a></p>
</section>""")
if FOLLOWIT_URL:
    opciones.append(f"""<section class="sub-opt">
<h2>Por correo electrónico</h2>
<p>Te llega un correo con cada artículo nuevo, y en cada uno hay un enlace para darte de baja con un clic. El alta la gestiona follow.it, un servicio externo y gratuito que solo usa tu dirección para enviarte los avisos.</p>
<p><a class="btn" href="{esc(FOLLOWIT_URL)}">Suscribirme por correo</a></p>
</section>""")
opciones.append("""<section class="sub-opt">
<h2>Por RSS</h2>
<p>Si usas un lector de noticias, añade esta dirección y los artículos nuevos aparecerán ahí solos, sin dar ningún dato:</p>
<p class="feed-url"><code>https://codexludus.github.io/feed.xml</code> <button type="button" class="chip copy" data-copy="https://codexludus.github.io/feed.xml">Copiar</button></p>
</section>""")
escribir("suscribirse/index.html", head("Suscríbete | Codex Ludus", "Recibe un aviso cada vez que se publica un artículo nuevo en Codex Ludus: por Telegram, por correo o por RSS.", "/suscribirse/")
    + header("/suscribirse/") + f"""
<main><div class="wrap">
<h1>Que no se te escape ningún artículo</h1>
<p class="lede">No publicamos todos los días, así que lo más cómodo es que te avisemos nosotros. Elige la forma que prefieras: solo recibirás un aviso cuando haya un artículo nuevo, nada más.</p>
{chr(10).join(opciones)}
</div></main>
{FOOTER}
<script>
document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',()=>{{
  const t=b.dataset.copy,ok=()=>{{b.textContent='Copiado';setTimeout(()=>b.textContent='Copiar',2000);}};
  if(navigator.clipboard)navigator.clipboard.writeText(t).then(ok,()=>{{}});
}}));
</script>
</body>
</html>
""")

# Feed RSS (lo leen follow.it, los lectores RSS y el aviso de Telegram)
DIAS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MESES_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
import datetime
def rfc822(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{DIAS[d.weekday()]}, {d.day:02d} {MESES_EN[d.month - 1]} {d.year} 08:00:00 +0100"
items = []
for p in posts[:30]:
    url = f"{SITE}/articulos/{p['slug']}/"
    img = SITE + p["image"]
    desc = f'<p><img src="{esc(img)}" alt=""></p><p>{esc(p["summary"])}</p>'
    cats = "".join(f"<category>{esc(c)}</category>" for c in p["categories"])
    items.append(f"""  <item>
    <title>{esc(p["title"])}</title>
    <link>{url}</link>
    <guid isPermaLink="true">{url}</guid>
    <pubDate>{rfc822(p["date"])}</pubDate>
    {cats}
    <description>{esc(desc)}</description>
    <media:content url="{esc(img)}" medium="image"/>
  </item>""")
escribir("feed.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:media="http://search.yahoo.com/mrss/">
<channel>
  <title>{esc(FEED_TITULO)}</title>
  <link>{SITE}/</link>
  <description>{esc(FEED_DESC)}</description>
  <language>es-es</language>
  <atom:link href="{SITE}/feed.xml" rel="self" type="application/rss+xml"/>
  <image><url>{SITE}/assets/img/logo-canal.jpg</url><title>{esc(FEED_TITULO)}</title><link>{SITE}/</link></image>
  {"<lastBuildDate>" + rfc822(posts[0]["date"]) + "</lastBuildDate>" if posts else ""}
{chr(10).join(items)}
</channel>
</rss>
""")

# Mapa del sitio
urls = ["/", "/articulos/", "/categorias/", "/suscribirse/"] + [f"/categorias/{slugify(c)}/" for c in CATEGORIAS] + [f"/articulos/{p['slug']}/" for p in posts]
hoy = posts[0]["date"] if posts else ""
mod = {f"/articulos/{p['slug']}/": p["date"] for p in posts}
escribir("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{mod.get(u, hoy)}</lastmod></url>\n" for u in urls) + "</urlset>\n")
print(f"OK: {len(posts)} artículo(s) publicados, {len(borradores)} borrador(es)")
