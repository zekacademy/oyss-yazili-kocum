# 1. Dönem 2. Ortak Yazılı Seti — Ek Kılavuz (2026-2027)

Bu set, 1. yazılı için yaptığımızın 2. yazılı karşılığıdır. Sırayla oku: README.md, KILAVUZ.md, (fen dersleriysen) FEN_EK.md, MEB_FORMUL_EK.md (yalnızca B: formül kartı), SONGUN_EK.md, DAG2_ARASTIRMA.md. Eski rehberlerdeki scratchpad yollarını YOK SAY; geçici dosyaların: `/tmp/claude-0/-home-claude-oyss-yazili-kocum/20dfbab9-fdf9-5917-a966-6bd280edbb83/scratchpad/<KEY>/`.
style.css, build.py, rehberler ve başka KEY'lerin dosyalarına DOKUNMA. Önizleme: `preview/<KEY>-*.png`. Derleme: `cd /home/claude/oyss && python3 build.py <KEY>` (UYARI çıkarsa düzelt). Fen dersleri json'da "ders" verildiği için otomatik turuncu, matematik yeşil basılır; Zekacademy logosu otomatik.
Yazılı tarihi: okul geneli 2. yazılılar 4–15 Ocak 2027 (okul duyurur); ülke geneli: 7. sınıf Türkçe 5 Ocak 2027, 9. sınıf Matematik 6 Ocak 2027.

## Adım 0 — Kapsam (ÖNCE)
DAG2_ARASTIRMA.md'ye göre bu dersin 2. yazılı dağılımını bul ve `/tmp/claude-0/-home-claude-oyss-yazili-kocum/20dfbab9-fdf9-5917-a966-6bd280edbb83/scratchpad/dag2/<N>-<ders-slug>.json` dosyasını yaz. Sonra kapsamı belirle:
- "Yeni konular" = yeniKodlar (1. yazılıda olmayan, 2. yazılıda gelen çıktılar).
- "Devam eden konular" = 1. yazılıda da olan ve 2. yazılıda da soru alan çıktılar.
- 1. yazılı içeriğimiz referans: matematik content/gN.html (+formN, sonN); fen content/fenN.html; lise content/fizN|kimN|biyN.html (+fizik için formfizN, sonfizN, mebfizN). Bunlardan kopyala-yapıştır yapma; tekrar bölümünü kısa ve yeni yaz.
- Resmî dağılım bulunamazsa: programın 1. yazılıdan sonraki ilk ünitesini/öğrenme çıktılarını kapsa, kapakta kapak_alt ve son gün sayfa 1'de "tahminidir" notu koy.

## Üç çıktı (base = g<N> matematik | fen<N> | fiz<N> | kim<N> | biy<N>; Ders = Matematik|Fen-Bilimleri|Fizik|Kimya|Biyoloji)
| KEY | dosya_ad | sayfa |
|---|---|---|
| <base>y2 (ör. g10y2, fen7y2, kim9y2) | <N>-Sinif-<Ders>-1-Donem-2-Yazili-Konu-Kitapcigi | 14–26 (kapak dahil) |
| form<base>y2 (ör. formg10y2, formfen7y2) | <N>-Sinif-<Ders>-1-Donem-2-Yazili-Formul-Karti | TAM 1 |
| son<base>y2 (ör. song10y2, sonkim9y2) | <N>-Sinif-<Ders>-Son-Gun-2-Yazili-Calismasi | 5–6 |

