# Online satışı açmak

Site statik (GitHub Pages). Ödeme markanın kendi Shopier mağazasında alınır, bu yüzden veritabanı ve sunucu gerekmez.

## Sitede hazır olanlar
- Sepet, ürün seçimi (renk, ölçü, adet) ve sipariş özeti
- Shopier ödeme düğmeleri: sepette "Shopier ile güvenli öde", ürün penceresinde "Shopier'de satın al"
- Shopier kapalıyken her şey Instagram siparişine döner

## Açmak için
1. Marka Shopier panelinden satışları yeniden açar (mağaza şu an "satışlara ara verdi" uyarısı gösteriyor).
2. `index.html` içinde `const SHOP = { open: false` satırını `open: true` yapın.
3. İsteğe bağlı: ürüne özel Shopier bağlantılarını `SHOPIER_URLS` içine ekleyin, örnek:
   `const SHOPIER_URLS = { "suet": "https://www.shopier.com/ParsCraftLeather/12345678" };`
   Eklenmeyen ürünlerde mağaza ana sayfası açılır.

## Markanın / sizin yapmanız gerekenler
- Markadan site için yazılı onay
- Shopier'de satışların açılması ve ürün bağlantılarının paylaşılması
- Alan adı (isteğe bağlı) ve GitHub Pages'te özel alan adı ayarı
- Sayfadaki "Örnek tasarım" uyarısının kaldırılması (marka onayından sonra)
- Mesafeli satış sözleşmesi, KVKK ve iade metinleri markanın bilgileriyle Shopier'de zaten yer alıyor; siteye ayrıca eklenecekse markanın bilgileriyle hazırlanmalı
