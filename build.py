#!/usr/bin/env python3
"""Kapak + içerik parçasını birleştirip Chrome ile A4 PDF üretir.
Kullanım:
  python3 build.py 9          -> content/g9.json + g9.html (matematik)
  python3 build.py fiz9       -> content/fiz9.json + fiz9.html (ders bilgisi json'dan)
  python3 build.py all        -> tüm matematik kitapçıkları
Derleme sonunda sayfadan taşan öğe varsa UYARI basar (taşma Chrome'un tüm
belgeyi küçültmesine yol açar, mutlaka düzeltilmeli)."""
import json, subprocess, sys, pathlib, html, re

ROOT = pathlib.Path(__file__).parent
CSS = (ROOT / "style.css").read_text(encoding="utf-8")

# Zekacademy logosu (sitedeki resmi SVG): altbilgide ve kapakta kullanılır
import base64 as _b64
_LOGO = (ROOT / "zekacademy.svg").read_text(encoding="utf-8")
LOGO_SVG = lambda w, h: _LOGO.replace('class="zl" role="img" aria-label="Zekacademy"',
                                      f'width="{w}" height="{h}" role="img" aria-label="Zekacademy"', 1)
_LOGO_URI = "data:image/svg+xml;base64," + _b64.b64encode(LOGO_SVG(86, 14.4).encode()).decode()
CSS = CSS.replace('@bottom-left{content:"Hazırlayan: Zekacademy";',
                  '@bottom-left{content:"Hazırlayan:  " url("' + _LOGO_URI + '");')
CSS += ".cover .foot b.zk{display:flex;align-items:center;gap:2.5mm;color:var(--mute);font-size:9pt;font-weight:600}.cover .foot b.zk svg{display:block}"


def key_of(arg):
    return f"g{arg}" if str(arg).isdigit() else str(arg)


def ders_bilgi(meta):
    ders = meta.get("ders", "MATEMATİK")          # büyük harf, kapakta görünen
    dosya = meta.get("ders_dosya", "Matematik")    # dosya adında
    ikon = meta.get("ikon", "∑")
    return ders, dosya, ikon


def cover(meta):
    ders, _, ikon = ders_bilgi(meta)
    konular = "".join(
        f'<li>{html.escape(k["ad"])}<small>{html.escape(k.get("kod", ""))}</small></li>'
        for k in meta["konular"]
    )
    kutular = "".join(f"<div><b>{html.escape(a)}</b>{html.escape(b)}</div>" for a, b in meta.get("kutular", [
        ["Konu anlatımı", "Her konu sıfırdan, adım adım ve örneklerle."],
        ["Çözümlü sorular", "Yazılı tarzı açık uçlu sorular ve tam çözümleri."],
        ["Deneme yazılısı", "Puanlı deneme sınavı ve cevap anahtarı."]]))
    return f"""
<section class="cover">
  <div class="band"></div>
  <div class="brand"><div class="logo"><i>{html.escape(ikon)}</i>OYSS YAZILI KOÇUM</div><div class="yil">2026 – 2027</div></div>
  <div class="title">
    <div class="ders">{html.escape(ders)} · {html.escape(meta.get('ders_alt', 'YAZILIYA SIFIRDAN HAZIRLIK'))}</div>
    <div class="sinif">{meta['sinif']}. Sınıf</div>
    <div class="alt">{html.escape(meta.get('alt', '1. Dönem 1. Ortak Yazılı'))}</div>
  </div>
  <div class="card">
    <h3>BU KİTAPÇIKTA</h3>
    <ol>{konular}</ol>
  </div>
  <div class="icerik">{kutular}</div>
  <div class="foot"><span>{html.escape(meta.get('kapak_alt', 'MEB 2026-2027 konu-soru dağılım tablosuna göre hazırlanmıştır.'))}</span><b class="zk">Hazırlayan{LOGO_SVG(172, 28.8)}</b></div>
</section>"""


TASMA_JS = """<script>window.addEventListener('load',()=>{const W=document.documentElement.clientWidth;const r=[];
document.querySelectorAll('body *').forEach(e=>{const b=e.getBoundingClientRect();if(b.right>W+2&&!e.closest('.cover'))r.push(e.tagName+'.'+(e.className&&e.className.baseVal===undefined?e.className:'')+' sağ='+Math.round(b.right)+'px: '+(e.textContent||'').trim().slice(0,50).replace(/\\s+/g,' '))});
const p=document.createElement('pre');p.id='TASMA';p.textContent=r.slice(0,8).join('\\n');document.body.appendChild(p)})</script>"""


