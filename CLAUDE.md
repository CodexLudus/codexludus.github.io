# Blog Codex Ludus: reglas de trabajo

Blog estático en GitHub Pages (https://codexludus.github.io) para compartir cultura del videojuego. Sin fines comerciales: nada de enlaces de afiliado ni publicidad.

## Proceso
1. Mincho propone el tema y dice qué debe incluir el post.
2. Investigar y contrastar con fuentes fiables. Lo que no se pueda verificar se marca o se quita. Fuentes enlazadas al final.
3. Enseñar el borrador como vista privada (artifact) con el aspecto final.
4. Iterar hasta que Mincho lo apruebe.
5. NUNCA publicar (push a main de un post nuevo o de cambios en uno publicado) sin un OK explícito de Mincho ("publica"). Push a main = publicado en la web.

## Estilo
- Español, tono divulgativo y cercano, riguroso con los datos.
- Nada de lenguaje esquemático ni con pinta de ficha: prosa natural, que no parezca escrito por un robot.
- Títulos y subtítulos personales, aunque cueste algo de SEO. El <title> y la meta description pueden ser más descriptivos.
- Nunca usar el guion largo; usar siempre el corto.
- Extensión la que pida el tema; índice si es largo; tabla resumen cuando encaje.

## Imágenes
- Solo material promocional oficial de tiendas (Steam, PlayStation Store, Nintendo, Microsoft), citando la fuente en el pie. Nada de fan art ni imágenes de otras webs.
- Steam: referenciar assets/img/steam-APPID-header.jpg o steam-APPID-shotN.jpg en el HTML; el flujo .github/workflows/imagenes.yml las descarga.
- Otras tiendas oficiales: añadir "url: assets/img/NOMBRE URL" a .github/image-requests.txt.

## Estructura
- Posts en articulos/<slug>/index.html usando assets/css/style.css.
- Cada post se registra en posts.json (slug, title, summary, date, image, categories, tags, keywords).
- Categorías definidas en build.py (CATEGORIAS); se pueden añadir nuevas cuando haga falta. Claude elige la categoría de cada post.
- Tras añadir o cambiar un post, ejecutar `python3 build.py`: regenera portada, archivo con buscador (/articulos/), categorías, menú y pie comunes de cada artículo, y sitemap.xml.
