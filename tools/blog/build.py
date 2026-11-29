#!/usr/bin/env python3
"""Genera /es/blog/ a partir de los .md de esta carpeta."""
import html, json, pathlib, re, sys
import markdown

SRC = pathlib.Path(__file__).parent / "posts"
SITE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).resolve().parents[2]))
BASE = "https://frome-one.com"
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]

tpl = (SITE / "es/consultoria/index.html").read_text()
body_open = tpl[tpl.index("<body"):tpl.index("</nav>") + len("</nav>")]
body_open = body_open.replace(' aria-current="page"', "")
body_open = body_open.replace('href="/es/blog/">Blog</a>', 'href="/es/blog/" aria-current="page">Blog</a>')
body_open = body_open.replace('href="/es/consultoria/" aria-current="true"', 'href="/es/blog/" aria-current="true"')
body_open = body_open.replace('href="/en/consulting/"', 'href="/en/"').replace('href="/fr/conseil/"', 'href="/fr/"')
footer = tpl[tpl.index("<footer>"):]


def fecha(d):
    y, m, dd = d.split("-")
    return f"{int(dd)} de {MESES[int(m) - 1]} de {y}"


def head(title, desc, url, og_type="article", extra="", image=""):
    t, d = html.escape(title), html.escape(desc)
    if image:
        extra += f'  <meta property="og:image" content="{BASE}{image}">\n  <meta name="twitter:card" content="summary_large_image">\n'

    return f"""<!doctype html>
<html lang="es">
<head>
<script src="/assets/tag.js"></script>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="description" content="{d}">
  <title>{t}</title>
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:locale" content="es_ES">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{t}">
  <meta property="og:description" content="{d}">
{extra}  <link rel="stylesheet" href="/assets/site.css">
</head>
"""


def parse(p):
    raw = p.read_text()
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    meta = dict(line.split(": ", 1) for line in m.group(1).splitlines())
    meta["slug"] = p.stem
    meta["html"] = markdown.markdown(m.group(2), extensions=["extra"])
    meta["html"] = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', meta["html"])
    return meta


posts = sorted((parse(p) for p in SRC.glob("*.md")), key=lambda x: x["date"], reverse=True)
out = SITE / "es/blog"
out.mkdir(parents=True, exist_ok=True)

for p in posts:
    url = f"{BASE}/es/blog/{p['slug']}/"
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"],
          "description": p["description"], "datePublished": p["date"], "inLanguage": "es",
          "url": url, "author": {"@type": "Person", "name": "Esmeralda García",
                                 "sameAs": ["https://orcid.org/0009-0006-4076-0663"]},
          "isBasedOn": p["original"]}
    extra = f'  <meta property="article:published_time" content="{p["date"]}">\n' \
            f'  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    orig = ""
    if p.get("original"):
        lang = p.get("original_lang", "inglés")
        orig = (f'<p class="post-orig">Publicado originalmente en LinkedIn ({lang}): '
                f'<a href="{p["original"]}" target="_blank" rel="noopener">{html.escape(p["original_title"])}</a></p>')
    cover = (f'<figure class="post-cover wrap"><img src="{p["image"]}" alt="{html.escape(p["title"])}" width="1600" height="900"></figure>'
             if p.get("image") else "")
    page = head(f"{p['title']} — Esmeralda García", p["description"], url, extra=extra, image=p.get("image", "")) + body_open + f"""

<header class="post-head">
  <div class="wrap post-wrap">
    <a class="post-back" href="/es/blog/">← Blog</a>
    <div class="eyebrow">{fecha(p['date'])} · Esmeralda García</div>
    <h1 class="post-title">{html.escape(p['title'])}</h1>
    <p class="post-sub">{html.escape(p.get('subtitle', ''))}</p>
    {orig}
  </div>
</header>
{cover}

<main>
<article class="post">
  <div class="wrap post-wrap post-body">
{p['html']}
  </div>
</article>
</main>

""" + footer
    d = out / p["slug"]
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(page)

cards = "\n".join(f"""      <a class="post-card{' has-img' if p.get('image') else ''}" href="/es/blog/{p['slug']}/">
        {f'<img src="{p["image"]}" alt="" width="1600" height="900" loading="lazy">' if p.get('image') else ''}
        <div>
        <span class="k">{fecha(p['date'])}</span>
        <h3>{html.escape(p['title'])}</h3>
        <p>{html.escape(p['description'])}</p>
        </div>
      </a>""" for p in posts)

index = head("Blog — Esmeralda García · From E™ ONE",
             "Artículos de Esmeralda García sobre supervisión humana, entrenamiento a humanos y coadaptación con modelos de frontera.",
             f"{BASE}/es/blog/", og_type="website") + body_open + f"""

<header class="hero">
  <div class="wrap">
    <div class="eyebrow">From E™ ONE · Blog</div>
    <h1>Blog.</h1>
    <p class="hero-sub">Supervisión humana, entrenamiento a humanos y coadaptación con modelos de frontera.</p>
    <p class="hero-copy">Los artículos de la newsletter <em>From E™ — Signal Transmission</em>, ahora también en español.</p>
  </div>
</header>

<main>
<section>
  <div class="wrap">
    <div class="post-list">
{cards}
    </div>
  </div>
</section>
</main>

""" + footer
(out / "index.html").write_text(index)

# sitemap
sm_path = SITE / "sitemap.xml"
sm = re.sub(r"\s*<url>\s*<loc>https://frome-one.com/es/blog/.*?</url>", "", sm_path.read_text(), flags=re.S)
entries = "".join(f"\n  <url>\n    <loc>{BASE}/es/blog/{s}</loc>\n  </url>"
                  for s in [""] + [p["slug"] + "/" for p in posts])
sm = sm.rstrip().removesuffix("</urlset>").rstrip() + entries + "\n</urlset>\n"
sm_path.write_text(sm)
print(f"{len(posts)} artículos generados")
