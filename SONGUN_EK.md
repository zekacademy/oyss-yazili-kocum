# Son Gün MEB Yazılı Çalışması — Ek Kılavuz  (KEY: sonN, ör. son7)

ÖNCE /home/claude/oyss/KILAVUZ.md'yi oku (bileşenler, HTML ile matematik yazımı, kesir/kök, SVG). style.css, build.py, KILAVUZ.md DEĞİŞTİRME; başka anahtarların dosyalarına dokunma. Geçici dosyalar: `/tmp/claude-0/-home-claude/443a8bdd-fef7-541f-95ba-a40018b39d48/scratchpad/<KEY>/`. Önizleme adları `preview/<KEY>-*.png`.
Derleme: `cd /home/claude/oyss && python3 build.py <KEY>` — UYARI çıkarsa MUTLAKA düzelt.

## Amaç
Yazılıdan önceki SON GÜN öğrencinin 100 alması için okuyacağı, kısa ve tamamen yazılı odaklı çalışma. Okuyan öğrenci: "MEB bu yazılıda neyi, nasıl soracak, nasıl puanlayacak, ben tam puanı nasıl alırım?" sorusunun cevabını eksiksiz almalı. Konu anlatımı DEĞİL; hap bilgi + MEB tarzı soru + puan kazandıran yazım.

## content/sonN.json
```json
{"sinif": 7, "kapak": false,
 "dosya_ad": "7-Sinif-Matematik-Son-Gun-MEB-Yazili-Calismasi",
 "ust": "7. SINIF MATEMATİK · SON GÜN MEB YAZILI ÇALIŞMASI",
 "baslik": "7. Sınıf Matematik Son Gün MEB Yazılı Çalışması",
 "konular": []}
```

## Uzunluk: 5 ya da 6 sayfa (A4). 6'yı ASLA geçme, 5'ten az olmasın.
`python3 -c "from pypdf import PdfReader;print(len(PdfReader('out/<dosya_ad>.pdf').pages))"`
Yarı boş sayfa bırakma (son sayfa hariç, o da en az yarısı dolu olsun).

## Sayfa planı (content/sonN.html)
1. **Sayfa 1 — Başlık + MEB'in bakışı**
   - Başlık bloğu: formül kartındaki `.fs-bas` yapısını kullan (`<div class="fs-bas"><span class="no">7</span><div><h2>Son Gün MEB Yazılı Çalışması</h2><small>Matematik · 1. Dönem 1. Yazılı · 2026-2027 · OYSS Yazılı Koçum · Hazırlayan: Zekacademy</small></div></div>`), ardından normal içerik.
   - "Bu yazılıda seni ne bekliyor?": konu–soru dağılımı tablosu (konu / öğrenme çıktısı kodu / kaç soru, varsa puan). Kaynak: 5–8 için content/gN.json + content/gN.html'deki dağılım; 9–11 için content/mebN.html'deki MEB soru–çıktı–puan tablosu.
   - "MEB nasıl soruyor, nasıl puanlıyor?" (Maarif modeli/ortak yazılı mantığı): senaryo (günlük hayat bağlamı) içinde açık uçlu sorular; alt maddeler; işlem/gerekçe yazmak puan getirir, yalnız cevap tam puan getirmez; kısmi puan; "açıklayınız / gerekçesiyle yazınız / yorumlayınız" ne ister; birim ve sonuç cümlesi. 9–11 için bunları gerçek MEB örnek sorularından (content/mebN.html) somut örneklerle göster.
   - "Son gün planı" kısa kutusu (ör. 1. bu PDF, 2. formül kartı, 3. MEB örnek soruları / deneme yazılısı, 4. uyku).
2. **Sayfa 2–5 — Konu konu "100 kartı"** (müfredat sırası; her konu kompakt bir blok, sayfaya 2–3 konu):
   - `<h3>` konu adı + çıktı kodu.
   - "Bilmen gerekenler": 3–6 maddelik hap bilgi (tanım, kural, formül, özel durum).
   - "MEB böyle sorar": bu konudan MEB tarzı senaryolu 1 kısa soru (gerekirse küçük SVG) + çözüm adımları + her adımın yanında tahmini puan (ör. "(2 puan)") — yazılı kâğıdına NE yazılacağını göster. 9–11'de mümkünse gerçek MEB sorusunun mantığına dayan, ama MEB sorusunu birebir kopyalama (o ayrı kitapçıkta var); benzer ama farklı sayılı soru ver.
   - "Tuzak": 1–2 madde, puan kaybettiren hata.
   - Kutular için KILAVUZ bileşenlerini kullan (kutu formul / kutu ipucu / kutu hata / .adim / .cevap). Sıkı yaz, boş satır bırakma.
3. **Son sayfa — "100 için kontrol listesi"**
   - Sınav anı kuralları (8–10 madde: soruyu iki kez oku, verileni/isteneni yaz, her adımı yaz, birim, sonucu kontrol et, alt maddeyi atlama, boş bırakma — kısmi puan var, süre planı, okunaklı yaz, gerekçe cümlesi kalıbı).
   - "5 dakikalık son test": 5–6 kısa soru (tüm konulardan), altta ters/küçük cevap anahtarı.
   - Hazırlayan: Zekacademy imzası zaten altbilgide var; ayrıca ekleme gerekmez.

## Kurallar
- Kaynakların: content/gN.html (konu kapsamı), content/formN.html (formüller), 9–11 için content/mebN.html (MEB soruları, puanlama, MEB'in vurguladıkları). Kapsam dışına çıkma.
- Dil: öğrenciye "sen" diye, kısa, net, motive edici ama abartısız.
- Tüm sayısal sonuçları python ile doğrula.
- Matematik doğruluğu kritik.

## Son kontrol (zorunlu)
1. Derleme UYARI'sız. 2. Sayfa sayısı 5 veya 6. 3. `pdftoppm -r 60 -png out/<dosya_ad>.pdf preview/<KEY>` → tüm sayfalara Read ile bak (boşluk, taşma, okunaklılık); şekil sayfalarına -r 100.
4. Rapor ≤ 8 satır: sayfa sayısı, emin olmadıkların.
