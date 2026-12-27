# Sözel Dersler — 1. Dönem 2. Ortak Yazılı Seti Ek Kılavuzu (2026-2027)

Türkçe, Türk Dili ve Edebiyatı, Sosyal Bilgiler, T.C. İnkılap Tarihi, Tarih, Coğrafya, Felsefe, Din Kültürü ve Ahlak Bilgisi, İngilizce için.
Sırayla oku: README.md, KILAVUZ.md (bileşenler), Y2_EK.md (yapı, üç çıktı, sayfa kuralları), SONGUN_EK.md (son gün yapısı), MEB_FORMUL_EK.md yalnız "B) Tek sayfa Formül Kartı" (kart yapısı), sonra bunu. Bu dosya Y2_EK.md'den farklı olan her şeyde önceliklidir. Eski rehberlerdeki scratchpad yollarını YOK SAY.

## Ders bilgileri (json alanları) ve KEY'ler
| Ders | base | "ders" | "ders_dosya" | "ikon" |
|---|---|---|---|---|
| Türkçe | tr | TÜRKÇE | Turkce | ✎ |
| Türk Dili ve Edebiyatı | tde | TÜRK DİLİ VE EDEBİYATI | Turk-Dili-ve-Edebiyati | ❦ |
| Sosyal Bilgiler | sos | SOSYAL BİLGİLER | Sosyal-Bilgiler | ⌖ |
| İngilizce | ing | İNGİLİZCE | Ingilizce | Aa |
| Din Kültürü ve Ahlak Bilgisi | din | DİN KÜLTÜRÜ VE AHLAK BİLGİSİ | Din-Kulturu | ☾ |
| T.C. İnkılap Tarihi ve Atatürkçülük | ink | İNKILAP TARİHİ VE ATATÜRKÇÜLÜK | Inkilap-Tarihi | ★ |
| Tarih | tar | TARİH | Tarih | ⌛ |
| Coğrafya | cog | COĞRAFYA | Cografya | ◍ |
| Felsefe | fel | FELSEFE | Felsefe | ✦ |

KEY'ler: `<base><N>y2` (konu kitapçığı), `form<base><N>y2` (özet kartı), `son<base><N>y2` (son gün). Ör. `tr7y2`, `formtr7y2`, `sontr7y2`.
dosya_ad (DEĞİŞTİRME, site bunları arar): `<N>-Sinif-<ders_dosya>-1-Donem-2-Yazili-Konu-Kitapcigi`, `<N>-Sinif-<ders_dosya>-1-Donem-2-Yazili-Formul-Karti`, `<N>-Sinif-<ders_dosya>-Son-Gun-2-Yazili-Calismasi`.
Her üç json'a "ders", "ders_dosya", "ikon" alanlarını koy → build.py otomatik MAVİ tema basar.

## Farklar
- Formül kartı yerine **Özet Kartı**: başlık "<Ders> Özet Kartı · 1. Dönem 2. Yazılı"; içerik: kavramlar ve tanımlar, kronoloji/olay–sonuç tabloları, harita/yer bilgisi, kurallar (dil bilgisi, söz sanatları), anahtar kelimeler, "yazılıda böyle yaz" cevap kalıpları. TAM 1 sayfa. ust: "<N>. SINIF <DERS> · ÖZET KARTI · 2. YAZILI".
- Yazılı tarzı: açık uçlu; kaynak metin / görsel betimleme / tablo / harita taslağı / zaman çizelgesi / vaka verip yorum, gerekçe, karşılaştırma, çıkarım isteyen alt maddeli sorular (Maarif modeli). Çoktan seçmeli YOK. Her çözümlü örnekte "Örnek cevap" + "Puanlama ölçütü" (hangi unsur kaç puan; kısmi puan) ver.
- Kitapçık: her yeni çıktı için anlatım (kavramlar, neden-sonuç, örnek olay), 3–5 çözümlü yazılı tarzı örnek; devam eden konular kısa ve yeni yazılmış hızlı tekrar. Şekil gerekiyorsa basit inline SVG (zaman çizelgesi, kavram haritası, şematik harita, grafik). Gerçek ülke/kıta haritası çizmeye çalışma; şematik çiz ve "şematiktir" de.
- Dağılım: `/home/claude/oyss/kaynak_y2/<pk>.json`. Bu json'u temel al; kaynağını açabiliyorsan (WebFetch ya da Agent subagent_type "web-fetch") en az bir senaryoyu teyit et; yanlışsa json'u düzelt. Açamazsan json'u kullan ve son gün sayfa 1 notuna "ODSGM'den doğrulanamadı; okulunun senaryosunu esas al" yaz.
- Deneme yazılısı: resmî senaryolardan birine birebir uy (soru sayısı ve çıktılar), 100 puan, süre 40 dk; bilgi satırına senaryoyu yaz. Ülke geneli sınavda (7. sınıf Türkçe) kılavuzdaki soru sayısı ve puanlara birebir uy.

## Telif ve doğruluk (ÇOK ÖNEMLİ)
- Okuma metinleri, şiirler, hikâyeler, diyaloglar, İngilizce okuma parçaları ÖZGÜN yazılır (sen yaz). Telifli modern eserlerden (1929 sonrası yayımlananlar) alıntı YAPMA; yazar/eser adını bilgi olarak anmak serbest. Ancak 1929 öncesi telifsiz metinlerden (ör. Yunus Emre, Karacaoğlan, Fuzûlî, Bâkî, Nef'î, Nâmık Kemal, Tevfik Fikret'in 1929 öncesi şiirleri, Dede Korkut, Orhun Yazıtları'nın sadeleştirilmiş ifadesi) kısa beyit/dörtlük alıntısı serbest; emin olmadığın tarihli metni koyma.
- Din Kültürü: ayet/hadis gerekiyorsa kısa tut, kaynağını yaz (ör. Bakara 2/286; Buhârî), anlamı kendi sade cümlenle aktar ("anlamı:"), uzun meal kopyalama. Mezhepler ve inanç konularında ders kitabı dili, tarafsız ve saygılı.
- Tarih/İnkılap/Coğrafya: tarih, yer, kişi, sayı bilgileri kesin olmalı; emin olmadığını yazma. Tartışmalı yorumları kesin bilgi gibi sunma; ders kitabı (Maarif 2024 programı, 12. sınıf hariç) çerçevesinde kal.
- İngilizce: konu anlatımı Türkçe açıklamalı, örnekler İngilizce; kelime listeleri Türkçe karşılıklı; dil bilgisi doğru ve seviyeye uygun (CEFR). Dinleme sorusu yazma (yazılı sınavda yok); "speaking/listening uygulaması öğretmence ayrıca yapılır" notu yeterli.
- Türkçe/Edebiyat: dil bilgisi terimleri ders kitabı terimleri; yazma sorusunda değerlendirme ölçütleri (giriş-gelişme-sonuç, paragraf, yazım-noktalama, başlık, kelime sayısı) ver.

## Son kontrol
Üç KEY UYARI'sız derlenmeli; sayfa: kitapçık 14–26, özet kartı 1, son gün 5–6 (`python3 -c "from pypdf import PdfReader;print(len(PdfReader('out/<dosya_ad>.pdf').pages))"`). `pdftoppm -r 45 -png` ile tüm sayfalara bak (yarı boş sayfa, taşma, çakışan etiket); özet kartına -r 100. git komutu ÇALIŞTIRMA. build.py/style.css/rehberler ve başka KEY'lere DOKUNMA.
