#!/usr/bin/env python3
"""1. dönem 2. yazılı statik SEO sayfalarını üretir (main dalı).

Kullanım:  python3 statik_y2.py [--repo /home/claude/oyss-yazili-kocum]

- Veriyi index.html içindeki window.OYK_Y2 (site_y2_yayinla.py doldurur) ve OYK_KOD'dan okur.
- Üretir:  <N>-sinif-1-donem-2-ortak-yazili/index.html  (5–12)
           <N>-sinif-<ders>-1-donem-2-ortak-yazili/index.html  (1. yazılı sayfası olan ya da 2. yazılı verisi olan her ders)
- Şablon (CSS, Zekacademy bandı, üst menü) mevcut 1. yazılı sayfasından alınır.
- Eski 1. yazılı sayfalarına "2. yazılı sayfası →" bağlantısı ekler (bir kez).
- sitemap.xml'e yeni sayfaları ve 2. yazılı PDF'lerini ekler (bir kez; lastmod güncellenir).
İdempotenttir; veri değiştikçe yeniden çalıştır.
"""
import argparse, html, json, pathlib, re, datetime

ap = argparse.ArgumentParser(); ap.add_argument("--repo", default="/home/claude/oyss-yazili-kocum"); ap.add_argument("--lastmod", default="2026-12-14")
A = ap.parse_args(); R = pathlib.Path(A.repo); SITE = "https://oysskocum.com"
e = lambda t: html.escape(str(t if t is not None else ""), quote=True)

SUBJ = [("matematik", "Matematik", range(5, 13)), ("fen-bilimleri", "Fen Bilimleri", range(5, 9)),
        ("fizik", "Fizik", range(9, 13)), ("kimya", "Kimya", range(9, 13)), ("biyoloji", "Biyoloji", range(9, 13)),
        ("turkce", "Türkçe", range(5, 9)), ("turk-dili-ve-edebiyati", "Türk Dili ve Edebiyatı", range(9, 13)),
        ("ingilizce", "İngilizce", range(5, 13)), ("tarih", "Tarih", range(9, 12)), ("inkilap-tarihi", "İnkılap Tarihi", [8, 12]),
        ("cografya", "Coğrafya", range(9, 13)), ("sosyal-bilgiler", "Sosyal Bilgiler", range(5, 8)),
        ("felsefe", "Felsefe", range(10, 13)), ("din-kulturu", "Din Kültürü ve Ahlak Bilgisi", range(5, 13))]
SN = {s: n for s, n, _ in SUBJ}
AY = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
GUN = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
def fmt(d):
    x = datetime.date.fromisoformat(d); return f"{x.day} {AY[x.month-1]} {x.year} {GUN[x.weekday()]}"

idx = (R / "index.html").read_text(encoding="utf-8")
Y2 = json.loads(re.search(r"<script>window\.OYK_Y2=(\{.*?\});</script>", idx, re.S).group(1))
KOD = json.loads(re.search(r"window\.OYK_KOD=(\{.*?\});</script>", idx, re.S).group(1))
cal = Y2.get("cal", {}); ulke = cal.get("ulke", {}); okul = cal.get("okul", ["2027-01-04", "2027-01-15"])
x0, x1 = datetime.date.fromisoformat(okul[0]), datetime.date.fromisoformat(okul[1])
OKUL = f"{x0.day}–{x1.day} {AY[x1.month-1]} {x1.year}"
oyss = cal.get("oyss", {})
KARNE = fmt(cal.get("karne", "2027-01-22"))
SAAT = "Ders saati: günde tek sınav varsa 2. ders saati, iki sınav varsa 2. ve 4. ders saati (40 dakika; okul değiştirebilir)."
def tarih(g, s):
    d = ulke.get(f"{g}:{s}")
    if d: return (f"{fmt(d)} (ülke geneli ortak sınav)", True)
    o = oyss.get(f"{g}:{s}")
    if o: return (f"{fmt(o)} (ortak yazılı, MEB OYSS takvimi)", True)
    return (f"okulun duyurduğu gün (1. dönem {KARNE} günü sona erer)", False)
SOZ = lambda s: s not in ("matematik", "fen-bilimleri", "fizik", "kimya", "biyoloji")

