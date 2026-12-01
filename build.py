# -*- coding: utf-8 -*-
import re, subprocess, html, sys, unicodedata
from pathlib import Path
from bs4 import BeautifulSoup
sys.path.insert(0, str(Path(__file__).parent))
from ayudas import AYUDAS, GLOSARIO, GUIA_SUMMARY, box

BASE = Path(__file__).parent
SRC = BASE / "rmd"
OUT = BASE / "docs" / "index.html"

DOCS = [
 # key, archivo, etiqueta, grupo, opciones
 ("s0pres",  "Sesion0_Presentacion.Rmd", "Sesión 0 · Presentación",   "Sesión 0", {}),
 ("s0intro", "Sesion0_intro.Rmd",        "Sesión 0 · Introducción",   "Sesión 0", {}),
 ("s1",      "Sesion1.Rmd",              "Sesión 1",                  "Sesiones", {}),
 ("s2",      "Sesion2.Rmd",              "Sesión 2",                  "Sesiones", {}),
 ("s3",      "Sesion3.Rmd",              "Sesión 3",                  "Sesiones", {}),
 ("s4",      "Sesion4.Rmd",              "Sesión 4",                  "Sesiones", {}),
 ("s5",      "Sesion5.Rmd",              "Sesión 5",                  "Sesiones", {}),
 ("s6",      "Sesion6.Rmd",              "Sesión 6",                  "Sesiones", {"bib": "Referencias_sesion6.bib"}),
 # La Práctica 1 original se divide: la parte de variables dicotómicas pasa a ser la Práctica 2 (individual)
 ("p1",      "Practica1.rmd",            "Práctica 1",                "Prácticas", {"split": "a"}),
 ("p2",      "Practica1.rmd",            "Práctica 2 (individual)",   "Prácticas", {"split": "b",
              "title": "Práctica 2: Variables dicotómicas (práctica individual)"}),
 ("p3",      "Practica2.Rmd",            "Práctica 3",                "Prácticas", {"title": "Práctica 3: Interpretación de los estimadores"}),
 ("p4",      "Practica3.Rmd",            "Práctica 4",                "Prácticas", {"title": "Práctica 4"}),
 ("caso",    "caso_practico_UTF8.tex",   "Caso práctico · Entrega final", "Entrega final", {"fmt": "latex", "title": "Guía del caso práctico (entrega final)",
              "author": "Catalina García García"}),
]

