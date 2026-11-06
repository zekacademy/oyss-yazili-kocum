# MEB Çözüm Kitapçığı + Tek Sayfa Formül Kartı — Ek Kılavuz

ÖNCE /home/claude/oyss/KILAVUZ.md'yi oku (bileşenler, HTML ile matematik yazımı, kesir/kök yazımı, SVG kuralları). Bu dosya farkları anlatır.
style.css, build.py, KILAVUZ.md DEĞİŞTİRME. Başka anahtarların dosyalarına dokunma. Geçici dosyalar: `/tmp/claude-0/-home-claude/443a8bdd-fef7-541f-95ba-a40018b39d48/scratchpad/<KEY>/`. Önizleme adları `preview/<KEY>-*.png`.
Derleme: `cd /home/claude/oyss && python3 build.py <KEY>` — "UYARI: ... taşan öğeler" çıkarsa MUTLAKA düzelt.

---------------------------------------------------------------
## A) MEB Soruları ve Çözümleri kitapçığı  (KEY: mebN, ör. meb9)

### content/mebN.json
```json
{"sinif": 9,
 "ders_alt": "MEB ÖRNEK SORULARI VE ÇÖZÜMLERİ",
 "alt": "1. Dönem 1. Yazılı · Yazılıya Hazırlanıyorum",
 "dosya_ad": "9-Sinif-Matematik-MEB-Ornek-Sorular-ve-Cozumleri",
 "ust": "9. SINIF MATEMATİK · MEB ÖRNEK SORULARI VE ÇÖZÜMLERİ",
 "baslik": "9. Sınıf Matematik MEB Örnek Soruları ve Çözümleri",
 "kapak_alt": "Sorular: MEB Ortaöğretim Genel Müdürlüğü, Yazılıya Hazırlanıyorum (1. Dönem - 1. Yazılı, 2026-2027). Çözümler: OYSS Yazılı Koçum.",
 "kutular": [["MEB'in soruları","Bakanlığın 2026-2027 örnek soruları, eksiksiz."],["Adım adım çözüm","Her adımın nedeni ve kullanılan kural."],["Puanlama","MEB puanlamasına göre neyi yazarsan kaç puan."]],
 "konular": [{"ad": "Soru 1 · Üslü gösterimle karşılaştırma", "kod": "MAT.9.1.1"}, ... , {"ad": "Kullanılan formüller", "kod": ""}]}
```
Kapakta en fazla 8 satır (gerekirse soruları grupla: "Soru 3–4 · ...").

### Kaynak
Soruları ve MEB'in kendi çözümlerini/puanlamasını Google Drive'dan oku: ToolSearch ile `mcp__Google_Drive__read_file_content` yükle, verilen fileId ile oku. Metin PDF'ten çıkarıldığı için bozuk/karışık yerler var (kesirler, kökler "§3" = √3, "¡" = ⇒, tablo hücreleri karışık, şekil etiketleri dağınık). Soruyu matematiksel olarak tutarlı biçimde yeniden kur; şüpheli bir veri varsa MEB çözümüyle karşılaştırarak doğru değeri bul.

### Sayfa yapısı (content/mebN.html)
1. Kısa giriş sayfası: `<section class="konu">` + konu-bas ("MEB Örnek Soruları", alt satır "Yazılıya Hazırlanıyorum · 1. Dönem 1. Yazılı · 2026-2027") + kısa "Bu kitapçık nasıl kullanılır?" kutusu (önce soruyu kendin çöz, sonra çözüme bak) + MEB'in **soru–öğrenme çıktısı–puan** tablosu (`table.tam`).
2. Her MEB sorusu için (her soru yeni sayfadan: `<section class="konu">`):
   - konu-bas: no = soru numarası, h2 = sorunun kısa adı, kod = öğrenme çıktısı kodu + kısa adı.
   - Sorunun TAM metni, MEB'deki gibi (alt maddeler 1.1, 1.2 …, puanlarıyla) şu kutuda:
     ```html
     <div class="meb-soru"><div class="ms-bas"><span>MEB · SORU 2</span><small>15 puan</small></div>
       <div class="ms-govde"> ...soru metni, tablo, şekil (SVG ile yeniden çizilmiş)... </div></div>
     ```
     Şekilleri SVG ile verilen ölçülere sadık ve okunaklı çiz (kareli zemin, üçgen, grafik, serpme diyagramı, tablo vb.).
   - "Neyi biliyoruz / Ne isteniyor?" küçük bir `kutu ipucu` (2–4 madde).
   - Çözüm: `.ornek` YERİNE doğrudan adımlar: `<h3>Çözüm</h3>` + `.adim` blokları (her adımda ne yaptığını ve NEDEN yaptığını öğrenciye anlat; MEB çözümüyle aynı sonuca ulaş). Alt maddeleri `<h4>1.1</h4>` gibi ayır. Her alt maddenin sonunda `<span class="cevap">…</span>`.
   - MEB'in puanlaması: `kutu formul` içinde "Puanlama (MEB)" — hangi adım kaç puan; kısmi puan ölçütleri varsa onlar da.
   - `kutu formul` "Kullanılan kural / formül": bu çözümde kullanılan formüller (ör. `sin²α + cos²α = 1`, iç açıortay teoremi, BSO formülü).
   - `kutu hata` "Bu soruda puan kaybettiren hatalar": 2–3 madde.
   - Gerekirse "Kendini dene" mini benzer soru (cevabıyla, 1 tane, isteğe bağlı).
