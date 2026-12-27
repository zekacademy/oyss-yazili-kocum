#!/usr/bin/env python3
"""1. dönem 2. yazılı verisini siteye (main dalı, index.html içindeki window.OYK_Y2) yazar.

Kullanım:  python3 site_y2_yayinla.py [--scratch DİZİN] [--repo DİZİN] [--no-pdf]

Okur:
  <scratch>/dag2/<N>-<ders>.json      -> OYK_Y2.dag[pk]
  <scratch>/videolar_y2.json          -> OYK_Y2.genel  ({pk:[{yt,baslik,kanal,tur,...}]})
  /home/claude/oyss/out/*.pdf         -> kitap/y2/... (qpdf ile sıkıştırılır)
     <N>-Sinif-<Ders>-1-Donem-2-Yazili-Konu-Kitapcigi.pdf -> kitap/y2/<pk>.pdf          (OYK_Y2.kitap)
     <N>-Sinif-<Ders>-1-Donem-2-Yazili-Formul-Karti.pdf   -> kitap/y2/formul/<pk>-formul-karti.pdf  (OYK_Y2.formul)
     <N>-Sinif-<Ders>-Son-Gun-2-Yazili-Calismasi.pdf      -> kitap/y2/songun/<pk>-son-gun-2-yazili-calismasi.pdf (OYK_Y2.songun)
Kitapçık bölümleri (kitap[pk].s) content/<KEY>.json "konular" adlarının PDF metninde
ilk geçtiği sayfadan (kapaktan sonra) bulunur; bulunamayan bölüm atlanır.
İdempotenttir: OYK_Y2 satırı her çalıştırmada baştan yazılır (cal korunur).
"""
import argparse, json, pathlib, re, subprocess, unicodedata

ap = argparse.ArgumentParser()
ap.add_argument("--scratch", default="/tmp/claude-0/-home-claude-oyss-yazili-kocum/20dfbab9-fdf9-5917-a966-6bd280edbb83/scratchpad")
ap.add_argument("--repo", default="/home/claude/oyss-yazili-kocum")
ap.add_argument("--out", default=None, help="PDF klasörü (varsayılan: <bu klasör>/out)")
ap.add_argument("--no-pdf", action="store_true", help="PDF kopyalama/sıkıştırma yapma, yalnız var olanları haritala")
A = ap.parse_args()

ROOT = pathlib.Path(__file__).parent
OUT = pathlib.Path(A.out) if A.out else ROOT / "out"
SCR = pathlib.Path(A.scratch)
REPO = pathlib.Path(A.repo)
IDX = REPO / "index.html"

DERS = {"Matematik": ("matematik", "g{n}"), "Fen-Bilimleri": ("fen-bilimleri", "fen{n}"),
        "Fizik": ("fizik", "fiz{n}"), "Kimya": ("kimya", "kim{n}"), "Biyoloji": ("biyoloji", "biy{n}"),
        "Turkce": ("turkce", "tr{n}"), "Turk-Dili-ve-Edebiyati": ("turk-dili-ve-edebiyati", "tde{n}"),
        "Sosyal-Bilgiler": ("sosyal-bilgiler", "sos{n}"), "Ingilizce": ("ingilizce", "ing{n}"),
        "Din-Kulturu": ("din-kulturu", "din{n}"), "Inkilap-Tarihi": ("inkilap-tarihi", "ink{n}"),
        "Tarih": ("tarih", "tar{n}"), "Cografya": ("cografya", "cog{n}"), "Felsefe": ("felsefe", "fel{n}")}

s = IDX.read_text(encoding="utf-8")
m = re.search(r"<script>window\.OYK_Y2=(\{.*?\});</script>", s, re.S)
assert m, "index.html içinde window.OYK_Y2 satırı yok"
old = json.loads(m.group(1))
Y2 = {"cal": old.get("cal", {}), "dag": {}, "kitap": {}, "formul": {}, "songun": {}, "genel": {}}

# --- dağılımlar
for f in sorted((SCR / "dag2").glob("*.json")):
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except Exception as e:
        print("ATLANDI (json):", f.name, e); continue
    pk = d.get("pk") or f.stem
    Y2["dag"][pk] = {k: d.get(k) for k in ("durum", "kaynak", "senaryolar", "yeniKodlar", "kapsamNotu") if d.get(k) is not None}

# --- videolar
vf = SCR / "videolar_y2.json"
if vf.exists():
    v = json.loads(vf.read_text(encoding="utf-8"))
    Y2["genel"] = {k: x for k, x in v.items() if x}