def y1(g, s=None):
    p = R / (f"{g}-sinif-{s}-1-donem-1-ortak-yazili" if s else f"{g}-sinif-1-donem-1-ortak-yazili") / "index.html"
    return p if p.exists() else None

def subjects(g):
    out = []
    for s, n, gs in SUBJ:
        if g not in gs: continue
        pk = f"{g}-{s}"
        if y1(g, s) or any(pk in Y2.get(k, {}) for k in ("dag", "kitap", "formul", "songun", "genel")): out.append(s)
    return out

# ---- şablon (eski 10. sınıf matematik sayfası)
T = (R / "10-sinif-matematik-1-donem-1-ortak-yazili/index.html").read_text(encoding="utf-8")
CSS = re.search(r"<style>.*?</style>", T, re.S).group(0).replace("</style>", ".y2l{margin:14px 0 0}.btn.y{background:#d8650e;box-shadow:0 3px 0 #9c4a0a}.yeni td{background:#fdf3c8}.yb{display:inline-block;margin-left:6px;font-size:11px;font-weight:800;background:#1f9a5f;color:#fff;padding:2px 6px;border-radius:6px}</style>")
TOP = T[T.index('<div class="zbar">'):T.index("</header>") + len("</header>")]

def page(path, title, desc, crumbs, main, ld=()):
    url = f"{SITE}/{path}/"
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + h} for i, (h, n) in enumerate(crumbs)]}
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (bc, *ld))
    foot = "".join(f'<a href="/{g}-sinif-1-donem-2-ortak-yazili/">{g}. sınıf 2. yazılı</a>' for g in range(5, 13))
    doc = f"""<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc[:300])}"><link rel="canonical" href="{url}"><meta name="theme-color" content="#1f9a5f">
<link rel="icon" href="/favicon-48.png?v=2" sizes="48x48"><link rel="icon" href="/favicon.svg?v=2" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2">
<meta property="og:type" content="article"><meta property="og:site_name" content="OYSS Yazılı Koçum"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc[:300])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/favicon-192.png"><meta property="og:locale" content="tr_TR">
{CSS}{lds}</head><body>{TOP}<main class="w"><nav class="bc">{' / '.join(f'<a href="{h}">{e(n)}</a>' for h, n in crumbs[:-1])} / {e(crumbs[-1][1])}</nav>{main}</main>
<footer><div class="w"><p><b>OYSS Yazılı Koçum</b> · 1. dönem 2. ortak yazılıya ücretsiz hazırlık. Millî Eğitim Bakanlığı'nın resmî sitesi değildir; tarih ve kapsamda okulunun ve MEB'in duyurusu esastır.</p><div class="ln">{foot}<a href="/oyss-nedir/">OYSS nedir?</a><a href="/ortak-yazili-takvimi-2026-2027/">Ortak yazılı takvimi</a><a href="/kodlamali-ozetler/">Kodlamalı özet PDF'leri</a></div></div></footer></body></html>"""
    d = R / path; d.mkdir(exist_ok=True); (d / "index.html").write_text(doc, encoding="utf-8")
    return path

