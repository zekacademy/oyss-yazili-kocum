# 1. Dönem 2. Yazılı Konu-Soru Dağılımı Araştırması (2026-2027)

Görev: Sana verilen her sınıf/ders için MEB 2026-2027 **1. dönem 2. ortak yazılı** konu-soru dağılım tablosunu bul ve JSON olarak yaz.

Kaynaklar (öncelik sırası): ODSGM (odsgm.meb.gov.tr "1donem-konu-soru-dagilim-tablolari-2026-2027"), il/ilçe MEM PDF'leri, sonra bu tabloyu aktaran siteler: bilimsenligi.com ("<N>. sınıf <ders> ortak yazılı konu-soru dağılımı"), basarisiralamalari.com ("<N>-sinif-<ders>-ortak-sinav-konulari-ve-soru-dagilimi"), unikazan.com/oyss, ykskocum.com/oyss. WebSearch ile ara (mode "standard"; gerekirse "extended"). Sayfaları okumak için WebFetch'in varsa onu, yoksa Agent aracını subagent_type "web-fetch" ile kullan (bir ajana birkaç URL ver; arama sonuçlarında gördüğün URL'leri ver, URL uydurma). Okuduğun sayfalar 2026-2027 içindir mi kontrol et; 2025-2026 tablosunu karıştırma.

Bilgiler:
- Ülke geneli 1. dönem 2. ortak yazılılar: 5 Ocak 2027 7. sınıf Türkçe, 6 Ocak 2027 9. sınıf Matematik (bunlarda MEB kılavuzla tablo yayımlar; yayımlandıysa onu bul, yoksa "durum":"ulke" ve senaryolar boş, kapsamNotu'nda belirt).
- Diğerleri okul genelinde ortak sınav (zümre senaryolardan birini seçer), 4–15 Ocak 2027 civarı.

Her ders için dosya: `/tmp/claude-0/-home-claude-oyss-yazili-kocum/20dfbab9-fdf9-5917-a966-6bd280edbb83/scratchpad/dag2/<N>-<ders-slug>.json` (slug'lar: matematik, fen-bilimleri, fizik, kimya, biyoloji, turkce, turk-dili-ve-edebiyati, ingilizce, tarih, inkilap-tarihi, cografya, sosyal-bilgiler, felsefe, din-kulturu)
```json
{"pk":"10-matematik","durum":"okul",
 "kaynak":[{"ad":"10. Sınıf Matematik Ortak Yazılı Konu-Soru Dağılımı 2026-2027 (bilimsenligi.com)","url":"https://..."}],
 "senaryolar":[{"ad":"Senaryo 1","dagilim":[{"kod":"MAT.10.1.1","ad":"Dik üçgende trigonometrik oranlar ve özdeşlikler","soru":1}]}],
 "yeniKodlar":["MAT.10.3.1","..."],
 "kapsamNotu":"1-3 cümle: 2. yazılı hangi ünite/temaları kapsar; 1. yazılı konuları da var mı; tablo hangi kaynaktan; resmî ODSGM'den doğrulanamadıysa söyle."}
```
- `soru` = o senaryoda o çıktıdan soru sayısı; 0 olanları yazma. Kod ve adları sayfadaki gibi (kısa ad yeterli).
- `yeniKodlar` = 1. yazılıda olmayıp 2. yazılıda gelen çıktılar (sayfadaki 1. yazılı sütunuyla karşılaştır).
- Bulamadığın ders için yine dosya yaz: "senaryolar":[] ve kapsamNotu'nda bulunamadığını ve programın hangi ünitelerinin muhtemel olduğunu (tahmini olduğunu açıkça yazarak) belirt.
- Uydurma sayı YAZMA. Emin değilsen yazma, notta söyle.
Bitince ≤10 satırlık rapor: hangi dosyalar yazıldı, hangilerinde tablo bulunamadı.