def norm(t):
    t = unicodedata.normalize("NFKD", str(t)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def qpdf(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["qpdf", "--compress-streams=y", "--object-streams=generate", "--recompress-flate", str(src), str(dst)],
                       capture_output=True)
    if r.returncode not in (0, 3) or not dst.exists():
        raise SystemExit(f"qpdf hata: {src} {r.stderr.decode()[:300]}")



# Elle düzeltilen bölüm sayfaları (otomatik arama başlıkları bulamadığında): KEY -> [(konu_index, bas, son)]
OVR = {
 "g5y2":  [(4,2,4),(0,5,8),(1,9,12),(2,13,15),(3,16,17),(5,18,23)],
 "fen6y2":[(0,2,3),(1,3,7),(2,8,9),(3,10,16),(4,17,21),(5,22,25)],
 "fen8y2":[(0,2,3),(1,4,8),(2,9,12),(3,13,14),(4,15,17),(5,18,21),(6,22,26)],
 "g9y2":  [(0,2,5),(1,6,10),(2,11,15),(3,16,19),(4,20,25)],
 "tr6y2": [(0,2,5),(1,6,9),(2,10,12),(3,13,14),(4,15,16),(5,17,19),(6,20,26)],
 "din11y2":[(0,2,3),(1,4,7),(2,8,10),(3,11,12),(4,13,15),(5,16,18),(6,19,25)],
}

def bolumler(pdf, key):
    from pypdf import PdfReader
    rd = PdfReader(str(pdf)); n = len(rd.pages)
    pages = [norm(p.extract_text() or "") for p in rd.pages]
    js = ROOT / f"content/{key}.json"
    konular = json.loads(js.read_text(encoding="utf-8")).get("konular", []) if js.exists() else []
    if key in OVR:
        return n, [[f"{j+1:02d}", konular[i]["ad"], konular[i].get("kod",""), a, b] for j,(i,a,b) in enumerate(OVR[key])]
    found = []
    for i, k in enumerate(konular):
        ad = k.get("ad", ""); kod = k.get("kod", "")
        cands = [norm(ad)]
        if re.search(r"tekrar", ad, re.I) and not kod: cands = [norm(ad), norm("Hızlı Tekrar"), norm("Yazılı Öncesi")]
        elif re.search(r"deneme", ad, re.I) and not kod: cands = [norm("Deneme Yazılısı")]
        words = norm(ad).split()
        if len(words) > 4: cands.append(" ".join(words[:4]))
        for part in re.split(r"[·,:;()]| ve ", ad):
            pw = norm(part).split()
            if len(pw) >= 2: cands.append(" ".join(pw[:3]))
            elif len(pw) == 1 and len(pw[0]) >= 6: cands.append(pw[0])
        m = re.match(r"[A-ZÇĞİÖŞÜa-z]+\.?[\d.]+\d", kod or "")
        if m: kod = m.group(0)
        start = None
        lo = found[-1][3] if found else 1   # sonraki bölüm bir önceki bölümün başladığı sayfadan sonra başlar
        for pi in range(lo, n):             # indeks 0 = kapak, atlanır
            head = pages[pi][:400]   # bölüm başlığı sayfanın üst kısmındadır
            if any(c and c in head for c in cands) or (kod and norm(kod) in head):
                start = pi + 1; break
        if start is None:
            print(f"  bölüm bulunamadı: {key} · {ad}"); continue
        found.append([f"{len(found)+1:02d}", ad, kod, start, None])
    for i, x in enumerate(found):
        x[4] = (found[i + 1][3] - 1) if i + 1 < len(found) else n
        if x[4] < x[3]: x[4] = x[3]
    return n, found


for ders, (slug, kp) in DERS.items():
    for n in range(5, 13):
        pk = f"{n}-{slug}"; base = kp.format(n=n)
        kit = OUT / f"{n}-Sinif-{ders}-1-Donem-2-Yazili-Konu-Kitapcigi.pdf"
        frm = OUT / f"{n}-Sinif-{ders}-1-Donem-2-Yazili-Formul-Karti.pdf"
        son = OUT / f"{n}-Sinif-{ders}-Son-Gun-2-Yazili-Calismasi.pdf"
        dk = REPO / f"kitap/y2/{pk}.pdf"
        df = REPO / f"kitap/y2/formul/{pk}-formul-karti.pdf"
        ds = REPO / f"kitap/y2/songun/{pk}-son-gun-2-yazili-calismasi.pdf"
        if kit.exists() and not A.no_pdf: qpdf(kit, dk)
        if frm.exists() and not A.no_pdf: qpdf(frm, df)
        if son.exists() and not A.no_pdf: qpdf(son, ds)
        if dk.exists():
            npg, s_ = bolumler(dk, base + "y2")
            if not s_: s_ = [["01", f"{n}. Sınıf {ders.replace('-', ' ')} 2. Yazılı Kitapçığı", "", 1, npg]]
            Y2["kitap"][pk] = {"f": f"kitap/y2/{pk}.pdf", "n": npg, "s": s_}
        if df.exists(): Y2["formul"][pk] = f"kitap/y2/formul/{pk}-formul-karti.pdf"
        if ds.exists(): Y2["songun"][pk] = f"kitap/y2/songun/{pk}-son-gun-2-yazili-calismasi.pdf"

line = "<script>window.OYK_Y2=" + json.dumps(Y2, ensure_ascii=False) + ";</script>"
s = s[:m.start()] + line + s[m.end():]
IDX.write_text(s, encoding="utf-8")
print("OYK_Y2 yazıldı:", {k: len(v) for k, v in Y2.items() if k != "cal"})
