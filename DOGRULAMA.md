# Bağımsız Doğrulama Görevi (PDF'leri SEN yazmadın; eleştirel bak)

Bağlam: /home/claude/oyss altında matematik PDF'leri HTML içerikten üretiliyor (content/<KEY>.html + .json → `python3 build.py <KEY>` → out/*.pdf). Bileşenler/yazım için KILAVUZ.md'ye göz at. style.css ve build.py'ye DOKUNMA. Sana verilen KEY'ler dışındaki dosyalara dokunma. Geçici dosyalar: `/tmp/claude-0/-home-claude/443a8bdd-fef7-541f-95ba-a40018b39d48/scratchpad/dogrula-<sınıf>/`.

Kontrol edilecek dosya türleri:
- `formN` — tek sayfa formül kartı (TAM 1 sayfa kalmalı)
- `sonN` — Son Gün MEB Yazılı Çalışması (5 ya da 6 sayfa kalmalı)
- `mebN` (yalnız 9–11) — MEB 2026-2027 "Yazılıya Hazırlanıyorum" örnek soruları ve çözümleri
- Bunların arka planı: `gN.html` (konu kitapçığı, kapsam referansı; bunu düzeltmen gerekmiyor, sadece referans)

## 1) 2026 / MEB uyumluluğu (kapsam)
- WebSearch ile MEB'in **2026-2027** eğitim öğretim yılı **<N>. sınıf matematik 1. dönem 1. ortak yazılı konu-soru dağılım tablosunu** bul (meb.gov.tr, odsgm.meb.gov.tr, ogm.meb.gov.tr, il/ilçe MEM duyuruları; ayrıca bilimsenligi.com, matematikciler vb. bu tabloyu kaynak göstererek yayımlayan siteler). Önce "standard" arama; bulamazsan "extended". Kaynağın gerçekten 2026-2027 olduğundan emin ol (2025-2026 tablosunu karıştırma). Öğrenme çıktısı kodlarını (MAT.N.x.y) ve her çıktıdan soru sayısını not et.
- Bulduğun tabloyu PDF'lerin kapsamıyla karşılaştır: eksik konu, kapsam dışı konu, yanlış çıktı kodu, yanlış soru sayısı/puan iddiası var mı? Maarif modeli (2024 programı) terimleri ve sıralaması doğru mu?
- `sonN` sayfa 1'deki "Bu yazılıda seni ne bekliyor?" tablosu resmî tabloyla çelişiyorsa düzelt; resmî tablo varsa onu kullan ve kaynağı küçük notla yaz ("MEB 2026-2027 konu-soru dağılım tablosu"). Resmî tablo yoksa mevcut "tahminidir" notunun durduğundan emin ol.
- 9–11 `mebN`: sorular MEB'in 2026-2027 "Yazılıya Hazırlanıyorum (1. Dönem - 1. Yazılı)" dosyasındaki sorularla aynı olmalı. Kaynak PDF: Google Drive (ToolSearch → `mcp__Google_Drive__download_file_content`; çıktı dosyaya kaydedilir; `jq -r .content <dosya> | base64 -d > m.pdf`; `pdftoppm -r 80 -png m.pdf p` ile sayfalara Read ile bak). fileId: 9 → `1Uh0uu8wpJI_x2jd7_6Nt1nFmbE1WhYqg`, 10 → `1s3Bemh7XZB5l2gwHpXvyhQeydyMcirtd`, 11 → Drive'da `title contains '11. Sınıf Matematik'` ile ara (search_files). Soru metni, verilen sayılar, şekil ölçüleri, alt madde puanları ve MEB çözümü kitapçıkla birebir tutarlı mı kontrol et.

## 2) Bilgi doğruluğu
- Her `.html` dosyasını METİN olarak baştan sona oku (PDF görseli yerine; daha ucuz ve kesin). Her tanım, kural, formül, özel değer, örnek, çözüm adımı ve cevabı kontrol et.
- Bütün sayısal sonuçları python ile yeniden hesapla (kesirler için fractions, kökler için sympy). Puan toplamları (alt maddeler = soru puanı, toplam = 100) tutuyor mu?
- Kavram hataları ara: ör. "−3² = 9", sıfırın işareti, 1'in asal olup olmaması, devirli ondalık, mutlak değer, açı adları, dörtgen hiyerarşisi (kare ⊂ eşkenar dörtgen vs.), trigonometrik özdeşlikler, sinüs/kosinüs teoremi, korelasyon yorumları (r ve BSO, nedensellik), küme gösterimleri, bilimsel gösterim koşulu, kök kuralları.
- "Son 5 dakika testi" cevap anahtarlarını da hesapla.
- Dil: Türkçe yazım/terim hataları (ders kitabı terimleri).

## 3) Düzeltme
- Kesin olan hataları doğrudan content/<KEY>.html (veya .json) içinde düzelt, `python3 build.py <KEY>` ile derle; UYARI çıkmamalı; sayfa sayısı kuralı korunmalı (form = 1, son = 5–6; meb sayfa sayısı değişebilir ama gereksiz şişirme yok). Değiştirdiğin sayfalara `pdftoppm -r 70 -f X -l X -png` ile bakıp düzgün göründüğünü doğrula.
- Bir kısmı script ile üretildiyse (scratchpad'de gen.py) HTML'i doğrudan düzeltmen yeterli.
- Emin olmadığın veya yoruma açık şeyleri DEĞİŞTİRME; rapora yaz.

## Rapor (≤ 15 satır)
- Bulduğun resmî 2026-2027 dağılım tablosunun kaynağı (URL) ve kapsamın uyumlu olup olmadığı.
- Düzelttiğin her hata: dosya, eski → yeni, tek satır.
- Emin olmadığın/benim karar vermem gerekenler.
- "Hata bulunmadı" diyorsan neyi kontrol ettiğini kısaca söyle.