Ortak json alanları: "sinif":N; fen derslerinde "ders","ders_dosya","ikon" (FEN_EK.md'deki değerler); "baslik"; "dosya_ad"; "ust".
- Konu kitapçığı json: "alt":"1. Dönem 2. Ortak Yazılı", "ust":"<N>. SINIF <DERS> · 1. DÖNEM 2. YAZILI", "kapak_alt":"MEB 2026-2027 1. dönem 2. yazılı konu-soru dağılım tablosuna göre hazırlanmıştır." (resmî tablo yoksa bunu belirt), "konular":[...] (kapakta ≤7 satır; son satır "Hızlı Tekrar + Deneme Yazılısı + Cevap Anahtarı").
- Formül kartı / son gün json: "kapak": false, "konular": [], "ust": "<N>. SINIF <DERS> · FORMÜL KARTI · 2. YAZILI" / "<N>. SINIF <DERS> · SON GÜN · 2. YAZILI".

## Konu kitapçığı (<base>y2) yapısı
1. (Varsa) "Devam eden konular — hızlı tekrar": tek `<section class="konu">`, 1–3 sayfa; her devam eden çıktı için kural/formül kutuları + 1 kısa çözümlü yazılı tarzı örnek. İlk sayfada küçük bir `kutu ipucu`: "1. yazılı konularının ayrıntılı anlatımı için 1. yazılı kitapçığına bak (oysskocum.com)".
2. Her YENİ çıktı için KILAVUZ.md'deki tam konu bölümü (sıfırdan anlatım, kutular, SVG şekiller, 4–6 çözümlü örnek, en az 2'si yazılı tarzı senaryolu).
3. `section.ozet` (tüm 2. yazılı kapsamı) + sık hatalar.
4. `section.deneme`: 2. yazılı kapsamının tamamından (resmî dağılımdaki senaryolardan birine uy, hangisi olduğunu bilgi satırına yaz), 100 puan; bilgi satırı "<N>. Sınıf <Ders> · 1. Dönem 2. Ortak Yazılı · Süre: 40 dk · 100 puan".
5. `section.anahtar`: tam çözümler + puanlama.
Yeni çıktı yoksa (2. yazılı kapsamı 1. yazılıyla aynıysa) 1. adımı genişlet: her çıktı için 2–3 sayfa yeni anlatım + yeni örnekler; sayfa hedefi aynı.

## Formül kartı (form...y2): MEB_FORMUL_EK.md (B) kuralları; kapsam = 2. yazılı dağılımındaki TÜM çıktılar (devam eden + yeni). Başlık: "<Ders> Formül Kartı · 1. Dönem 2. Yazılı". Fen'de formül azsa: tanımlar, kavram tabloları, birimler, grafik yorumları, deney düzeneği okuma kuralları. ★ işareti kullanma (MEB 2. yazılı örnek soruları yayımlanmadı), fs-alt satırına "Kaynak: MEB 2026-2027 1. dönem 2. yazılı konu-soru dağılımı" yaz.
## Son gün (son...y2): SONGUN_EK.md yapısı; başlık "Son Gün 2. Yazılı Çalışması", alt satır "<Ders> · 1. Dönem 2. Yazılı · 2026-2027 · OYSS Yazılı Koçum · Hazırlayan: Zekacademy". Sayfa 1 tablosu: resmî senaryoların hepsi (kod / ad / S1…Sk soru sayısı) + kaynak notu; "MEB nasıl soruyor" kısmında 1. yazılıdaki MEB tarzını (bizim mebN/mebfizN içeriğimiz varsa oradan) örnekle. Konu kartları: önce yeni konular (ağırlıklı), sonra devam eden konular.

## Doğruluk
Bütün sayısal sonuçları python ile hesapla (fractions; sympy kurulu). Geometri ölçüleri tutarlı. Fen tanımları ders kitabı diliyle. Uydurma bilgi yok. İçerik özgün (yayınevi PDF'lerinden kopya yok).

## Son kontrol ve rapor
Üçü UYARI'sız derlensin, sayfa kuralları tutsun (`python3 -c "from pypdf import PdfReader;print(len(PdfReader('out/<dosya_ad>.pdf').pages))"`). `pdftoppm -r 45 -png` ile tüm sayfalara bak; formül kartına -r 100. Rapor ≤ 10 satır: üç dosyanın sayfa sayısı, kapsam kaynağı (URL), yeni/devam eden kodlar, konu kitapçığındaki bölümlerin başlangıç sayfaları (ör. "01 Asal Çarpanlar s.3-6; 02 ... ; Deneme s.18-24"), emin olmadıkların.
