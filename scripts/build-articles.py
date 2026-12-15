#!/usr/bin/env python3
"""Generate the article HTML pages from the markdown sources.

Usage: python3 scripts/build-articles.py

Reads articles/<slug>/en.md and articles/<slug>/fa.md and writes
articles/<slug>/index.html and fa/articles/<slug>/index.html.
Python standard library only.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://h-asadkhanipour.github.io"
SLUGS = ["ai-era-software"]

LANGS = {
    "en": {
        "dir": "ltr",
        "og_locale": "",
        "fonts": "https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap",
        "path": "/articles/{slug}/",
        "home": "/",
        "home_label": "Home",
        "other": "fa",
        "other_label": "فارسی",
        "skip": "Skip to content",
        "top": "Back to top",
        "labels": {
            "toLight": "Switch to light theme",
            "toDark": "Switch to dark theme",
            "light": "Light",
            "dark": "Dark",
        },
    },
    "fa": {
        "dir": "rtl",
        "og_locale": '<meta property="og:locale" content="fa_IR">',
        "fonts": "https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap",
        "path": "/fa/articles/{slug}/",
        "home": "/fa/",
        "home_label": "صفحه اصلی",
        "other": "en",
        "other_label": "English",
        "skip": "پرش به محتوا",
        "top": "بازگشت به بالا",
        "labels": {
            "toLight": "تغییر به تم روشن",
            "toDark": "تغییر به تم تیره",
            "light": "روشن",
            "dark": "تیره",
        },
    },
}

UL = re.compile(r"^- (.*)$")
OL = re.compile(r"^[0-9\u06F0-\u06F9]+[.)]\s+(.*)$")

TEMPLATE = r"""<!DOCTYPE html>
<html lang="@@LANG@@" dir="@@DIR@@">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>@@TITLE@@ — H. Asadkhanipour</title>
<meta name="description" content="@@DESC@@">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#0F1419">
<link rel="canonical" href="@@URL@@">
<link rel="alternate" hreflang="en" href="@@URL_EN@@">
<link rel="alternate" hreflang="fa" href="@@URL_FA@@">
<link rel="alternate" hreflang="x-default" href="@@URL_EN@@">
<meta property="og:type" content="article">
@@OG_LOCALE@@
<meta property="og:title" content="@@TITLE_ATTR@@">
<meta property="og:description" content="@@DESC@@">
<meta property="og:url" content="@@URL@@">
<meta name="twitter:card" content="summary">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%230F1419'/%3E%3Ctext x='32' y='42' font-family='monospace' font-size='28' font-weight='700' text-anchor='middle' fill='%234FD1C5'%3EHA%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="@@FONTS@@" rel="stylesheet">
<link rel="stylesheet" href="/article.css">
<script type="application/ld+json">@@JSONLD@@</script>
<script>
(function(){
  try{
    var t = window.localStorage.getItem('site-theme');
    if(!t && window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches){ t = 'light'; }
    if(t === 'light'){ document.documentElement.setAttribute('data-theme', 'light'); }
  }catch(e){}
})();
</script>
</head>
<body>
<a class="skip" href="#main">@@SKIP@@</a>
<div class="wrap">

  <header class="top" id="top">
    <a class="back" href="@@HOME@@">@@HOME_LABEL@@</a>
    <div class="top-actions">
      <a class="pill" href="@@OTHER_PATH@@" lang="@@OTHER_LANG@@" hreflang="@@OTHER_LANG@@">@@OTHER_LABEL@@</a>
      <button class="pill" id="themeToggle" type="button" aria-label="@@T_TO_LIGHT@@">
        <svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
        <svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z"/></svg>
        <span id="themeLabel">@@T_LIGHT@@</span>
      </button>
    </div>
  </header>

  <main id="main">
    <article>
      <h1>@@H1@@</h1>
      <p class="subtitle">@@SUBTITLE@@</p>
@@BODY@@
    </article>
  </main>

  <footer>
    <div>© 2026 H. Asadkhanipour</div>
    <div>
      <a href="@@HOME@@">@@HOME_LABEL@@</a>
      <a href="@@OTHER_PATH@@" lang="@@OTHER_LANG@@" hreflang="@@OTHER_LANG@@">@@OTHER_LABEL@@</a>
      <a href="#top">@@TOP@@</a>
    </div>
  </footer>

</div>

