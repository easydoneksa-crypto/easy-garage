#!/usr/bin/env python3
"""Build the Easy Garage knowledge guide (fault guide + parts guide) in Arabic and English.

Source: src/guide/content/{lang}-{section}.md  — articles separated by lines that start with
    === slug | Title | Meta description | game-link-hint
Output: guide/{lang}/index.html, guide/{lang}/{slug}.html, about.html, contact.html and sitemap.xml

    python3 src/guide/build_guide.py
"""
import html, json, os, re, datetime
import markdown

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SRC))
SITE = "https://easygaragesimulator.com"
TODAY = datetime.date.today().isoformat()
LANGS = ["ar", "en"]
SECTIONS = ["faults", "parts"]

T = {
 "ar": dict(dir="rtl", guide="الدليل", faults="دليل الأعطال", parts="دليل القطع", play="العب الآن",
            hub_title="دليل إيزي كراج: أعطال السيارات وقطعها", hub_desc="شرح مبسّط لأشهر أعطال السيارات وطريقة تشخيصها، ووظيفة كل قطعة في المحرك والكهرباء، مع تجربة عملية داخل لعبة Easy Garage.",
            hub_lead="مقالات قصيرة تشرح كيف تفكّر مثل الفني: وش وظيفة القطعة، وكيف يبان عطلها، ووش تقيس قبل ما تبدّل أي شي.",
            faults_lead="من الأعراض إلى السبب: خطوات تشخيص مرتبة لأشهر المشاكل.", parts_lead="وش تسوي كل قطعة، وكيف تخرب، وكيف تفحصها.",
            try_title="جرّبها بنفسك", try_body="في لعبة Easy Garage تقدر تطبّق هالخطوات على سيارة افتراضية: تقيس بالملتيميتر، وتقرأ الأكواد، وتصلّح بأقل تكلفة.",
            try_btn="افتح اللعبة", related="مقالات قريبة", back="كل المقالات", updated="آخر تحديث",
            safety="هذا المحتوى تعليمي ومبسّط. السيارات الحقيقية تختلف، وبعض الأعمال خطرة (الكهرباء، الوقود، سائل التبريد الحار). ارجع لدليل سيارتك أو لفني مؤهّل قبل أي إصلاح.",
            about="من نحن", contact="تواصل معنا", privacy="سياسة الخصوصية", terms="شروط الاستخدام", other="English",
            min_read="دقائق قراءة", home="الرئيسية"),
 "en": dict(dir="ltr", guide="Guide", faults="Fault guide", parts="Parts guide", play="Play now",
            hub_title="Easy Garage Guide: car faults and car parts explained", hub_desc="Plain-language guides to common car faults and how to diagnose them, plus what each engine and electrical part does, with hands-on practice in the Easy Garage game.",
            hub_lead="Short articles that teach you to think like a technician: what a part does, how it fails, and what to measure before you replace anything.",
            faults_lead="From symptom to cause: step-by-step diagnosis of the most common problems.", parts_lead="What each part does, how it fails, and how to test it.",
            try_title="Try it yourself", try_body="In Easy Garage you can practise these steps on a virtual car: measure with the multimeter, read the codes and fix it at the lowest cost.",
            try_btn="Open the game", related="Related articles", back="All articles", updated="Last updated",
            safety="This is simplified educational content. Real vehicles differ, and some work is dangerous (electrical systems, fuel, hot coolant). Check your vehicle's manual or a qualified technician before any repair.",
            about="About", contact="Contact", privacy="Privacy policy", terms="Terms", other="العربية",
            min_read="min read", home="Home"),
}

