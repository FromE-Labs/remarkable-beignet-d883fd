#!/usr/bin/env python3
"""Genera /es/blog/ a partir de los .md de esta carpeta."""
import html, json, pathlib, re, sys
import markdown

SRC = pathlib.Path(__file__).parent / "posts"
SITE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).resolve().parents[2]))
BASE = "https://frome-one.com"
# Brevo: URL «action» del formulario incrustado. Vacía mientras no exista el formulario:
# entonces el bloque invita a suscribirse en LinkedIn.
BREVO_ACTION = "https://11e1cc75.sibforms.com/serve/MUIFAIBNxFucC0UDXGozWB-TPNgse-BQcmLewiyWmFBLkVqrLeyid5ypwq3iwQyF6xyQJI0RVXnfMe4XnBotADctfnOL4eMnA4cvgEuJAHcIC4JI1fr4K7BbhrcOjayKYJZU-tcvuLDs9gb1VXvZT-BCcp7nXYHgUo2uVu6Ib1VaBTIK2efY0xIM0DKQZAgtpnx09jttY1VK_hk5Lw=="
LINKEDIN_NL = "https://www.linkedin.com/newsletters/from-e%E2%84%A2-%E2%80%94-signal-transmission-7428477734185644032/"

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


def subscribe(cls=""):
    intro = ('<div class="k">Newsletter</div><h3>Suscríbete</h3>'
             '<p>Recibe cada artículo nuevo de <em>From E™ — Signal Transmission</em> en tu correo.</p>')
    if BREVO_ACTION:
        form = (f'<form class="sub-form" method="post" action="{BREVO_ACTION}">'
                '<input type="email" name="EMAIL" placeholder="Tu email" required autocomplete="email" aria-label="Tu email">'
                '<label class="sub-ok"><input type="checkbox" name="OPT_IN" value="1" required> <span>'
                'Acepto recibir la newsletter y he leído la <a href="/es/privacidad/">política de privacidad</a>.</span></label>'
                '<input type="text" name="email_address_check" value="" class="sub-hp" tabindex="-1" autocomplete="off" aria-hidden="true">'
                '<input type="hidden" name="locale" value="es">'
                '<input type="hidden" name="html_type" value="simple">'
                '<button class="btn" type="submit">Suscribirme</button>'
                '<p class="sub-msg" role="status" hidden></p></form>')
    else:
        form = f'<a class="btn" href="{LINKEDIN_NL}" target="_blank" rel="noopener">Suscribirme</a>'
    return f'<div class="sub-box {cls}">{intro}{form}</div>'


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
{extra}  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/icons/favicon-32.png">
  <link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png">
  <link rel="stylesheet" href="/assets/site.css">
</head>
"""


def parse(p):
    raw = p.read_text()
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    meta = {k: v.strip().strip('"') for k, v in (line.split(": ", 1) for line in m.group(1).splitlines())}
    meta["slug"] = p.stem
    meta["html"] = markdown.markdown(m.group(2), extensions=["extra"])
    # Los enlaces externos se abren en pestaña nueva; los de la propia web, no.
    meta["html"] = re.sub(r'<a href="(https?://(?!frome-one\.com/)[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', meta["html"])
    return meta


def sidecar(slug, kind):
    """Bloque HTML opcional de un artículo: posts/<slug>.<kind>.html. Vacío si no existe."""
    f = SRC / f"{slug}.{kind}.html"
    return f.read_text().rstrip("\n") + "\n" if f.exists() else ""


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
    others = [o for o in posts if o["slug"] != p["slug"]]
    more = ""
    if others:
        items = "".join(
            f'<a class="side-item{"" if o.get("image") else " noimg"}" href="/es/blog/{o["slug"]}/">'
            + (f'<img src="{o["image"]}" alt="" loading="lazy">' if o.get("image") else "")
            + f'<span><small>{fecha(o["date"])}</small>{html.escape(o["title"])}</span></a>'
            for o in others[:6])
        more = f'<div class="side-more"><div class="k">Más artículos</div>{items}</div>'
    cover = (f'<figure class="wrap post-cover"><img src="{p["image"]}" alt="{html.escape(p["title"])}" width="1600" height="900"></figure>'
             if p.get("image") else "")
    # Segunda línea del título (<slug>.h1.html) y bloque tras el artículo (<slug>.after.html), si existen.
    h1_extra = sidecar(p["slug"], "h1")
    h1_extra = "\n" + h1_extra if h1_extra else ""
    after = sidecar(p["slug"], "after")
    page = head(f"{p['title']} — Esmeralda García", p["description"], url, extra=extra, image=p.get("image", "")) + body_open + f"""