def dag_html(D):
    sc = D.get("senaryolar") or []
    if not sc: return ""
    yeni = {str(k).rstrip(".") for k in D.get("yeniKodlar") or []}
    rows = []
    for m in sc:
        for d in m.get("dagilim", []):
            if d["kod"] not in [r[0] for r in rows]: rows.append((d["kod"], d.get("ad", "")))
    rows.sort(key=lambda r: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", r[0])])
    kis = lambda a: re.sub(r"(?i)^senaryo\s*", "S", a or "")
    th = "".join(f"<th>{e(kis(m.get('ad')))}</th>" for m in sc)
    tb = ""
    for k, ad in rows:
        y = k.rstrip(".") in yeni
        tds = "".join(f'<td class="n">{next((d["soru"] for d in m.get("dagilim", []) if d["kod"] == k), "—")}</td>' for m in sc)
        tb += f'<tr class="{"yeni" if y else ""}"><td>{e(k)} {e(ad)}{"<span class=yb>YENİ</span>" if y else ""}</td>{tds}</tr>'
    tot = "".join(f'<td class="n"><b>{sum(int(d.get("soru") or 0) for d in m.get("dagilim", []))}</b></td>' for m in sc)
    return f'<div class="tb"><table><thead><tr><th>Öğrenme çıktısı</th>{th}</tr></thead><tbody>{tb}<tr><td><b>Toplam soru</b></td>{tot}</tr></tbody></table></div>'

made = []
for g in range(5, 13):
    subs = subjects(g)
    if not subs: continue
    for s in subs:
        pk = f"{g}-{s}"; n = SN[s]; D = Y2.get("dag", {}).get(pk) or {}; vids = Y2.get("genel", {}).get(pk) or []
        K = Y2.get("kitap", {}).get(pk); F = Y2.get("formul", {}).get(pk); SG = Y2.get("songun", {}).get(pk)
        t, ul = tarih(g, s); sc = D.get("senaryolar") or []
        tots = [sum(int(d.get("soru") or 0) for d in m.get("dagilim", [])) for m in sc]
        konu = []
        for m in sc:
            for d in m.get("dagilim", []):
                if d.get("ad") and d["ad"] not in konu: konu.append(d["ad"])
        app = f"/#p-{g}-{s}-1-2"
        title = f"{g}. Sınıf {n} 1. Dönem 2. Yazılı: Konular, Senaryolar ve Hazırlık 2026-2027 | OYSS Koçum"
        desc = f"{g}. sınıf {n} 1. dönem 2. ortak yazılı ({t.split(' (')[0]}): " + (f"{len(sc)} senaryo ve konu–soru dağılımı, " if sc else "") + \
               ", ".join(x for x in ["konu kitapçığı" if K else "", ("özet kartı" if SOZ(s) else "formül kartı") if F else "", "son gün çalışması" if SG else "", "genel tekrar videoları" if vids else ""] if x) + \
               (f". Konular: {', '.join(konu[:6])}" if konu else "")
        m_ = [f'<span class="chip">{"Ortaokul" if g <= 8 else "Lise"} · {g}. sınıf</span><span class="chip">2. yazılı: {e(t.split(" (")[0])}</span><span class="chip">Ücretsiz</span>',
              f"<h1>{g}. Sınıf {e(n)} 1. Dönem 2. Ortak Yazılı</h1>",
              f'<p class="lead">{e(g)}. sınıf {e(n)} 2. yazılısı {e(t)} yapılır. Aşağıda 2. yazılının konu–soru dağılımı, hazırlık PDF\'leri ve genel tekrar videoları var.</p>',
              f'<div class="cta"><a class="btn" href="{app}">2. yazılıya çalışmaya başla →</a><a class="btn g" href="/{g}-sinif-{s}-1-donem-1-ortak-yazili/">1. yazılı (arşiv)</a></div>' if y1(g, s) else f'<div class="cta"><a class="btn" href="{app}">2. yazılıya çalışmaya başla →</a></div>']
        pdfs = [(SG, "Son Gün 2. Yazılı Çalışması", "5-6 sayfa: MEB nasıl sorar, nasıl puanlar, 100 için ne yazmalı."), (F, "Özet kartı" if SOZ(s) else "Formül kartı", "Tek sayfada 2. yazılı kapsamındaki kavramlar, kurallar ve cevap kalıpları." if SOZ(s) else "Tek sayfada 2. yazılı kapsamındaki bütün formüller ve kurallar."),
                (K and K.get("f"), "2. yazılı konu kitapçığı", f"{K.get('n')} sayfa: yeni konular, 1. yazılı konularından hızlı tekrar, deneme yazılısı ve cevap anahtarı." if K else ""),
                (f"kitap/kod/{pk}-kodlamali-ozet.pdf" if pk in KOD else None, "Kodlamalı özet (1. yazılı konuları)", "Akılda kalıcı kodlamalarla 1. yazılı konularının özeti.")]
        pdfs = [x for x in pdfs if x[0]]
        if pdfs:
            m_.append(f"<h2>{g}. sınıf {e(n)} 2. yazılı PDF'leri</h2><div class=\"st\">" + "".join(f'<div><b><a href="/{e(f)}">{e(a)} →</a></b><br>{e(b)}</div>' for f, a, b in pdfs) + "</div>")
        if vids:
            m_.append(f"<h2>{g}. sınıf {e(n)} 2. yazılı genel tekrar videoları</h2><div class=\"vg\">" + "".join(
                f'<a class="v" href="{app}"><img loading="lazy" src="https://i.ytimg.com/vi/{e(v["yt"])}/hqdefault.jpg" alt="{e(v.get("baslik"))}"><div><b>{e(v.get("baslik"))}</b><small>{e(v.get("kanal"))}</small></div></a>' for v in vids) + "</div>")
        if sc:
            m_.append(f"<h2>{g}. sınıf {e(n)} 2. yazılı senaryoları (konu–soru dağılımı)</h2><p>Bu yazılı için {len(sc)} senaryo var. Okulunun zümresi birini seçer; senaryo, hangi öğrenme çıktısından kaç soru geleceğini gösterir. <b>YENİ</b> işaretli çıktılar 1. yazılıdan sonra gelen konulardır.</p>" + dag_html(D))
        elif D.get("durum") == "ulke":
            m_.append(f"<h2>{g}. sınıf {e(n)} 2. yazılı kapsamı</h2><p>Bu ders ülke geneli ortak sınavla yapılır; soru dağılımı MEB'in sınav kılavuzuyla açıklanır.</p>")
        if D.get("kapsamNotu"): m_.append(f'<p style="font-size:14px;color:#6b7a70">{e(D["kapsamNotu"])}</p>')
        if D.get("kaynak"): m_.append('<p style="font-size:14px;color:#6b7a70">Kaynak: ' + " · ".join(f'<a href="{e(k["url"])}" rel="nofollow noopener" target="_blank">{e(k["ad"])}</a>' for k in D["kaynak"]) + "</p>")
        faq = [(f"{g}. sınıf {n} 2. yazılı ne zaman?", f"{t[0].upper()+t[1:]}. Kesin gün ve ders saati için okulunun duyurusunu takip et."),
               (f"{g}. sınıf {n} 2. yazılıda kaç soru var?", ("Senaryolara göre soru sayısı: " + ", ".join(f"{m.get('ad')}: {x}" for m, x in zip(sc, tots)) + ". Okulunun seçtiği senaryo geçerlidir.") if sc else "Soru sayısı okulun seçtiği senaryoya ve zümre kararına göre değişir; okulunun duyurusunu takip et."),
               (f"{g}. sınıf {n} 2. yazılıda hangi konular var?", ("Başlıca öğrenme çıktıları: " + ", ".join(konu) + ". Kapsam okulun seçtiği senaryoya göre değişebilir.") if konu else "Kapsam için okulunun duyurduğu konu listesini esas al."),
               ("OYSS Yazılı Koçum ücretli mi?", "Hayır. Videolar kayıtsız izlenebilir; konu notları ve sorular için yalnızca ücretsiz kayıt gerekir.")]
        m_.append("<h2>Sık sorulanlar</h2>" + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq))
        m_.append(f"<h2>{g}. sınıf diğer dersler (2. yazılı)</h2><div class=\"ln\">" + "".join(f'<a href="/{g}-sinif-{x}-1-donem-2-ortak-yazili/">{e(SN[x])}</a>' for x in subs if x != s) + "</div>")
        oth = [gg for gg in range(5, 13) if gg != g and s in subjects(gg)]
        if oth: m_.append(f"<h2>Diğer sınıflarda {e(n)}</h2><div class=\"ln\">" + "".join(f'<a href="/{gg}-sinif-{s}-1-donem-2-ortak-yazili/">{gg}. sınıf {e(n)}</a>' for gg in oth) + "</div>")
        fq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
        made.append(page(f"{g}-sinif-{s}-1-donem-2-ortak-yazili", title, desc,
                         [("/", "Ana sayfa"), (f"/{g}-sinif-1-donem-2-ortak-yazili/", f"{g}. sınıf 2. yazılı"), (f"/{g}-sinif-{s}-1-donem-2-ortak-yazili/", n)], "".join(m_), (fq,)))
    # sınıf sayfası
    lst = "".join(f'<li><a href="/{g}-sinif-{s}-1-donem-2-ortak-yazili/">{e(SN[s])}</a><small>{e(tarih(g, s)[0])}</small></li>' for s in sorted(subs, key=lambda s: (not tarih(g, s)[1], SN[s])))
    main = (f'<span class="chip">{"Ortaokul" if g <= 8 else "Lise"} · {g}. sınıf</span><span class="chip">Ücretsiz</span><h1>{g}. Sınıf 1. Dönem 2. Ortak Yazılı Hazırlık</h1>'
            f'<p class="lead">{g}. sınıf 2. ortak yazılılarına ders ders hazırlan: konu–soru dağılımı, konu kitapçıkları, formül kartları, son gün çalışmaları ve genel tekrar videoları.</p>'
            f'<div class="cta"><a class="btn" href="/#s{g}">{g}. sınıf çalışma sayfasını aç →</a>' + (f'<a class="btn g" href="/{g}-sinif-1-donem-1-ortak-yazili/">1. yazılı (arşiv)</a>' if y1(g) else "") + "</div>"
            f'<h2>{g}. sınıf 2. ortak yazılı takvimi</h2><ol class="k">{lst}</ol><p style="font-size:14px;color:#6b7a70">{("Tarihler MEB’in OYSS 1. dönem 2. ortak yazılı uygulama takvimindendir (22.12.2026). " + SAAT) if g not in (8, 12) else f"{g}. sınıflar MEB’in OYSS takviminde yer almaz; yazılı günlerini okulun duyurur."} Mazeret sınavları 11–19 Ocak 2027. 1. dönem {KARNE} günü sona erer.</p>'
            f'<h2>Diğer sınıflar</h2><div class="ln">' + "".join(f'<a href="/{gg}-sinif-1-donem-2-ortak-yazili/">{gg}. sınıf</a>' for gg in range(5, 13) if gg != g and subjects(gg)) + "</div>")
    made.append(page(f"{g}-sinif-1-donem-2-ortak-yazili", f"{g}. Sınıf 1. Dönem 2. Ortak Yazılı Hazırlık 2026-2027 | OYSS Koçum",
                     f"{g}. sınıf 1. dönem 2. ortak yazılı: ders ders tarih, konu–soru dağılımı, konu kitapçıkları, formül kartları, son gün çalışmaları ve genel tekrar videoları.",
                     [("/", "Ana sayfa"), (f"/{g}-sinif-1-donem-2-ortak-yazili/", f"{g}. sınıf 2. yazılı")], main))