def tasma_kontrol(out_html):
    dbg = out_html.with_suffix(".dbg.html")
    dbg.write_text(out_html.read_text(encoding="utf-8").replace("</body>", TASMA_JS + "</body>"), encoding="utf-8")
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--window-size=680,1000", "--virtual-time-budget=4000", "--dump-dom", dbg.as_uri()],
                       capture_output=True, text=True)
    dbg.unlink(missing_ok=True)
    m = re.search(r'<pre id="TASMA">(.*?)</pre>', r.stdout, re.S)
    if m and m.group(1).strip():
        print("UYARI: Sayfa genişliğinden taşan öğeler var (belge küçülür!). Düzelt:\n" + html.unescape(m.group(1)))


# Fen dersleri (Fen Bilimleri, Fizik, Kimya, Biyoloji) turuncu temayla basılır;
# matematik yeşil kalır. Yeşil tonlar derleme anında turuncu karşılıklarıyla değiştirilir.
TURUNCU = {
    "#178a4e": "#d8650e",   # ana renk
    "#0f6638": "#9c4a0a",   # koyu
    "#e8f6ee": "#fdeedf",   # açık zemin
    "#f4fbf7": "#fff8f0",   # çok açık zemin
    "#bfe3cd": "#f5cfa6",   # kural kutusu kenarı
    "#a9d6bb": "#efbd8a",   # çözüm ayracı
    "#cdeedb": "#fbd9b5",   # vurgu
    "#d5e2da": "#ecdccd",   # çizgi
    "#e3ebe6": "#f1e6db",   # ızgara
    "#e1e8e4": "#efe5dc",
    "#cfd9d3": "#e6d6c8",
    "rgba(15,102,56": "rgba(156,74,10",
    # "Dikkat" kutusu turuncu temada sarıya kayar ki ana renkle karışmasın
    "--amber:#b7740b": "--amber:#8f7400",
    "--amber-l:#fff5e1": "--amber-l:#fffbdc",
    "border-color:#f1d9a6": "border-color:#ebdd8c",
}


# Sözel dersler (Türkçe, Edebiyat, Sosyal, Tarih, İnkılap, Coğrafya, Felsefe, Din, İngilizce) mavi temayla basılır.
MAVI = {
    "#178a4e": "#2457c5", "#0f6638": "#173c8c", "#e8f6ee": "#e8effc", "#f4fbf7": "#f5f8fe",
    "#bfe3cd": "#c3d4f3", "#a9d6bb": "#a7c0ee", "#cdeedb": "#d3e0f8", "#d5e2da": "#d6deec",
    "#e3ebe6": "#e4e9f2", "#e1e8e4": "#e2e7f0", "#cfd9d3": "#cfd8e7", "rgba(15,102,56": "rgba(23,60,140",
}
FEN = {"FEN BİLİMLERİ", "FİZİK", "KİMYA", "BİYOLOJİ"}


def tema(doc, ders):
    if ders == "MATEMATİK":
        return doc
    for a, b in (TURUNCU if ders in FEN else MAVI).items():
        doc = doc.replace(a, b)
    return doc


def build(arg, check=True):
    key = key_of(arg)
    meta = json.loads((ROOT / f"content/{key}.json").read_text(encoding="utf-8"))
    body = (ROOT / f"content/{key}.html").read_text(encoding="utf-8")
    ders, dosya, _ = ders_bilgi(meta)
    n = meta["sinif"]
    ust = meta.get("ust", f"{n}. SINIF {ders} · 1. DÖNEM 1. YAZILI")
    doc = f"""<!doctype html><html lang="tr"><head><meta charset="utf-8">
<title>{html.escape(meta.get("baslik", f"{n}. Sınıf {dosya} 1. Dönem 1. Yazılı Hazırlık"))}</title>
<style>{CSS.replace('content:string(sinif)', f'content:"{ust}"')}</style></head><body>
{cover(meta) if meta.get("kapak", True) else ""}
{body}
</body></html>"""
    doc = tema(doc, ders)
    if ders == "İNGİLİZCE":  # Türkçe büyük harf dönüşümü İngilizce sözcükleri bozar (WİLD); etiketler olduğu gibi yazılır
        doc = doc.replace("</head>", "<style>.kutu > .et{text-transform:none;letter-spacing:.02em}</style></head>", 1)
    out_html = ROOT / f"out/{key}.html"
    out_html.write_text(doc, encoding="utf-8")
    pdf = ROOT / ("out/" + meta.get("dosya_ad", f"{n}-Sinif-{dosya}-1-Donem-1-Yazili-Hazirlik") + ".pdf")
    subprocess.run([
        "google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
        "--no-pdf-header-footer", "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={pdf}", out_html.as_uri()
    ], check=True, capture_output=True)
    print("OK", pdf.name)
    if check:
        tasma_kontrol(out_html)
    return pdf


if __name__ == "__main__":
    arg = sys.argv[1]
    for a in ([5, 6, 7, 8, 9, 10, 11, 12] if arg == "all" else [arg]):
        build(a)