<header class="post-head">
  <div class="wrap post-wrap">
    <a class="post-back" href="/es/blog/">← Blog</a>
    <div class="eyebrow">{fecha(p['date'])} · Esmeralda García</div>
    <h1 class="post-title">{html.escape(p['title'])}{h1_extra}</h1>
    <p class="post-sub">{html.escape(p.get('subtitle', ''))}</p>
    {orig}
  </div>
</header>
{cover}

<main class="post">
  <div class="wrap post-layout">
    <article class="post-body">
{p['html']}
    </article>
    <aside class="post-aside">
      {subscribe()}
      {more}
    </aside>
  </div>
{after}</main>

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

<header class="hero blog-hero">
  <div class="wrap">
    <div class="eyebrow">From E™ ONE · Blog</div>
    <h1>Blog.</h1>
    <p class="hero-sub">Supervisión humana, entrenamiento a humanos y coadaptación con modelos de frontera.</p>
    <p class="hero-copy">Los artículos de la newsletter <em>From E™ — Signal Transmission</em>, ahora también en español.</p>
  </div>
</header>

<main>
<section class="blog-list">
  <div class="wrap blog-grid">
    <div class="post-list">
{cards}
    </div>
    <aside class="post-aside">{subscribe()}</aside>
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

# Política de privacidad
priv_body = """
<h1 class="post-title">Política de privacidad</h1>
<p>Última actualización: 29 de noviembre de 2026.</p>

<h2>Responsable</h2>
<p>Esmeralda García (From E™ ONE), Barcelona. Contacto: <a href="mailto:esmeralda@frome-one.com">esmeralda@frome-one.com</a>.</p>

<h2>Qué datos tratamos y para qué</h2>
<ul>
<li><strong>Newsletter.</strong> Tu dirección de email, para enviarte los artículos nuevos de <em>From E™ — Signal Transmission</em>. Base legal: tu consentimiento, que das al marcar la casilla y confirmar desde tu correo.</li>
<li><strong>Formularios de contacto y reservas.</strong> Los datos que escribes, solo para responder a tu solicitud y gestionar la sesión que pidas. Base legal: tu solicitud y la relación contractual que se derive.</li>
<li><strong>Cookies de medición de anuncios.</strong> Solo si las aceptas en el aviso de cookies, para saber si los anuncios funcionan. Puedes rechazarlas sin que cambie nada de la web.</li>
</ul>

<h2>Quién más interviene</h2>
<p>Los envíos de la newsletter se gestionan con Brevo (Sendinblue SAS, Francia, Unión Europea), que actúa como encargado del tratamiento. Los formularios de la web se reciben a través de Netlify. Las cookies de medición, si las aceptas, son de Google. No vendemos ni cedemos tus datos a nadie más.</p>

<h2>Cuánto tiempo</h2>
<p>Tu email se conserva mientras sigas suscrito. Si te das de baja, se elimina de la lista. Los datos de contacto se conservan el tiempo necesario para atender tu solicitud y cumplir las obligaciones legales.</p>

<h2>Tus derechos</h2>
<p>Puedes darte de baja en cualquier momento con el enlace que aparece en cada envío. También puedes pedir acceso, rectificación, supresión, oposición, limitación o portabilidad de tus datos escribiendo a <a href="mailto:esmeralda@frome-one.com">esmeralda@frome-one.com</a>. Si crees que no se han respetado tus derechos, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es" target="_blank" rel="noopener">aepd.es</a>).</p>
"""
pd = SITE / "es/privacidad"
pd.mkdir(exist_ok=True)
(pd / "index.html").write_text(
    head("Política de privacidad — From E™ ONE", "Cómo trata From E™ ONE los datos de la newsletter, los formularios y las cookies.",
         f"{BASE}/es/privacidad/", og_type="website")
    + body_open.replace(' aria-current="page"', '') + f"""

<main class="legal">
  <div class="wrap post-wrap">
{priv_body}
  </div>
</main>

""" + footer)
print("privacidad generada")