def parse(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    y, body = m.group(1), text[m.end():]
    meta = {}
    for k in ("title", "author", "date"):
        mm = re.search(rf'^{k}:\s*(.+)$', y, re.M)
        if mm: meta[k] = mm.group(1).strip().strip('"').strip("'")
    return meta, body

def clean_chunks(body):
    """Convierte ```{r ...} en ```r, elimina chunks include=FALSE. Devuelve texto y nivel mínimo de encabezado."""
    out, in_code, skip, minlvl = [], False, False, 9
    notes = []
    for line in body.split("\n"):
        m = re.match(r"^```\{r([^}]*)\}\s*$", line)
        if m and not in_code:
            opts = m.group(1)
            in_code = True
            if re.search(r"include\s*=\s*FALSE", opts):
                skip = True
                continue
            if re.search(r"echo\s*=\s*FALSE", opts):
                notes.append(True)
            out.append("```r"); continue
        if line.startswith("```") and in_code:
            in_code = False
            if skip:
                skip = False; continue
            out.append(line); continue
        if skip: continue
        if not in_code:
            mh = re.match(r"^(#{1,6})\s", line)
            if mh: minlvl = min(minlvl, len(mh.group(1)))
        out.append(line)
    return "\n".join(out), (minlvl if minlvl < 9 else 2)

def fix_math(t):
    t = t.replace("\\notag", "")
    def f(m):
        inner = m.group(1)
        if "\\\\" in inner and "\\begin" not in inner:
            return "$$\\begin{aligned}" + inner + "\\end{aligned}$$"
        return m.group(0)
    return re.sub(r"\$\$(.*?)\$\$", f, t, flags=re.S)

def pandoc(md, shift, prefix, fmt="markdown", bib="Referencias.bib"):
    src = "markdown+tex_math_single_backslash" if fmt == "markdown" else "latex"
    cmd = ["pandoc", "-f", src, "-t", "html5", "--mathml",
           "--citeproc", f"--bibliography={SRC/bib}", "-M", "lang=es",
           f"--shift-heading-level-by={shift}", f"--id-prefix={prefix}-", "--highlight-style=pygments"]
    r = subprocess.run(cmd, input=md, capture_output=True, text=True)
    if r.stderr.strip():
        print(f"[{prefix}] pandoc:", r.stderr.strip()[:800])
    return r.stdout

def lvl(tag): return int(tag.name[1])

def section_end(h):
    last = h
    for sib in h.next_siblings:
        if getattr(sib, "name", None) and re.fullmatch(r"h[1-6]", sib.name) and lvl(sib) <= lvl(h):
            break
        if getattr(sib, "name", None):
            last = sib
    return last

def insert_boxes(soup, key):
    for anchor, html_box in AYUDAS.get(key, []):
        frag = BeautifulSoup(html_box, "html.parser")
        if anchor == "__start__":
            first = soup.find(True)
            first.insert_before(*list(frag.contents)); continue
        if anchor == "__end__":
            [soup.append(c) for c in list(frag.contents)]; continue
        hs = [h for h in soup.find_all(re.compile(r"^h[2-6]$")) if anchor.lower() in " ".join(h.get_text().split()).lower()]
        if not hs:
            print(f"!! ancla no encontrada en {key}: {anchor}"); continue
        section_end(hs[0]).insert_after(*list(frag.contents))

def main():
    nav, body_html = [], []
    cur_group = None
    toc = {}
    for key, fname, label, group, opt in DOCS:
        raw = (SRC/fname).read_text(encoding="utf-8").replace("\r\n", "\n")
        fmt = opt.get("fmt", "markdown")
        if fmt == "markdown":
            meta, body = parse(raw)
            if opt.get("split"):
                k = body.index("## Uso de variables dicotómicas")
                body = body[:k] if opt["split"] == "a" else body[k:]
        else:  # LaTeX (beamer): solo el cuerpo, sin portada ni índice
            i0 = raw.index("\\section{")
            i1 = raw.rindex("\\begin{frame}[plain]")
            body, meta = raw[i0:i1], {}
        meta.update({k_: v for k_, v in opt.items() if k_ in ("title", "author")})
        body = unicodedata.normalize("NFC", body)
        if fmt == "markdown":
            text, minlvl = clean_chunks(body)
            text = fix_math(text)
            shift = 2 - minlvl
        else:
            text, shift = body, 1
        frag = pandoc(text, shift, key, fmt, opt.get("bib", "Referencias.bib"))
        soup = BeautifulSoup(frag, "html.parser")
        # sin citas -> quitar encabezado "Referencias" vacío
        refs = soup.find("div", class_="references")
        if refs is None:
            for h in soup.find_all(re.compile(r"^h[2-6]$")):
                if h.get_text().strip().lower().endswith("referencias"):
                    nxt = [s for s in h.next_siblings if getattr(s, "name", None)]
                    if not nxt: h.decompose()
        else:
            refs["id"] = f"refs-{key}"
        insert_boxes(soup, key)
        for t in soup.find_all("table"):
            w = soup.new_tag("div", attrs={"class": "tabla-wrap"}); t.wrap(w)
        # nav: h2 de la sesión
        subs = []
        for h in soup.find_all("h2"):
            if h.get("id"):
                subs.append((h["id"], h.get_text().strip()))
        toc[key] = subs
        meta_line = " · ".join(x for x in [meta.get("author"), meta.get("date")] if x)
        sec = (f'<section class="doc" id="{key}" data-grupo="{group}">'
               f'<div class="doc-etq">{label}</div>'
               f'<h1>{html.escape(meta["title"])}</h1>'
               + (f'<p class="meta">{html.escape(meta_line)}</p>' if meta_line else '')
               + str(soup) + '</section>')
        body_html.append((group, key, label, sec))

    # --- navegación
    nav_html = ['<a class="nav-top" href="#inicio">Inicio</a>',
                '<a class="nav-top" href="#antes">Antes de empezar</a>',
                '<a class="nav-top" href="#glosario">Glosario</a>',
                '<a class="nav-top" href="#guia-summary">Cómo leer summary()</a>']
    last = None
    for group, key, label, _ in body_html:
        if group != last:
            nav_html.append(f'<div class="nav-grp">{group if group!="Sesión 0" else "Sesión 0"}</div>')
            last = group
        subs = "".join(f'<a class="nav-sub" href="#{i}">{html.escape(t)}</a>' for i, t in toc[key])
        nav_html.append(f'<div class="nav-doc" data-doc="{key}"><a class="nav-main" href="#{key}">{label}</a>'
                        f'<div class="nav-subs">{subs}</div></div>')

    glos = "".join(f"<div class='g'><dt>{html.escape(t)}</dt><dd>{html.escape(d)}</dd></div>" for t, d in GLOSARIO)

    files_rows = [
      ("greene8_3.xlsx", "Sesión 5 y Prácticas 1 y 2"),
      ("bd4_consumoelectrico.xlsx", "Práctica 3"),
      ("data7-2.csv", "Práctica 4"),
      ("data3-11.txt", "Sesión 4 (ejemplo de Ramanathan 3-11)"),
      ("Wissel.txt, data9-1.txt, intqrt.txt", "Sesión 6 (ejemplos de multicolinealidad)"),
      ("BD_SABI.xlsx", "Sesión 2 (variables dicotómicas)"),
    ]
    files_tbl = "".join(f"<tr><td><code>{a}</code></td><td>{b}</td></tr>" for a, b in files_rows)

    antes = f"""
<section class="doc" id="antes">
  <div class="doc-etq">Ayuda añadida</div>
  <h1>Antes de empezar</h1>
  <aside class="ayuda ayuda-idea"><div class="ayuda-cab"><span class="ayuda-tag">Cómo usar este material</span></div>
  <div class="ayuda-cuerpo">
  <p>Este documento recoge, <strong>sin modificar su contenido</strong>, el material de las sesiones y las prácticas.
  Entre el contenido original encontrarás recuadros de ayuda con este aspecto:</p>
  <ul>
   <li><span class="chip chip-interp">Cómo interpretarlo</span> explica cómo leer un resultado o una idea.</li>
   <li><span class="chip chip-practica">Para la práctica</span> orienta los ejercicios sin darte la solución.</li>
   <li><span class="chip chip-idea">Idea clave</span> y <span class="chip chip-mapa">Mapa del curso</span> resumen conceptos o conectan sesiones.</li>
  </ul>
  <p>Los bloques de <strong>código R</strong> tienen un botón <em>Copiar</em>: pégalo en RStudio y ejecútalo tú mismo.
  El documento no incluye las salidas (tablas y gráficos) para que sea tu ejecución la que las genere.</p>
  </div></aside>

  <h2 id="antes-r">1. Prepara R</h2>
  <p>Instala R y RStudio, y los paquetes que se usan a lo largo del curso (solo hay que hacerlo una vez):</p>
  <pre class="codigo"><code>install.packages(c("readxl", "ggplot2", "corrplot", "tseries", "car", "multcomp", "multiColl", "MASS"))</code></pre>

  <h2 id="antes-datos">2. Descarga los datos</h2>
  <p>Todos los archivos están en la carpeta <code>data</code> del repositorio. Descárgala y deja los archivos en la <strong>misma carpeta</strong> que uses de trabajo, y dile a R que trabaje ahí
  (en RStudio: <em>Session → Set Working Directory → Choose Directory…</em>). Comprueba la carpeta con <code>getwd()</code>.</p>
  <div class="tabla-wrap"><table><thead><tr><th>Archivo</th><th>Dónde se usa</th></tr></thead><tbody>{files_tbl}</tbody></table></div>
  <p class="mini">Si R dice que no encuentra un archivo (<em>cannot open file…</em>), casi siempre es porque la carpeta de trabajo no es la correcta.</p>
</section>
"""

    glosario = f"""
<section class="doc" id="glosario">
  <div class="doc-etq">Ayuda añadida</div>
  <h1>Glosario básico</h1>
  <p>Términos que aparecerán en todas las sesiones. Si ya los conoces, puedes saltarte esta parte.</p>
  <dl class="glos">{glos}</dl>
</section>
<section class="doc" id="guia-summary">
  <div class="doc-etq">Ayuda añadida</div>
  <h1>Cómo leer <code>summary()</code> de un modelo lineal</h1>
  {GUIA_SUMMARY}
</section>
"""

    inicio = """
<section class="hero" id="inicio">
  <p class="kicker">Máster · Técnicas Econométricas</p>
  <h1>Material del alumnado</h1>
  <p class="sub">Sesiones 0 a 6, Prácticas 1 a 4 y guía del caso práctico · Catalina García García</p>
  <p class="intro">Enfoque básico, centrado en la <strong>interpretación</strong> de los resultados y en la <strong>práctica</strong> con R.
  Si no has estudiado econometría antes, empieza por <a href="#antes">Antes de empezar</a> y el <a href="#glosario">Glosario</a>.</p>
</section>
"""

    css = (Path(__file__).parent/"estilo.css").read_text(encoding="utf-8")
    js = (Path(__file__).parent/"app.js").read_text(encoding="utf-8")
    page = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Técnicas Econométricas · Material del alumnado</title>
<style>{css}</style></head>
<body>
<button id="menu-btn" aria-label="Menú">☰ Índice</button>
<nav id="nav">{''.join(nav_html)}</nav>
<main>
{inicio}
{antes}
{glosario}
{''.join(s for _,_,_,s in body_html)}
<footer>Material elaborado a partir de los archivos R Markdown de la asignatura. Los recuadros etiquetados como «Ayuda añadida» no forman parte del material original.</footer>
</main>
<script>{js}</script>
</body></html>"""
    OUT.write_text(page, encoding="utf-8")
    print("OK", OUT, len(page)//1024, "KB")

main()
