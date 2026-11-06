#!/usr/bin/env python3
"""Fizik setini siteye ekler: python3 pub_fiz.py 9 [10 11]"""
import sys, json, re, subprocess, pathlib
OUT = pathlib.Path("/home/claude/oyss/out"); REPO = pathlib.Path("/home/claude/oyss-yazili-kocum")
K = REPO / "kitap"
s = (REPO / "index.html").read_text(encoding="utf-8")
def setmap(name, key, val):
    global s
    m = re.search(r"window\." + name + r"=(\{.*?\});", s)
    d = json.loads(m.group(1)); d[key] = val
    s = s[:m.start(1)] + json.dumps(d, ensure_ascii=False) + s[m.end(1):]
for n in sys.argv[1:]:
    pk = f"{n}-fizik"
    jobs = [("MEBCOZUM", f"{n}-Sinif-Fizik-MEB-Ornek-Sorular-ve-Cozumleri.pdf", f"meb/{n}-fizik-meb-sorulari-ve-cozumleri.pdf"),
            ("FORMUL", f"{n}-Sinif-Fizik-1-Donem-1-Yazili-Formul-Karti.pdf", f"formul/{n}-fizik-formul-karti.pdf"),
            ("SONGUN", f"{n}-Sinif-Fizik-Son-Gun-MEB-Yazili-Calismasi.pdf", f"songun/{n}-fizik-son-gun-meb-yazili-calismasi.pdf")]
    for var, src, dst in jobs:
        subprocess.run(["qpdf", "--compress-streams=y", "--object-streams=generate", "--recompress-flate",
                        str(OUT / src), str(K / dst)], capture_output=True)
        assert (K / dst).exists(), dst
        setmap("OYK_" + var, pk, "kitap/" + dst)
(REPO / "index.html").write_text(s, encoding="utf-8"); print("ok", sys.argv[1:])
