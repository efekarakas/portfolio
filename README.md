# portfolio
Efe Karakaş | Personal Portfolio - Mobile Development, AI and Engineering Projects

## V5 kaynakları

- `Efe-Karakas-Portfolio-V5.html`: Yüklenen özgün dosya, değiştirilmeden korunur.
- `index.html`: GitHub Pages açılışı için özgün dosyanın birebir kopyası.
- `.nojekyll`: Statik dosyaların Jekyll işlemi olmadan sunulmasını sağlar.
- `V5-REVIEW.md`: Mobil, bağlantı ve gizli bilgi kontrol raporu.

HTML, CSS ve JavaScript tek dosyadadır; kurulum veya derleme gerekmez.
İleride kaynak güncellendiğinde `index.html` kopyasını da güncelleyin:

```sh
cp Efe-Karakas-Portfolio-V5.html index.html
cmp Efe-Karakas-Portfolio-V5.html index.html
```

## Yerel kontrol

Depo dizininde `python3 -m http.server 3000` çalıştırıp
`http://localhost:3000/` adresini açın.

## GitHub Pages

PR incelenip birleştirildikten sonra **Settings → Pages → Build and deployment**
altında **Deploy from a branch**, **main**, **/ (root)** seçilebilir.
Beklenen adres: `https://efekarakas.github.io/portfolio/`.
Bu aktarım Pages yayın ayarlarını değiştirmez veya yayını başlatmaz.

Mevcut hash rotaları (`#tr/`, `#en/`, `#tr/get-the-way` gibi) `/portfolio/`
altında çalışır; sunucu yönlendirmesi veya SPA için özel `404.html` gerekmez.
