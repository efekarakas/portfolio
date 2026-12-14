# V5 aktarım ve kontrol raporu

Kontrol tarihi: 14 Aralık 2026 (Europe/Istanbul).

## Kaynağın korunması

Yüklenen tek dosya özgün adıyla depo kökünde tek düzenleme kaynağıdır.
Ek varlık dosyası veya harici bağımlılık eklenmedi. Metinler, bağlantılar,
sayfa düzeni, renkler ve yönlendirme JavaScript'i korundu.

14 Aralık düzeltmesi: 26 çapraz, 50 sağ ve 22 sol ok (toplam 98), sistem
fontuna bağlı karakterler yerine `currentColor` ve `em` boyutlarını kullanan
satır içi SVG ile çizilir. Dekoratif SVG'ler `aria-hidden` ve `focusable=false`
ile bağlantı adlarını veya klavye odağını değiştirmez. Ok dönüşümleri ve eklenen
ikon CSS'i geri alındığında önceki HTML'nin birebir elde edildiği doğrulandı.

`index.html`, `python3 scripts/sync_html.py` ile tek kaynaktan üretilir.
`--check` farkı yazmadan algılar; GitHub Actions her push/PR üzerinde kontrol eder.
Eksik hedef, hedefte elle değişiklik, kaynak güncellemesi, bayt koruması ve yeniden
üretim senaryolarını kapsayan senkronizasyon testi geçti. Zorunlu merge kontrolü
olarak dal koruması yapılandırılmadı; başarısız kontrol atlanmamalıdır.

## Doğrulama

Playwright ve headless Chromium 156.0.8078.79 ile yerel HTTP sunucusunun
`/portfolio/` yolu üzerinde test edildi; canlı GitHub Pages testi değildir.

| Kontrol | Sonuç |
| --- | --- |
| Ana giriş | HTTP 200 |
| 14 TR/EN görünüm × 8 ekran genişliği | 112 kontrol geçti |
| Genişlikler | 320, 375, 390, 450, 768, 800, 1024, 1440 CSS piksel |
| Yatay taşma, görünür rota, belge dili | Hata bulunmadı |
| İç bağlantılar | 390 px genişlikte 174 tıklama/klavye etkinleştirmesi geçti |
| Proje, dil, bölüm ve içeriğe geç bağlantıları | Beklenen görünüm/hedef bulundu; içeriğe geç ana içeriğe odaklandı |
| Derin bağlantıda yenileme | İngilizce AeroHinge görünümü korundu |
| Tarayıcı geri/ileri | Türkçe ana sayfa ve Get The Way arasında geçti |
| Dokunmatik emülasyon | iPhone 13 profiliyle dil ve proje geçişi geçti (Chromium) |
| JavaScript çalışma hataları | Yakalanmadı |
| Yinelenen HTML id | Bulunmadı |
| Görsel kontrol | 390 px mobil ve 1440 px masaüstü ana sayfa incelendi |

Gerçek iOS/Safari, Firefox veya fiziksel telefon testi yapılmadı.

## Gizli anahtar ve kişisel bilgi incelemesi

Kaynak kodu ve metin incelemesinde özel anahtar, GitHub/AWS/Google API anahtarı,
JWT değeri, parola/secret ataması veya bearer token bulunmadı. E-posta, telefon
ve IP adresi bulunmadı. Harici script, form, iframe veya izleme kodu yoktur.
Bu inceleme, tüm olası gizli bilgi biçimlerini kapsayan bir güvenlik garantisi değildir.

İçerikte Efe Karakaş adı, üniversite/bölüm/sınıf bilgisi, zorunlu staj tarihleri,
etkinlik tarihleri ve konumları ile ekip arkadaşı Menar Şenol'un adı bulunuyor.
Bunlar portföy içeriği olarak korunmuştur; depo herkese açık olduğundan PR'daki
bu bilgiler de herkes tarafından görülebilir. Redaksiyon yapılmadı.

## Sorunlar ve doğrulama sınırları

1. **Dış bağlantılar doğrulanamadı.** Aşağıdaki dört benzersiz URL'ye GET isteği
   ortamın proxy/ağ filtresinde `Tunnel connection failed: 403 Forbidden` ile
   engellendi. Düzeltme sonrasında yeniden deneme de aynı sonucu verdi. Bu, hedef sitelerin 403 döndürdüğünü veya bağlantıların bozuk
   olduğunu göstermez. Kaynaklardaki iddiaların doğruluğu da doğrulanmış değildir.
   - https://robochallenge.ro/standings/11
   - https://robochallenge.ro/participants/countries
   - https://www.trakya.edu.tr/haber/trakya-universitesi-ogrencileri-robochallenge-2026-da-universitemizi-basariyla-temsil-etti
   - https://www-en.trakya.edu.tr/news/trakya-university-students-successfully-represented-our-university-at-robochallenge-2026
2. **JavaScript kapalıyken gezinme sınırlı.** `#en/` açıldığında Türkçe ana sayfa
   görünür; dil ve proje geçişleri JavaScript gerektirir. Özgün davranış korundu.
3. **Ok simgeleri düzeltildi.** SVG çizimleri font gliflerine bağlı değildir;
   mevcut yerleşim ve renkleri kullanır. Mobil ve masaüstü görsel kontrolü yapıldı.
4. **HTML farklılaşması kontrol altında.** Tek kaynak, üretim komutu ve CI eşitlik
   kontrolü eklendi. `index.html` elle düzenlenmemelidir.

GitHub Pages için dosya yapısı hazırdır. Yayın ayarı değiştirilmedi;
`main` dalına birleştirme yapılmadan incelemeye sunulur.
