# OYSS Yazılı Koçum — PDF üretim kaynakları (yayında DEĞİL; main dalı siteyi yayınlar)

Bu dal, oysskocum.com'daki PDF'lerin kaynağıdır. Kullanım: bu dalı `/home/claude/oyss` gibi bir klasöre çıkar (`git worktree add ../oyss uretim-kaynak`), sonra:
- `python3 build.py <KEY>` → `out/*.pdf` (Chrome headless gerekir; fontlar `fonts/`, yollar build.py'de ROOT'a göre; style.css'teki @font-face yolları `file:///home/claude/oyss/fonts/...` — farklı klasördeysen düzelt).
- KEY'ler: `5..12` (matematik konu kitapçıkları g5..g12), `fen5..8`, `fiz/kim/biy 9..11`, `meb9..11` (matematik MEB çözüm), `form5..11` (matematik formül kartı), `son5..11` (matematik son gün), `mebfiz/formfiz/sonfiz 9..11` (fizik seti).
- Rehberler: KILAVUZ.md (bileşenler), FEN_EK.md, MEB_FORMUL_EK.md, SONGUN_EK.md, FIZIK_EK.md, DOGRULAMA.md (bağımsız doğrulama görevi).
- `paket.py` → matematik full paket. `sheet.py KEY pdf` → önizleme kontak sayfası.
- Siteye yükleme: PDF'leri qpdf ile sıkıştırıp main dalında `kitap/...` altına koy; index.html'deki `window.OYK_SONGUN / OYK_FORMUL / OYK_MEBCOZUM` haritalarına `"<sınıf>-<ders>"` anahtarıyla ekle (örnek: site_yayinla_ornek.py). Bu kartlar ders sayfasının üstündeki turuncu "Son gün çalışması" kutusunda görünür.
- Tüm PDF'lerde kapak ve altbilgide Zekacademy logosu var (zekacademy.svg, build.py).
