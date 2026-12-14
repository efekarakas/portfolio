# portfolio
Efe Karakaş | Personal Portfolio - Mobile Development, AI and Engineering Projects

## V5 kaynakları

- `Efe-Karakas-Portfolio-V5.html`: Tek düzenleme kaynağı; V5 içerikleri ve tasarımı korunur.
- `index.html`: GitHub Pages açılışı için tek kaynaktan üretilen birebir kopya.
- `.nojekyll`: Statik dosyaların Jekyll işlemi olmadan sunulmasını sağlar.
- `V5-REVIEW.md`: Mobil, bağlantı ve gizli bilgi kontrol raporu.

HTML, CSS ve JavaScript tek dosyadadır; kurulum veya derleme gerekmez.
Yalnızca `Efe-Karakas-Portfolio-V5.html` dosyasını düzenleyin; `index.html` dosyasını elle düzenlemeyin. Sonra:

```sh
python3 scripts/sync_html.py
python3 scripts/sync_html.py --check
python3 -m unittest discover -s scripts -p 'test_*.py'
```

`HTML consistency` GitHub Actions kontrolü her push ve PR üzerinde iki HTML
dosyasını bayt düzeyinde karşılaştırır. Fark varsa kontrol başarısız olur;
kontrol dosyaları değiştirmez. Birleştirmeyi zorunlu olarak engellemesi için
depo dal korumasında bu kontrolün zorunlu seçilmesi gerekir; bu ayar değiştirilmedi.

Oklar, harici font veya JavaScript gerektirmeyen satır içi SVG ile çizilir;
mevcut renk ve boyutları izler, ekran okuyuculardan gizlenir.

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
