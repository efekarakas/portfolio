# V5 aktarım ve kontrol raporu

Kontrol tarihi: 14 Aralık 2026 (Europe/Istanbul).

## Kaynağın korunması

Yüklenen tek dosya `Efe-Karakas-Portfolio-V5.html` (65.885 bayt), özgün adıyla
depo köküne alındı. Yüklemede ek klasör veya varlık dosyası bulunmuyordu.
Tasarım, içerik, CSS ve JavaScript değiştirilmedi. Pages için `index.html`
birebir kopyası ve `.nojekyll` eklendi. Mevcut README açıklaması korundu.

Yüklenen dosya ve iki depo kopyasının SHA-256 değeri aynıdır:

```text
2884bf8a676747e79c549d1c6335ad06ed16557a1a91b131a84b922c7c5289a9
```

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
   engellendi. Bu, hedef sitelerin 403 döndürdüğünü veya bağlantıların bozuk
   olduğunu göstermez. Kaynaklardaki iddiaların doğruluğu da doğrulanmış değildir.
   - https://robochallenge.ro/standings/11
   - https://robochallenge.ro/participants/countries
   - https://www.trakya.edu.tr/haber/trakya-universitesi-ogrencileri-robochallenge-2026-da-universitemizi-basariyla-temsil-etti
   - https://www-en.trakya.edu.tr/news/trakya-university-students-successfully-represented-our-university-at-robochallenge-2026
2. **JavaScript kapalıyken gezinme sınırlı.** `#en/` açıldığında Türkçe ana sayfa
   görünür; dil ve proje geçişleri JavaScript gerektirir. Özgün davranış korundu.
3. **Ok simgeleri fonta bağlı.** Bu Linux test ortamındaki ekran görüntülerinde
   bazı `↗` işaretleri eksik glif kutusu olarak görünüyor. Kaynakta doğru Unicode
   karakteri var; kullanılan sistem fontlarına bağlı görünüm farkı için gerçek
   hedef cihazlarda kontrol önerilir. Tasarım veya font değiştirilmedi.
4. **İki HTML kopyası birlikte güncellenmeli.** Dosya adını koruyup Pages ana
   girişini sağlamak için kullanılan kopyaların zamanla ayrışmaması gerekir;
   README'deki `cp` ve `cmp` komutları bunu kontrol eder.

GitHub Pages için dosya yapısı hazırdır. Yayın ayarı değiştirilmedi;
`main` dalına birleştirme yapılmadan incelemeye sunulur.