# ---- eski sayfalara bağlantı
MARK = "<!--y2link-->"
for p in R.glob("*-sinif-*1-donem-1-ortak-yazili/index.html"):
    s = p.read_text(encoding="utf-8")
    new = p.parent.name.replace("-1-donem-1-ortak-yazili", "-1-donem-2-ortak-yazili")
    if not (R / new / "index.html").exists() or MARK in s: continue
    s = s.replace('<main class="w">', f'<main class="w">{MARK}<p class="y2l"><a class="btn s" style="background:#d8650e;box-shadow:0 3px 0 #9c4a0a" href="/{new}/">1. dönem 2. yazılı sayfası →</a></p>', 1)
    p.write_text(s, encoding="utf-8")


# ---- statik takvim sayfası: 2. yazılı bölümü (üstte), 1. yazılı tablosu arşiv olarak kalır
tp = R / "ortak-yazili-takvimi-2026-2027/index.html"
if tp.exists():
    t = tp.read_text(encoding="utf-8")
    t = re.sub(r"<!--y2cal-->.*?<!--/y2cal-->", "", t, flags=re.S)
    grp = {}
    for k, d in list(ulke.items()) + list(oyss.items()):
        g_, s_ = k.split(":"); grp.setdefault((d, s_, k in ulke), []).append(int(g_))
    rows = "".join(f'<tr><td>{fmt(d)}</td><td>{e(SN[s_])}{" (ülke geneli)" if u else ""}</td><td>' + ", ".join(f'<a href="/{g_}-sinif-{s_}-1-donem-2-ortak-yazili/">{g_}. sınıf</a>' for g_ in sorted(gs)) + '</td></tr>' for (d, s_, u), gs in sorted(grp.items(), key=lambda x: (x[0][0], 0 if x[0][2] else 1, x[0][1])))
    gl = " · ".join(f'<a href="/{g}-sinif-1-donem-2-ortak-yazili/">{g}. sınıf</a>' for g in range(5, 13) if (R / f"{g}-sinif-1-donem-2-ortak-yazili/index.html").exists())
    blk = (f'<!--y2cal--><h2>1. Dönem 2. Ortak Yazılı Takvimi</h2><p class="lead">MEB’in resmî takvimine göre 1. dönem 2. ortak yazılılar <b>{OKUL}</b> arasında, 5-6-7 ve 9-10-11. sınıflarda aşağıdaki günlerde yapılır. 7. sınıf Türkçe ve 9. sınıf Matematik ülke geneli ortak sınavdır. {SAAT} 7. ve 11. sınıf İngilizce ile 8. ve 12. sınıfların yazılıları OYSS kapsamında değildir; günü okul belirler. Mazeret sınavları 11–19 Ocak 2027. 1. dönem {KARNE} günü sona erer.</p>'
           f'<div class="tb"><table><thead><tr><th>Tarih</th><th>Ders</th><th>Sınıf</th></tr></thead><tbody>{rows}<tr><td>Okulun duyurduğu gün</td><td>8. ve 12. sınıflar, 7. ve 11. sınıf İngilizce</td><td>{gl}</td></tr></tbody></table></div>'
           + ('<p style="font-size:14px;color:#6b7a70">Kaynak: ' + " · ".join(f'<a href="{e(k["url"])}" rel="nofollow noopener" target="_blank">{e(k["ad"])}</a>' for k in cal.get("kaynak", [])) + "</p>" if cal.get("kaynak") else "")
           + '<h2>1. Dönem 1. Ortak Yazılı Takvimi (tamamlandı)</h2><!--/y2cal-->')
    t = re.sub(r"(<main class=\"w\"><nav class=\"bc\">.*?</nav>)", lambda m: m.group(1) + blk, t, count=1, flags=re.S)
    t = t.replace("<title>Ortak Yazılı Takvimi 2026-2027: 1. Dönem 1. Yazılı Tarihleri (5-11. Sınıf) | OYSS Koçum</title>", "<title>Ortak Yazılı Takvimi 2026-2027: 1. Dönem 2. Yazılı Tarihleri (5-12. Sınıf) | OYSS Koçum</title>")
    t = t.replace('content="2026-2027 1. dönem 1. ortak yazılı tarihleri:', 'content="2026-2027 1. dönem 2. ortak yazılı tarihleri: 5 Ocak 2027 7. sınıf Türkçe, 6 Ocak 2027 9. sınıf Matematik (ülke geneli), diğer dersler 4–15 Ocak 2027 okul geneli. 1. yazılı tarihleri:')
    t = t.replace("diğer dersler 4–15 Ocak 2027 okul geneli.", "diğer dersler MEB OYSS takvimine göre 4–12 Ocak 2027 arasında ders ders.")
    tp.write_text(t, encoding="utf-8")

# ---- sitemap
sm = (R / "sitemap.xml").read_text(encoding="utf-8")
urls = [f"{SITE}/{m}/" for m in made]
for k in ("kitap", "formul", "songun"):
    for pk, v in Y2.get(k, {}).items():
        urls.append(f"{SITE}/{v['f'] if isinstance(v, dict) else v}")
add = ""
for u in urls:
    pr = "0.9" if u.endswith("-ortak-yazili/") else "0.6"
    if f"<loc>{u}</loc>" in sm:
        sm = re.sub(rf"(<loc>{re.escape(u)}</loc><lastmod>)[^<]*", rf"\g<1>{A.lastmod}", sm)
    else:
        add += f"  <url><loc>{u}</loc><lastmod>{A.lastmod}</lastmod><changefreq>weekly</changefreq><priority>{pr}</priority></url>\n"
sm = re.sub(r"(<loc>https://oysskocum\.com/</loc><lastmod>)[^<]*", rf"\g<1>{A.lastmod}", sm)
sm = sm.replace("</urlset>", add + "</urlset>")
(R / "sitemap.xml").write_text(sm, encoding="utf-8")
print(f"{len(made)} sayfa üretildi; sitemap'e {add.count('<url>')} yeni adres eklendi.")
