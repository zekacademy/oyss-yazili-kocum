# İçerik Yazım Kılavuzu — OYSS Yazılı Koçum Matematik PDF'leri

Her sınıf için iki dosya yazılır:
- `content/gN.json` — kapak bilgisi
- `content/gN.html` — kapaktan sonraki tüm sayfalar (yalnızca body parçası, `<html>/<head>` YOK)

PDF'i görmek için: `cd /home/claude/oyss && python3 build.py N` → `out/N-Sinif-...pdf`.
Sayfaları PNG olarak kontrol: `pdftoppm -r 60 -png out/N-*.pdf preview/gN` sonra Read ile bak.

## gN.json
```json
{"sinif": 9,
 "konular": [
   {"ad": "Üslü ve Köklü Gösterimler", "kod": "MAT.9.1.1"},
   {"ad": "Deneme Yazılısı + Cevap Anahtarı", "kod": ""}
 ]}
```
Kapakta en fazla 7 satır olsun (sığması için).

## Genel kurallar
- Dil: Türkçe, öğrenciye "sen" diye hitap eden, sıcak ama ciddi bir öğretmen dili. Sıfırdan anlat: önce sezgi/günlük hayat örneği, sonra tanım, sonra kural, sonra örnek.
- İÇERİK TAMAMEN ÖZGÜN OLMALI. Drive'daki yayınevi PDF'lerinden soru, metin, tablo KOPYALAMA; sadece konu kapsamı ve soru TARZI için ilham al.
- Sorular 2026-2027 MEB ortak yazılı tarzında: açık uçlu, "işlemlerinizi göstererek", a) b) c) alt maddeli, gerçek yaşam bağlamlı, gerekçe/açıklama isteyen. Çoktan seçmeli YOK.
- HER sayısal sonucu python ile hesaplayarak doğrula (`python3 -c ...`). Yanlış bir çözüm kabul edilemez. Geometri sorularında verilen ölçülerin gerçekten çizilebilir/tutarlı olduğunu kontrol et.
- Emoji kullanma. Uzun düz paragraf yerine kutular, adımlar, tablolar kullan.

## Sayfa yapısı (sırayla)
1. `<section class="konu">` — her ana konu (öğrenme çıktısı) için bir bölüm; yeni sayfadan başlar.
   - Konu anlatımı (tanım, kurallar, dikkat kutuları, şekiller)
   - En az 4–6 çözümlü örnek (kolaydan zora; en az 2 tanesi yazılı tarzı alt maddeli, gerçek yaşam bağlamlı)
2. `<section class="ozet">` — Tüm konuların 1 sayfalık özeti (ozet-grid içinde kutular) + "Yazılıda en sık yapılan hatalar"
3. `<section class="deneme">` — Deneme yazılısı: 7–10 soru, toplam 100 puan, cevap için `.bosluk` alanlı
4. `<section class="anahtar">` — Deneme yazılısının tam çözümleri + puanlama

## Bileşenler (bunları kullan)

Konu başlığı:
```html
<section class="konu">
  <div class="konu-bas"><div class="no">1</div><div class="ad"><h2>Üslü Gösterimler</h2><div class="kod">MAT.9.1.1 · Gerçek sayıların üslü ve köklü gösterimleriyle işlemler</div></div></div>
  <h3>Alt başlık</h3> <h4>Daha küçük başlık</h4> <p>...</p>
</section>
```

Kutular (`.et` içi etiket metni):
```html
<div class="kutu tanim"><span class="et">Tanım</span><p>...</p></div>
<div class="kutu formul"><span class="et">Kural</span><p>...</p></div>
<div class="kutu dikkat"><span class="et">Dikkat</span><p>...</p></div>
<div class="kutu hata"><span class="et">Sık yapılan hata</span><p>...</p></div>
<div class="kutu ipucu"><span class="et">İpucu</span><p>...</p></div>
```

Çözümlü örnek:
```html
<div class="ornek">
  <div class="soru">
    <div class="bas"><span class="rozet">ÖRNEK 3</span><span class="tur">Yazılı tarzı · Gerçek yaşam</span></div>
    <p>Soru metni ...</p>
    <div class="alt-soru"><b class="h">a)</b> ... </div>
    <div class="alt-soru"><b class="h">b)</b> ... </div>
  </div>
  <div class="cozum">
    <div class="adim"><span class="n">1</span><div>Önce ... </div></div>
    <div class="adim"><span class="n">2</span><div>... </div></div>
    <span class="cevap">a) 12 cm · b) 30°</span>
  </div>
</div>
```