CSS = """
:root{--bg:#14171b;--panel:#1d2126;--panel2:#22272d;--line:#2c3138;--ink:#eef1f4;--mute:#9aa3ad;--body:#d4d9de;--y:#ffc61a;--y2:#ffb000}
*{box-sizing:border-box}html,body{margin:0;background:var(--bg);color:var(--ink)}
body{font:17px/1.8 "IBM Plex Sans Arabic","Inter",system-ui,sans-serif}
html[lang=en] body{font-family:"Inter","IBM Plex Sans Arabic",system-ui,sans-serif;line-height:1.7}
a{color:var(--y)}img{max-width:100%;height:auto}
.wrap{max-width:1100px;margin:0 auto;padding:0 16px}
header{position:sticky;top:0;z-index:10;background:#14171bee;backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.nav{display:flex;align-items:center;gap:14px;height:60px}
.logo{display:flex;align-items:center;gap:10px;font-weight:800;font-size:18px;text-decoration:none;color:var(--ink)}
.logo img{width:34px;height:34px;border-radius:8px}
.nav .sp{flex:1}.nav a.l{color:var(--mute);text-decoration:none;font-size:15px}.nav a.l:hover{color:var(--ink)}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--y);color:#111;font-weight:800;text-decoration:none;border-radius:10px;padding:8px 16px;font-size:15px}
.btn.lg{padding:12px 22px;font-size:17px;border-radius:12px}
.crumbs{color:var(--mute);font-size:14px;margin:26px 0 6px}.crumbs a{color:var(--mute);text-decoration:none}.crumbs a:hover{color:var(--ink)}
.art{max-width:760px;margin:0 auto;padding:0 16px 40px}
.art h1{font-size:clamp(28px,4.4vw,40px);line-height:1.25;margin:6px 0 12px}
.meta{color:var(--mute);font-size:14px;margin-bottom:22px}
.art h2{font-size:24px;margin:38px 0 10px;line-height:1.35}.art h3{font-size:19px;margin:26px 0 6px}
.art p,.art li{color:var(--body)}.art li{margin:4px 0}.art strong{color:var(--ink)}
.art table{width:100%;border-collapse:collapse;font-size:15px;margin:14px 0;display:block;overflow-x:auto}
.art th,.art td{border:1px solid var(--line);padding:9px 11px;text-align:start;vertical-align:top}.art th{color:var(--y);background:var(--panel)}
.art blockquote{margin:20px 0;padding:14px 18px;background:var(--panel);border-inline-start:4px solid var(--y);border-radius:8px}.art blockquote p{margin:0;color:var(--ink)}
.art code{background:var(--panel2);border:1px solid var(--line);border-radius:6px;padding:1px 6px;font-size:.92em;direction:ltr;unicode-bidi:isolate}
.try{margin:36px 0;padding:22px;border-radius:16px;background:linear-gradient(135deg,#2b2410,#1d2126 70%);border:1px solid #5a4a12;display:grid;gap:10px}
.try h2{margin:0;font-size:21px}.try p{margin:0}
.safety{font-size:14px;color:var(--mute);border-top:1px solid var(--line);padding-top:16px;margin-top:30px}
.rel{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px;margin-top:12px}
.card{display:block;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px;text-decoration:none;color:var(--ink);transition:border-color .15s,transform .15s}
.card:hover{border-color:var(--y);transform:translateY(-2px)}.card b{display:block;font-size:16.5px;line-height:1.4;margin-bottom:6px}.card span{color:var(--mute);font-size:14px;line-height:1.55;display:block}
.hub{max-width:1100px;margin:0 auto;padding:10px 16px 50px}.hub h1{font-size:clamp(30px,4.6vw,44px);line-height:1.25;margin:8px 0 12px}.hub .lead{color:var(--mute);max-width:62ch;font-size:18px}
.hub h2{font-size:26px;margin:40px 0 4px}.hub .sub{color:var(--mute);margin:0 0 14px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px}
.ix{display:inline-block;font-size:12px;font-weight:700;color:var(--y);letter-spacing:.04em;margin-bottom:6px}
footer{border-top:1px solid var(--line);color:var(--mute);font-size:14px;padding:24px 0 40px}
footer .wrap{display:flex;flex-wrap:wrap;gap:16px;align-items:center}footer a{color:var(--mute);text-decoration:none}footer a:hover{color:var(--ink)}footer .sp{flex:1}
@media(max-width:640px){.nav a.l.hide{display:none}body{font-size:16.5px}}
"""

HEAD_COMMON = """<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600;700&family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
<meta name="google-adsense-account" content="ca-pub-6936703685284243">
<script src="/consent.js"></script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6936703685284243" crossorigin="anonymous"></script>
"""

def esc(s): return html.escape(s, quote=True)

def parse(lang, section):
    path = f"{SRC}/content/{lang}-{section}.md"
    txt = open(path, encoding="utf8").read()
    arts = []
    for block in re.split(r"^=== ", txt, flags=re.M)[1:]:
        head, _, body = block.partition("\n")
        slug, title, desc, game = [x.strip() for x in head.split("|")]
        arts.append(dict(slug=slug, title=title, desc=desc, game=game, md=body.strip(), section=section, lang=lang))
    return arts

def header(lang, alt_href):
    t = T[lang]
    return f"""<header><div class="wrap nav">
<a class="logo" href="/"><img src="/img/icon-512.png" alt="">Easy Garage</a><span class="sp"></span>
<a class="l hide" href="/guide/{lang}/#faults">{t['faults']}</a><a class="l hide" href="/guide/{lang}/#parts">{t['parts']}</a>
<a class="l" href="{alt_href}" hreflang="{'en' if lang=='ar' else 'ar'}">{t['other']}</a>
<a class="btn" href="/{lang}/">{t['play']}</a></div></header>"""

def footer(lang):
    t = T[lang]
    return f"""<footer><div class="wrap"><span>© 2026 Easy Garage</span><span class="sp"></span>
<a href="/guide/{lang}/">{t['guide']}</a><a href="/about.html">{t['about']}</a><a href="/contact.html">{t['contact']}</a><a href="/privacy.html">{t['privacy']}</a><a href="/terms.html">{t['terms']}</a></div></footer>"""

