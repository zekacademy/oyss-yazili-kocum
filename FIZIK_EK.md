# Fizik Seti (9–11): MEB çözümleri + Formül kartı + Son Gün — Ek Kılavuz

Bu set, matematikte yaptığımızın fizik karşılığıdır. ÖNCE şunları oku: /home/claude/oyss/KILAVUZ.md, /home/claude/oyss/FEN_EK.md, /home/claude/oyss/MEB_FORMUL_EK.md, /home/claude/oyss/SONGUN_EK.md. Matematik örneklerine bak (yapıyı kopyala, içeriği değil): content/meb10.html, content/form10.html, content/son10.html (ve .json'ları).
style.css, build.py, KILAVUZ.md DEĞİŞTİRME; başka KEY'lere dokunma. Geçici: `/tmp/claude-0/-home-claude/443a8bdd-fef7-541f-95ba-a40018b39d48/scratchpad/<KEY>/`. Önizleme: `preview/<KEY>-*.png`.
Derleme `cd /home/claude/oyss && python3 build.py <KEY>` — UYARI çıkarsa düzelt. Fizik turuncu temayla otomatik basılır (json'da "ders":"FİZİK").

SINAV YARIN (6 Kasım 2026). Hızlı ama DOĞRU çalış.

## Üç çıktı (N = 9, 10 veya 11)
| KEY | dosya_ad | sayfa |
|---|---|---|
| mebfizN | N-Sinif-Fizik-MEB-Ornek-Sorular-ve-Cozumleri | 10–22 |
| formfizN | N-Sinif-Fizik-1-Donem-1-Yazili-Formul-Karti | TAM 1 |
| sonfizN | N-Sinif-Fizik-Son-Gun-MEB-Yazili-Calismasi | 5–6 |

Her json'da: `"sinif":N, "ders":"FİZİK", "ders_dosya":"Fizik", "ikon":"Φ"`, ilgili `dosya_ad`, `ust` (ör. "10. SINIF FİZİK · MEB ÖRNEK SORULARI VE ÇÖZÜMLERİ"), `baslik`. mebfiz: MEB_FORMUL_EK.md (A) alanları (ders_alt, alt, kapak_alt, kutular, konular). formfiz ve sonfiz: `"kapak": false, "konular": []`. Başlık bloklarında "Matematik" yerine "Fizik" yaz.

## Kaynaklar
- MEB 2026-2027 "Yazılıya Hazırlanıyorum" fizik örnek soruları + MEB çözümleri (Google Drive PDF): ToolSearch → `mcp__Google_Drive__download_file_content` (sonuç dosyaya kaydedilir; `jq -r .content <dosya> | base64 -d > m.pdf`), `pdftotext -layout m.pdf` + `pdftoppm -r 80 -png m.pdf p` ile sayfalara Read ile bak (şekiller, tablolar, grafikler, puanlar).
  fileId: 9 → `1SlxfS2YI_Fq-sAj8Y0HPTT-iGcICHYpn`, 10 → `1uFsDF-dU75tmPqcOlwB6MZZbIUp3xdXy`, 11 → `18yCzdUPZJW_yAniqqSKtdACOCb76vhpJ`.
- Kapsam: content/fizN.html + fizN.json (bizim konu kitapçığımız) ve MEB 2026-2027 resmî konu-soru dağılımı: WebSearch "bilimsenligi N. sınıf fizik ortak yazılı konu-soru dağılımı 2026-2027" (veya unikazan.com/oyss/N-sinif/fizik/); sonfiz sayfa 1 tablosuna senaryo/çıktı/soru sayılarını kaynağıyla yaz.

## İçerik kuralları
- mebfiz: MEB_FORMUL_EK.md (A) yapısı birebir (giriş + soru–çıktı–puan tablosu; her soru yeni sayfada `.meb-soru` kutusunda tam metin + SVG ile yeniden çizilmiş şekiller/grafikler; ipucu; adım adım çözüm; MEB puanlaması; kullanılan formül; puan kaybettiren hatalar; son sayfada formül özeti). Şekilleri MEB'in çizimine SADIK çiz (yerleşim, etiketler, ölçüler, eksenler, birimler).
- formfiz: tek sayfa; konu-soru dağılımındaki tüm konuların formülleri, birimler (SI), dönüşümler, kavram tanımları (kısa), grafik yorum kuralları, vektör kuralları vb.; ★ = MEB örnek sorularında kullanıldı; "Sık yapılan hatalar" kutusu.
- sonfiz: SONGUN_EK.md yapısı (sayfa 1: resmî dağılım + MEB nasıl soruyor/puanlıyor + son gün planı; konu konu "bilmen gerekenler / MEB böyle sorar (puanlı çözüm, MEB'den farklı sayılarla) / tuzak"; son sayfa kontrol listesi + 5 dk test + ters cevap anahtarı).
- Fizik doğruluğu kritik: birimleri her adımda yaz, anlamlı basamak/yuvarlama tutarlı olsun; vektör yön/işaret; grafik eğim/alan yorumu. Bütün sayısal sonuçları python ile doğrula. Emin olmadığın bilgi koyma. MEB çözümünde hata/tutarsızlık görürsen doğrusunu yaz ve "Not" ekle.

## Son kontrol (zorunlu)
1. Üçü de UYARI'sız derlenir; sayfa kuralları tutar (`python3 -c "from pypdf import PdfReader;print(len(PdfReader('out/<dosya_ad>.pdf').pages))"`).
2. `pdftoppm -r 50 -png` ile tüm sayfalara bak; şekil sayfalarını -r 90'da MEB'in sayfasıyla yan yana karşılaştır; formül kartına -r 110.
3. Rapor ≤ 12 satır: sayfa sayıları, resmî dağılımın kaynağı, MEB metninde düzelttiğin bozuk yerler, MEB'den farklı bulduğun bir şey, emin olmadıkların.