Matematik yazımı (LaTeX YOK, düz HTML):
- Satır içi formül: `<span class="m">2<sup>3</sup> · 2<sup>4</sup> = 2<sup>7</sup></span>`
- Değişken italik: `<span class="v">x</span>` (m içinde de kullanılabilir)
- Kesir: `<span class="fr"><span>3</span><span>4</span></span>`
- Karekök: `<span class="rt">√<span class="ri">12</span></span>`; küpkök: `<span class="rt"><span class="ix">3</span>√<span class="ri">8</span></span>`
- Ortalanmış blok formül: `<div class="blok">a<sup>m</sup> · a<sup>n</sup> = a<sup>m+n</sup></div>`
- Çarpma: `·` veya `×`, bölme `:` (ortaokul) ya da kesir; eksi işareti için `−` (U+2212); derece `°`; ≤ ≥ ≠ ∈ ∉ ⊂ ∪ ∩ ∅ ℝ ℤ ℚ ℕ ∞ π α β θ ∥ ⊥ ∠ △ kullanılabilir.
- Vurgu: `<span class="vurgu">...</span>`, doğru sonuç `<span class="ok">...</span>`

Tablo: `<table class="tam">` (th başlıklı). Sol hizalı metin tablo: `class="tam sol"`.

Şekiller: geometri, sayı doğrusu, grafik, serpme diyagramı vb. için inline SVG çiz (çok önemli — 5, 10, 11. sınıf geometri ağırlıklı):
```html
<div class="sekil"><svg viewBox="0 0 300 160" width="300"> ... </svg></div>
```
- Çizgi rengi `#1d2a24`, vurgu `#178a4e`, yardımcı `#2563a8`, kırmızı `#b93a32`; yazılar `font-family="Inter" font-size="12"`.
- Şekil ölçüleri soruda verilen sayılarla uyumlu olsun (orantılı çiz). Açı yaylarını `path` ile çiz.
- Yan yana: `<div class="ikili"><div>...</div><div class="sekil">svg</div></div>`

Özet:
```html
<section class="ozet">
  <div class="konu-bas"><div class="no">★</div><div class="ad"><h2>Yazılı Öncesi Hızlı Tekrar</h2><div class="kod">Tüm konuların özeti</div></div></div>
  <div class="ozet-grid"> <div class="kutu formul"><span class="et">...</span>...</div> ... </div>
</section>
```

Deneme:
```html
<section class="deneme">
  <div class="deneme-ust"><div><h2>Deneme Yazılısı</h2><div class="bilgi">9. Sınıf Matematik · 1. Dönem 1. Ortak Yazılı · Süre: 40 dk · 100 puan</div></div><div class="bilgi">Senaryo tarzı: açık uçlu</div>
    <div class="kim"><span>Adı Soyadı:</span><span>Sınıfı / No:</span><span>Puan:</span></div></div>
  <div class="dsoru"><span class="puan">10 puan</span><span class="no">1.</span> Soru ... <div class="alt-soru"><b class="h">a)</b> ... <span class="puan">5 p</span></div><div class="bosluk"></div></div>
</section>
<section class="anahtar">
  <div class="konu-bas"><div class="no">✓</div><div class="ad"><h2>Cevap Anahtarı ve Çözümler</h2><div class="kod">Deneme yazılısının adım adım çözümü ve puanlama</div></div></div>
  <div class="dsoru"><span class="no">1.</span> <div class="adim"><span class="n">1</span><div>...</div></div> <span class="cevap">...</span></div>
</section>
```
`.bosluk` (24mm), `.bosluk k` (16mm), `.bosluk u` (34mm).

## Hedef uzunluk
Konu başına ~2–4 sayfa; toplam PDF 16–28 sayfa. Kaliteli, dolu, hatasız içerik — kısa ama boş değil.

## Son kontrol (zorunlu)
1. `python3 build.py N` hatasız çalışsın.
2. `pdftoppm -r 50 -png out/N-*.pdf preview/gN` → TÜM sayfalara Read ile bak: taşan/kesilen kutu, boş sayfa, bozuk SVG, yanlış kesir yazımı olmasın. Sorun varsa düzelt, tekrar üret.
3. Her örneğin ve deneme sorusunun cevabını python ile yeniden hesapla.
