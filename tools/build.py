"""Builds the static site: wraps each page body in src/pages with the shared header and footer.
Run: python3 tools/build.py   (output goes to public/)"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "pages"
OUT = ROOT / "public"
SITE = "https://pennerbajac.com"

PHONE_DISPLAY = "+595 972 331208"
WHATSAPP = "https://wa.me/595972331208"
EMAIL = "info@pennerbajac.com"
CONSULT = "mailto:info@pennerbajac.com?subject=Consultation%20request"

NAV = [("/residency/", "Residency"), ("/citizenship/", "Citizenship"), ("/tax-residency/", "Tax residency"),
       ("/#hotel", "Hotel"), ("/#faq", "FAQ")]


def header(path):
    links = "\n".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == path else ""}>{label}</a>' for href, label in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
<div class="wrap">
<a class="logo" href="/" aria-label="Penner-Bajac home"><img src="/assets/img/logo-penner-bajac-white.png" alt="Penner-Bajac, Migraciones Paraguay" width="510" height="135"></a>
<nav class="main-nav" aria-label="Main">
{links}
</nav>
<a class="btn btn-primary header-cta" href="/#contact">Book a consultation</a>
</div>
</header>'''


def footer():
    return f'''<footer class="site-footer">
<div class="wrap">
<div class="col brand">
<img src="/assets/img/logo-penner-bajac-white.png" alt="Penner-Bajac, Migraciones Paraguay" width="510" height="135" loading="lazy">
<span>The original Paraguay immigration specialists since 1990</span>
</div>
<div class="col">
<span>Del Maestro 1416, 1849 Asunción, Paraguay</span>
<span>Phone and WhatsApp: <a href="tel:+595972331208">{PHONE_DISPLAY}</a></span>
<a href="mailto:{EMAIL}">{EMAIL}</a>
</div>
<div class="col">
<a href="/residency/">Residency</a>
<a href="/citizenship/">Citizenship</a>
<a href="/tax-residency/">Tax residency</a>
</div>
<div class="col">
<a href="/imprint/">Imprint</a>
<a href="/privacy-policy/">Privacy policy</a>
</div>
</div>
<div class="copyright">© 2026 Penner-Bajac. All rights reserved.<span class="credit">Website concept, design and hosting by <a href="https://blackcat.marketing" target="_blank" rel="noopener">BlackCat Marketing LLC</a></span></div>
</footer>'''


ORG = {
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "@id": SITE + "/#organization",
    "name": "Penner-Bajac",
    "alternateName": ["Penner & Bajac", "Penner Bajac Migraciones Paraguay"],
    "description": "Paraguay immigration consultancy since 1990: temporary and permanent residency, citizenship, cédula, tax residency and relocation support.",
    "url": SITE + "/",
    "logo": SITE + "/assets/img/logo-penner-bajac-white.png",
    "image": SITE + "/assets/img/hero-team-hotel.jpg",
    "telephone": "+595972331208",
    "email": EMAIL,
    "foundingDate": "1990",
    "founder": {"@type": "Person", "name": "Werner Penner"},
    "address": {"@type": "PostalAddress", "streetAddress": "Del Maestro 1416", "postalCode": "1849",
                "addressLocality": "Asunción", "addressCountry": "PY"},
    "areaServed": "Worldwide",
    "knowsLanguage": ["en", "de", "es", "nl"],
}


def page(path, title, description, body, schema_extra=None):
    schemas = [ORG] + (schema_extra or [])
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    canonical = SITE + path
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/img/hero-team-hotel.jpg">
<meta name="theme-color" content="#1F3D2B">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/dm-serif-display-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/dm-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css">
{ld}
</head>
<body>
{header(path)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''


def faq_schema(html):
    qa = re.findall(r"<summary>(.*?)</summary>(.*?)</details>", html, re.S)
    items = []
    for q, a in qa:
        text = re.sub(r"<[^>]+>", " ", a)
        text = re.sub(r"\s+", " ", text).strip()
        items.append({"@type": "Question", "name": q.strip(), "acceptedAnswer": {"@type": "Answer", "text": text}})
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": items}


def breadcrumb(name, path):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": SITE + path}]}


PAGES = [
    # (source file, url path, title, meta description, breadcrumb name or None)
    ("index.html", "/", "Penner-Bajac | The original Paraguay immigration specialists since 1990",
     "Residency and citizenship in Paraguay for individuals, families and investors. Since 1990, with our own hotel and office in one building in Asunción.", None),
    ("residency.html", "/residency/", "Residency in Paraguay | Penner-Bajac",
     "How Paraguay residency works: temporary residency for two years, then permanent residency for 10 years. Guided by Penner-Bajac since 1990.", "Residency"),
    ("citizenship.html", "/citizenship/", "Paraguayan citizenship | Penner-Bajac",
     "How Paraguay residency can lead to citizenship, how long it takes and why living in Paraguay is required. Guided by Penner-Bajac.", "Citizenship"),
    ("tax-residency.html", "/tax-residency/", "Tax residency in Paraguay | Penner-Bajac",
     "Paraguay taxes income earned in Paraguay, not income earned abroad. Penner-Bajac handles your RUC and tax residency certificate.", "Tax residency"),
    ("imprint.html", "/imprint/", "Imprint | Penner-Bajac", "Legal information about Penner-Bajac.", "Imprint"),
    ("privacy-policy.html", "/privacy-policy/", "Privacy policy | Penner-Bajac", "How Penner-Bajac handles personal data.", "Privacy policy"),
    ("404.html", "/404.html", "Page not found | Penner-Bajac", "This page does not exist.", None),
]


CHECK = '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#A84B2A" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>'

CTA_BAND = """<section class="cta-band" id="contact">
<div class="narrow stack" style="align-items:center;gap:22px">
<h2>Start with a conversation</h2>
<p>Whether you want to move now or want a second residency for later, book a consultation. We will show you the best route for your situation, based on more than 35 years of experience.</p>
<div class="btn-row" style="padding-top:8px">
<a class="btn btn-primary" href="{{CONSULT}}">Book a consultation</a>
<a class="btn btn-outline-light" href="{{WHATSAPP}}" target="_blank" rel="noopener">Message us on WhatsApp</a>
</div>
<p style="font-size:17px">Or call us at <a href="tel:+595972331208" style="color:var(--white)">{{PHONE}}</a> · <a href="mailto:{{EMAIL}}" style="color:var(--white)">{{EMAIL}}</a></p>
</div>
</section>"""


def subst(html):
    html = html.replace("{{CTA_BAND}}", CTA_BAND).replace("{{CHECK}}", CHECK)
    return (html.replace("{{CONSULT}}", CONSULT).replace("{{WHATSAPP}}", WHATSAPP)
                .replace("{{EMAIL}}", EMAIL).replace("{{PHONE}}", PHONE_DISPLAY))


def main():
    for src, path, title, desc, crumb in PAGES:
        body = subst((SRC / src).read_text())
        extra = []
        if src == "index.html":
            extra.append(faq_schema(body))
        if crumb:
            extra.append(breadcrumb(crumb, path))
        out = OUT / ("404.html" if src == "404.html" else path.strip("/") + "/index.html" if path != "/" else "index.html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(path, title, desc, body, extra))
        print("built", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
