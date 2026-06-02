#!/usr/bin/env python3
"""
Configure the final domain for the Gabrist multilingual static website.

Usage:
    python configure_domain.py https://example.com

This updates canonical and hreflang links to absolute URLs, writes sitemap.xml,
and adds the sitemap address to robots.txt.
"""
from pathlib import Path
import re, sys
from urllib.parse import urljoin
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parent
SLUGS = [
    "why-plants-need-fertilizer",
    "fertilizer-by-growth-stage",
    "soil-leaf-testing-before-fertilizer",
    "reading-npk-fertilizer-label",
    "four-rights-nutrient-management",
    "nitrogen-balanced-growth",
    "phosphorus-roots-establishment",
    "potassium-fruit-quality-stress",
    "micronutrients-signs-and-diagnosis",
    "zinc-boron-fruit-set",
    "calcium-boron-fruit-quality",
    "humic-fulvic-soil-health",
    "saline-soil-and-fertilization",
    "trichoderma-root-zone-biology",
    "foliar-soil-fertigation-methods",
    "greenhouse-ec-ph-nutrition",
    "orchard-seasonal-nutrition",
    "houseplants-fertilizer-care",
]
if len(sys.argv) != 2 or not sys.argv[1].startswith(("https://", "http://")):
    raise SystemExit("Usage: python configure_domain.py https://your-domain.example")
BASE = sys.argv[1].rstrip("/") + "/"

groups = [
    {"fa":"", "en":"en/", "ar":"ar/"},
    {"fa":"blog/", "en":"en/blog/", "ar":"ar/blog/"},
]
for slug in SLUGS:
    groups.append({"fa":f"blog/{slug}.html", "en":f"en/blog/{slug}.html", "ar":f"ar/blog/{slug}.html"})

def filepath(url_path):
    return ROOT / ("index.html" if url_path == "" else url_path + "index.html" if url_path.endswith("/") else url_path)

def absolute(url_path):
    return urljoin(BASE, url_path)

for group in groups:
    for lang, url_path in group.items():
        f = filepath(url_path)
        text = f.read_text(encoding="utf-8")
        canonical = absolute(url_path)
        text = re.sub(r'<link rel="canonical" href="[^"]*"[^>]*>', f'<link rel="canonical" href="{canonical}">', text)
        for l in ("fa", "en", "ar"):
            text = re.sub(rf'<link rel="alternate" hreflang="{l}" href="[^"]*">', f'<link rel="alternate" hreflang="{l}" href="{absolute(group[l])}">', text)
        text = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*">', f'<link rel="alternate" hreflang="x-default" href="{absolute(group["fa"])}">', text)
        f.write_text(text, encoding="utf-8")

lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for group in groups:
    for lang, path in group.items():
        lines.append('  <url>')
        lines.append(f'    <loc>{xml_escape(absolute(path))}</loc>')
        for alt_lang in ("fa", "en", "ar"):
            lines.append(f'    <xhtml:link rel="alternate" hreflang="{alt_lang}" href="{xml_escape(absolute(group[alt_lang]))}"/>')
        lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{xml_escape(absolute(group["fa"]))}"/>')
        lines.append('  </url>')
lines.append('</urlset>')
(ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {absolute('sitemap.xml')}\n", encoding="utf-8")
print(f"Configured canonical/hreflang URLs and sitemap for {BASE}")
print(f"URLs in sitemap: {len(groups) * 3}")
