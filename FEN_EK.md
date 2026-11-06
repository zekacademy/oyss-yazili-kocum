# Fen Dersleri Ek Kılavuzu (KILAVUZ.md'ye ek — ikisini de oku)

KILAVUZ.md'deki her kural geçerli (bileşenler, HTML ile formül yazımı, sayfa yapısı, özgün içerik, son kontrol). Farklar:

## Dosya adları ve derleme
- Anahtar (KEY): `fen5`, `fen6`, `fen7`, `fen8`, `fiz9`, `fiz10`, `fiz11`, `kim9`, `kim10`, `kim11`, `biy9`, `biy10`, `biy11`
- Dosyalar: `content/KEY.json`, `content/KEY.html`; derleme: `cd /home/claude/oyss && python3 build.py KEY`
- KEY.json örneği:
```json
{"sinif": 9, "ders": "FİZİK", "ders_dosya": "Fizik", "ikon": "Φ",
 "konular": [{"ad": "Fizik Bilimine Giriş", "kod": "FİZ.9.1.1"}, {"ad": "Deneme Yazılısı + Cevap Anahtarı", "kod": ""}]}
```
  - ders / ders_dosya / ikon: Fen Bilimleri → "FEN BİLİMLERİ"/"Fen-Bilimleri"/"⚗"; Fizik → "FİZİK"/"Fizik"/"Φ"; Kimya → "KİMYA"/"Kimya"/"⚛"; Biyoloji → "BİYOLOJİ"/"Biyoloji"/"✿".
  - İsteğe bağlı `"kapak_alt"`: kapak alt satırı (ör. resmi dağılım henüz açıklanmadıysa bunu belirten cümle).
- build.py derleme sonunda "UYARI: Sayfa genişliğinden taşan öğeler..." yazarsa MUTLAKA düzelt (geniş tablo/SVG tüm PDF'i küçültür). Çok sütunlu tabloları satırlara böl; SVG'lere `width` ≤ 640 ver.
- style.css, build.py, KILAVUZ.md DEĞİŞTİRME. Başka KEY'lerin dosyalarına dokunma.
- Kendi geçici dosyaların için yalnızca `/tmp/claude-0/-home-claude/443a8bdd-fef7-541f-95ba-a40018b39d48/scratchpad/KEY/` klasörünü kullan. Önizlemeleri `preview/KEY-*.png` adıyla üret (başka adla değil).

## Kapsamı bul (önce bunu yap)
1. Resmi 2026-2027 1. dönem 1. ortak yazılı konu-soru dağılımı: WebSearch ile `bilimsenligi <N>. sınıf <ders> ortak yazılı konu-soru dağılımı 2026-2027` ara, çıkan bilimsenligi.com sayfasını WebFetch et (prompt: "Yalnızca 1. dönem 1. ortak yazılı öğrenme çıktılarını/kazanımlarını kodlarıyla ve senaryo bazlı soru sayılarıyla listele"). Bulamazsan MEB/odm sitelerinde ara. 1. yazılı "ülke geneli ortak sınav" olup dağılım açıklanmamışsa, programın ilk ünitesi/temasının ilk öğrenme çıktılarını kapsa ve bunu kapakta `kapak_alt` ile + ilk konunun başında bir "Not" kutusuyla belirt.
2. Drive (sadece tarz için, KOPYALAMA): ToolSearch ile `mcp__Google_Drive__search_files` yükle; sorgu `title contains '<N>. Sınıf <Ders>' and createdTime > '2026-11-01T00:00:00Z'` (Fen için Ders = "Fen"). En fazla 1–2 küçük (<2 MB) dosyayı `read_file_content` ile oku. Büyük dosyaları açma.

## Fen içeriği için
- Sıfırdan, kavramı günlük hayattan başlatarak anlat; Maarif modeli dersleri için "gözlem, deney, değişken, hipotez, veri yorumlama, grafik okuma" becerilerini örneklere yansıt.
- Yazılı tarzı: açık uçlu, deney düzeneği / tablo / grafik verip yorum isteyen, gerekçe isteyen alt maddeli sorular. Çoktan seçmeli YOK.
- Şekiller (inline SVG) çok önemli: deney düzenekleri, kuvvet/hareket diyagramları, grafikler, atom modelleri, tanecik modelleri, hücre ve organel şemaları, besin zinciri, Güneş-Dünya-Ay modelleri vb. Etiketler çakışmasın, ölçüler tutarlı olsun.
- Sayısal her sonucu (birim dönüşümü, yoğunluk, hız, mol, yüzde vb.) python ile doğrula; birimleri her adımda yaz.
- Bilimsel doğruluk kritik: tanımlar ders kitabı diliyle uyumlu, güncel ve tartışmasız olsun. Emin olmadığın bilgiyi koyma.
- Hedef: 18–28 sayfa (kapak dahil). Konu başına 3–5 çözümlü örnek; deneme 7–10 soru, 100 puan; puanlamalı cevap anahtarı.

## Son kontrol (zorunlu)
1. `python3 build.py KEY` → UYARI yok.
2. `pdftoppm -r 45 -png out/<N>-Sinif-<ders_dosya>-*.pdf preview/KEY` ile tüm sayfaları Read ile gözden geçir (yarı boş sayfa, taşan kutu, çakışan SVG etiketi). Önemli şekil sayfalarına -r 90 ile yakından bak.
3. Raporu kısa tut: sayfa sayısı, kapsamın kaynağı (hangi senaryo/çıktılar), düzelttiklerin, emin olmadıkların.