<script>
(function(){
  var STORAGE_KEY = 'site-theme';
  var L = @@LABELS@@;
  var root = document.documentElement;
  var toggle = document.getElementById('themeToggle');
  var label = document.getElementById('themeLabel');
  var meta = document.querySelector('meta[name="theme-color"]');

  function safeGet(){
    try { return window.localStorage.getItem(STORAGE_KEY); }
    catch(e){ return null; }
  }
  function safeSet(value){
    try { window.localStorage.setItem(STORAGE_KEY, value); }
    catch(e){ /* storage unavailable */ }
  }

  function apply(theme){
    if(theme === 'light'){
      root.setAttribute('data-theme', 'light');
      label.textContent = L.dark;
      toggle.setAttribute('aria-label', L.toDark);
      if(meta){ meta.setAttribute('content', '#F7F5F0'); }
    } else {
      root.removeAttribute('data-theme');
      label.textContent = L.light;
      toggle.setAttribute('aria-label', L.toLight);
      if(meta){ meta.setAttribute('content', '#0F1419'); }
    }
  }

  var saved = safeGet();
  var prefersLight = window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches;
  apply(saved || (prefersLight ? 'light' : 'dark'));

  toggle.addEventListener('click', function(){
    var current = root.getAttribute('data-theme') === 'light' ? 'light' : 'dark';
    var next = current === 'light' ? 'dark' : 'light';
    apply(next);
    safeSet(next);
  });
})();
</script>
</body>
</html>
"""


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(
        r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
        r'<a href="\2" rel="noopener">\1</a>',
        text,
    )
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    return text


def cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")]


def table(rows):
    head = cells(rows[0])
    body = [cells(r) for r in rows[2:]]
    th = "".join('<th scope="col">' + inline(c) + "</th>" for c in head)
    tr = "".join(
        "<tr>" + "".join("<td>" + inline(c) + "</td>" for c in r) + "</tr>"
        for r in body
    )
    return (
        '<div class="table-wrap"><table><thead><tr>'
        + th
        + "</tr></thead><tbody>"
        + tr
        + "</tbody></table></div>"
    )


def convert(md):
    lines = md.splitlines()
    title = ""
    subtitle = ""
    out = []
    para = []

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            del para[:]

    i = 0
    n = len(lines)
    while i < n:
        line = lines[i].rstrip()
        if not line.strip():
            flush()
            i += 1
            continue
        if line.startswith("# "):
            flush()
            title = line[2:].strip()
            i += 1
            continue
        if line.startswith("## "):
            flush()
            out.append("<h2>" + inline(line[3:].strip()) + "</h2>")
            i += 1
            continue
        if (
            title
            and not subtitle
            and not out
            and not para
            and line.startswith("*")
            and line.endswith("*")
        ):
            subtitle = line.strip("*").strip()
            i += 1
            continue
        if line.strip().startswith("|"):
            flush()
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i])
                i += 1
            out.append(table(rows))
            continue
        if UL.match(line):
            flush()
            items = []
            while i < n and UL.match(lines[i].rstrip()):
                items.append(UL.match(lines[i].rstrip()).group(1))
                i += 1
            out.append("<ul>" + "".join("<li>" + inline(t) + "</li>" for t in items) + "</ul>")
            continue
        if OL.match(line):
            flush()
            items = []
            while i < n and OL.match(lines[i].rstrip()):
                items.append(OL.match(lines[i].rstrip()).group(1))
                i += 1
            out.append("<ol>" + "".join("<li>" + inline(t) + "</li>" for t in items) + "</ol>")
            continue
        para.append(line.strip())
        i += 1
    flush()
    return title, subtitle, "\n".join("      " + block for block in out)


def render(lang, slug, title, subtitle, body):
    cfg = LANGS[lang]
    other = LANGS[cfg["other"]]
    paths = {l: LANGS[l]["path"].format(slug=slug) for l in LANGS}
    urls = {l: SITE + paths[l] for l in LANGS}
    jsonld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": title,
        "author": {"@type": "Person", "name": "H. Asadkhanipour", "url": SITE + "/"},
        "inLanguage": lang,
        "mainEntityOfPage": urls[lang],
    }
    values = {
        "LANG": lang,
        "DIR": cfg["dir"],
        "TITLE": html.escape(title, quote=False),
        "TITLE_ATTR": html.escape(title, quote=True),
        "DESC": html.escape(subtitle, quote=True),
        "URL": urls[lang],
        "URL_EN": urls["en"],
        "URL_FA": urls["fa"],
        "OG_LOCALE": cfg["og_locale"],
        "FONTS": cfg["fonts"],
        "JSONLD": json.dumps(jsonld, ensure_ascii=False).replace("</", "<\\/"),
        "SKIP": cfg["skip"],
        "HOME": cfg["home"],
        "HOME_LABEL": cfg["home_label"],
        "OTHER_PATH": paths[cfg["other"]],
        "OTHER_LANG": cfg["other"],
        "OTHER_LABEL": cfg["other_label"],
        "T_TO_LIGHT": cfg["labels"]["toLight"],
        "T_LIGHT": cfg["labels"]["light"],
        "H1": html.escape(title, quote=False),
        "SUBTITLE": inline(subtitle),
        "TOP": cfg["top"],
        "LABELS": json.dumps(cfg["labels"], ensure_ascii=False),
    }
    page = TEMPLATE
    for key, value in values.items():
        page = page.replace("@@" + key + "@@", value)
    return page.replace("@@BODY@@", body)


def main():
    for slug in SLUGS:
        for lang in LANGS:
            src = ROOT / "articles" / slug / (lang + ".md")
            if not src.exists():
                sys.exit("missing " + str(src))
            title, subtitle, body = convert(src.read_text(encoding="utf-8"))
            if not title:
                sys.exit("no '# ' title in " + str(src))
            out = ROOT / LANGS[lang]["path"].format(slug=slug).strip("/") / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(render(lang, slug, title, subtitle, body), encoding="utf-8")
            print("wrote " + str(out.relative_to(ROOT)))


if __name__ == "__main__":
    main()
