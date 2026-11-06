#!/usr/bin/env python3
"""8 sınıfın PDF'ini paket kapağı + içindekiler ile tek dosyada birleştirir."""
import json, glob, html, subprocess, pathlib, re
from pypdf import PdfReader, PdfWriter

ROOT = pathlib.Path(__file__).parent
GRADES = [5, 6, 7, 8, 9, 10, 11, 12]
import build
CSS = build.CSS

files = {n: str(ROOT / f"out/{n}-Sinif-Matematik-1-Donem-1-Yazili-Hazirlik.pdf") for n in GRADES}
counts = {n: len(PdfReader(files[n]).pages) for n in GRADES}
start, p = {}, 3
for n in GRADES:
    start[n] = p
    p += counts[n]
total = p - 1

rows = ""
for n in GRADES:
    meta = json.loads((ROOT / f"content/g{n}.json").read_text(encoding="utf-8"))
    konular = [k["ad"] for k in meta["konular"] if "Deneme" not in k["ad"] and "Tekrar" not in k["ad"]]
    rows += f"""<div class="ic-sat"><div class="ic-no">{n}<small>SINIF</small></div>
<div class="ic-konu">{' · '.join(html.escape(k) for k in konular)}</div>
<div class="ic-sayfa"><b>{start[n]}</b><small>{counts[n]} sayfa</small></div></div>"""

extra = """
.cover .title .sinif{font-size:44pt}
.paket-grid{position:absolute;top:104mm;left:18mm;right:18mm;display:grid;grid-template-columns:repeat(4,1fr);gap:4mm;z-index:3}
.paket-grid div{background:#fff;border:1px solid var(--line);border-radius:3.5mm;padding:6mm 4mm;text-align:center;box-shadow:0 1.5mm 4mm rgba(15,102,56,.14)}
.paket-grid b{display:block;font-size:26pt;font-weight:800;color:var(--g);line-height:1}
.paket-grid span{font-size:8.5pt;color:var(--mute);font-weight:600;letter-spacing:.08em}
.ic{break-before:page}
.ic-sat{display:grid;grid-template-columns:22mm 1fr 24mm;gap:4mm;align-items:center;border:1px solid var(--line);border-radius:3mm;padding:3.2mm 4mm;margin-bottom:3mm;break-inside:avoid}
.ic-no{background:var(--g);color:#fff;border-radius:2.5mm;text-align:center;font-weight:800;font-size:20pt;line-height:1;padding:2.5mm 0}
.ic-no small{display:block;font-size:6.5pt;letter-spacing:.14em;margin-top:1mm;opacity:.9}
.ic-konu{font-size:9.6pt;line-height:1.45}
.ic-sayfa{text-align:right}
.ic-sayfa b{display:block;font-size:18pt;color:var(--g-d);line-height:1}
.ic-sayfa small{font-size:7.6pt;color:var(--mute)}
"""

kutular = "".join(f"<div><b>{n}</b><span>SINIF</span></div>" for n in GRADES)
doc = f"""<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>Matematik 1. Dönem 1. Yazılı Full Paket</title>
<style>{CSS.replace('content:string(sinif)', 'content:"MATEMATİK 1. DÖNEM 1. YAZILI · FULL PAKET"')}{extra}</style></head><body>
<section class="cover">
  <div class="band"></div>
  <div class="brand"><div class="logo"><i>∑</i>OYSS YAZILI KOÇUM</div><div class="yil">2026 – 2027</div></div>
  <div class="title">
    <div class="ders">MATEMATİK · YAZILIYA SIFIRDAN HAZIRLIK</div>
    <div class="sinif">FULL PAKET</div>
    <div class="alt">1. Dönem 1. Ortak Yazılı · 5–12. Sınıflar</div>
  </div>
  <div class="paket-grid">{kutular}</div>
  <div class="icerik">
    <div><b>8 sınıf, tek dosya</b>5. sınıftan 12. sınıfa tüm kitapçıklar.</div>
    <div><b>{total} sayfa</b>Konu anlatımı, çözümlü sorular, hızlı tekrar.</div>
    <div><b>8 deneme yazılısı</b>Her sınıfa 100 puanlık deneme ve cevap anahtarı.</div>
  </div>
  <div class="foot"><span>MEB 2026-2027 konu-soru dağılım tablolarına göre hazırlanmıştır.</span><b class="zk">Hazırlayan{build.LOGO_SVG(172, 28.8)}</b></div>
</section>
<section class="ic">
  <div class="konu-bas"><div class="no">≡</div><div class="ad"><h2>İçindekiler</h2><div class="kod">Sayfa numaraları bu dosyadaki sayfayı gösterir. PDF yer işaretlerinden de sınıfa atlayabilirsin.</div></div></div>
  {rows}
</section>
@@GOVDE@@
</body></html>"""

import build
GOVDE = ""
for n in GRADES:
    meta = json.loads((ROOT / f"content/g{n}.json").read_text(encoding="utf-8"))
    body = (ROOT / f"content/g{n}.html").read_text(encoding="utf-8")
    kapak = build.cover(meta)
    # Kapak üzerine konan mutlak konumlu not (ör. 6. sınıf) kapak bölümünün içine taşınır
    m = re.match(r'\s*(<!--.*?-->)?\s*(<div style="position:absolute.*?</div>)', body, re.S)
    if m:
        kapak = kapak.replace("</section>", m.group(2) + "</section>", 1)
        body = body[m.end():]
    GOVDE += kapak + body
doc = doc.replace("@@GOVDE@@", GOVDE)
src = ROOT / "out/paket-on.html"
src.write_text(doc, encoding="utf-8")
on_pdf = ROOT / "out/paket-on.pdf"
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={on_pdf}", src.as_uri()], check=True, capture_output=True)
print("render pages", len(PdfReader(on_pdf).pages), "expected", total)

w = PdfWriter()
w.append(str(on_pdf))  # tek parça: kapak + içindekiler + 8 sınıf
w.add_outline_item("Kapak", 0)
w.add_outline_item("İçindekiler", 1)
for n in GRADES:
    w.add_outline_item(f"{n}. Sınıf Matematik", start[n] - 1)
w.add_metadata({"/Title": "Matematik 1. Dönem 1. Yazılı Full Paket (5-12. Sınıf) - OYSS Yazılı Koçum",
                "/Author": "Zekacademy"})
w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
out = ROOT / "out/Matematik-1-Donem-1-Yazili-Full-Paket-5-12-Sinif.pdf"
with open(out, "wb") as f:
    w.write(f)
print("OK", out.name, len(PdfReader(out).pages), "sayfa", out.stat().st_size // 1024, "KB")