3. Son bölüm `<section class="ozet">`: "Bu sınavda kullanılan formüller" — soru soru değil, konu konu derlenmiş formül/kural özeti (ozet-grid kutuları).
- Tüm sayısal sonuçları python ile yeniden hesapla. MEB çözümünde hata/eksik görürsen doğrusunu yaz ve küçük bir "Not" ekle.
- Hedef: 10–22 sayfa.

---------------------------------------------------------------
## B) Tek sayfa Formül Kartı  (KEY: formN, ör. form9)

### content/formN.json
```json
{"sinif": 9, "kapak": false,
 "dosya_ad": "9-Sinif-Matematik-1-Donem-1-Yazili-Formul-Karti",
 "ust": "9. SINIF MATEMATİK · FORMÜL KARTI",
 "baslik": "9. Sınıf Matematik 1. Dönem 1. Yazılı Formül Kartı",
 "konular": []}
```
### content/formN.html — TAM OLARAK 1 SAYFA (A4) olmalı
```html
<section class="fs">
  <div class="fs-bas"><span class="no">9</span><div><h2>Matematik Formül Kartı · 1. Dönem 1. Yazılı</h2><small>2026-2027 · Konu-soru dağılımındaki tüm konular · OYSS Yazılı Koçum · Hazırlayan: Zekacademy</small></div></div>
  <div class="fs-grid">
    <div class="fs-k"><h4>Üslü ifadeler</h4><ul><li><span class="m">a<sup>m</sup> · a<sup>n</sup> = a<sup>m+n</sup></span></li> ...</ul></div>
    <div class="fs-k vurgu-k"> ... en önemli/en sık kullanılan kurallar ... </div>
    <div class="fs-k dikkat-k"><h4>Sık yapılan hatalar</h4> ... </div>
  </div>
  <div class="fs-alt">★ = MEB örnek sorularında kullanıldı.</div>   (yalnızca 9–11)
</section>
```
- İçerik: o sınıfın 1. dönem 1. yazılı kapsamındaki (MEB 2026-2027 konu-soru dağılımı) TÜM konuların formülleri, kuralları, özel değerler/tablolar, tanım cümleleri (kısa). Kaynak olarak bu sınıfın konu kitapçığını kullan: `content/gN.html` (aynı kapsamı anlatır). 9–11 için MEB örnek sorularında kullanılanları ★ ile işaretle.
- Pratik olmalı: madde madde, kısa, örnekli tek satırlar (ör. "Taban 3 katı, yükseklik ½ ⇒ alan 1,5 katı").
- Konu sırası müfredat sırası. Kutu başlıkları konu adları.
- 1 sayfaya sığdır: `python3 -c "from pypdf import PdfReader;print(len(PdfReader('out/<dosya_ad>.pdf').pages))"` → 1 olmalı. Taşarsa maddeleri kısalt; yazı boyutunu değiştirme. Sayfanın altında çok boşluk kalırsa (çeyrekten fazla) faydalı içerik ekle.
- Küçük SVG (ör. birim çember, özel üçgenler, serpme diyagramı bölgeleri) eklenebilir ama yer kaplamasın.

---------------------------------------------------------------
## Son kontrol (zorunlu)
1. Derleme UYARI'sız.
2. `pdftoppm -r 45 -png out/<dosya_ad>.pdf preview/<KEY>` → tüm sayfalara Read ile bak; şekil/tablo sayfalarına -r 90 ile yakından bak. Formül kartına -r 110 ile bak (okunaklı mı, kesir/kök yazımı düzgün mü).
3. Rapor ≤ 12 satır: sayfa sayıları, MEB metninde düzelttiğin bozuk yerler, MEB çözümünden farklı bulduğun bir şey varsa, emin olmadıkların.