def page(lang, title, desc, canon, alt, body, jsonld):
    t = T[lang]; other = "en" if lang == "ar" else "ar"
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{t['dir']}">
<head>
{HEAD_COMMON}<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{canon}">
<link rel="alternate" hreflang="{lang}" href="{SITE}{canon}"><link rel="alternate" hreflang="{other}" href="{SITE}{alt}">
<meta property="og:type" content="article"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}/img/og.jpg"><meta property="og:url" content="{SITE}{canon}">
<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
{header(lang, alt)}
{body}
{footer(lang)}
</body></html>
"""

def words(md): return len(re.findall(r"\w+", md))

def build():
    allarts = {l: {s: parse(l, s) for s in SECTIONS} for l in LANGS}
    for l in LANGS:
        for s in SECTIONS:
            assert [a["slug"] for a in allarts[l][s]] == [a["slug"] for a in allarts["en"][s]], (l, s, "slugs must match")
    urls = []
    for l in LANGS:
        t = T[l]; other = "en" if l == "ar" else "ar"
        os.makedirs(f"{ROOT}/guide/{l}", exist_ok=True)
        for s in SECTIONS:
            arts = allarts[l][s]
            for i, a in enumerate(arts):
                body_html = markdown.markdown(a["md"], extensions=["tables", "sane_lists"])
                rel = [arts[(i + k) % len(arts)] for k in (1, 2, 3)]
                mins = max(3, round(words(a["md"]) / 200))
                canon = f"/guide/{l}/{a['slug']}.html"; alt = f"/guide/{other}/{a['slug']}.html"
                rel_html = "".join(f'<a class="card" href="{r["slug"]}.html"><b>{esc(r["title"])}</b><span>{esc(r["desc"])}</span></a>' for r in rel)
                body = f"""<main class="art">
<div class="crumbs"><a href="/">{t['home']}</a> › <a href="/guide/{l}/">{t['guide']}</a> › <a href="/guide/{l}/#{s}">{t[s]}</a></div>
<h1>{esc(a['title'])}</h1>
<div class="meta">{t['updated']}: {TODAY} · {mins} {t['min_read']}</div>
{body_html}
<div class="try"><h2>🔧 {t['try_title']}</h2><p>{esc(a['game'])}</p><p>{t['try_body']}</p><p><a class="btn lg" href="/{l}/">{t['try_btn']}</a></p></div>
<h2>{t['related']}</h2><div class="rel">{rel_html}</div>
<p class="safety">⚠️ {t['safety']}</p>
<p><a href="/guide/{l}/">← {t['back']}</a></p>
</main>"""
                jl = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
                      "inLanguage": l, "dateModified": TODAY, "image": f"{SITE}/img/og.jpg",
                      "author": {"@type": "Organization", "name": "Easy Garage"}, "publisher": {"@type": "Organization", "name": "Easy Garage", "logo": {"@type": "ImageObject", "url": f"{SITE}/img/icon-512.png"}},
                      "mainEntityOfPage": f"{SITE}{canon}"}
                open(f"{ROOT}{canon}", "w", encoding="utf8").write(page(l, f"{a['title']} | Easy Garage", a["desc"], canon, alt, body, jl))
                urls.append(canon)
        # hub
        secs = ""
        for s in SECTIONS:
            cards = "".join(f'<a class="card" href="{a["slug"]}.html"><span class="ix">{i+1:02d}</span><b>{esc(a["title"])}</b><span>{esc(a["desc"])}</span></a>' for i, a in enumerate(allarts[l][s]))
            secs += f'<h2 id="{s}">{t[s]}</h2><p class="sub">{t[s+"_lead"]}</p><div class="cards">{cards}</div>'
        hub_body = f"""<main class="hub"><div class="crumbs"><a href="/">{t['home']}</a> › {t['guide']}</div>
<h1>{t['hub_title']}</h1><p class="lead">{t['hub_lead']}</p>
<p><a class="btn lg" href="/{l}/">🔧 {t['play']}</a></p>
{secs}
<p class="safety">⚠️ {t['safety']}</p></main>"""
        jl = {"@context": "https://schema.org", "@type": "CollectionPage", "name": t["hub_title"], "description": t["hub_desc"], "inLanguage": l, "url": f"{SITE}/guide/{l}/"}
        open(f"{ROOT}/guide/{l}/index.html", "w", encoding="utf8").write(page(l, t["hub_title"], t["hub_desc"], f"/guide/{l}/", f"/guide/{other}/", hub_body, jl))
        urls.append(f"/guide/{l}/")
    # sitemap
    base = ["/", "/ar/", "/en/", "/it/", "/es/", "/zh/", "/ru/", "/ja/", "/tr/", "/about.html", "/contact.html", "/privacy.html", "/terms.html"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in base + sorted(set(urls)))
    sm += "</urlset>\n"
    open(f"{ROOT}/sitemap.xml", "w", encoding="utf8").write(sm)
    print("pages:", len(urls), "| words en:", sum(words(a["md"]) for s in SECTIONS for a in allarts["en"][s]), "| ar:", sum(words(a["md"]) for s in SECTIONS for a in allarts["ar"][s]))

if __name__ == "__main__":
    build()
