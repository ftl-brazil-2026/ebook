---
title: "Brezilya’nın mekânsal teknoloji ekosisteminden seçkiler"
---

Mekânsal teknoloji ekosisteminden seçilen araçlar, veriler ve kütüphaneler kategorilere göre sıralanıyor. Liste, eğitim kampı boyunca adım adım büyüyor ve her öğrenci katkı verebilir.

::: {.callout-note appearance="simple"}

## Her madde için biçim

``` markdown
- [**Ad**](https://link.com) — ne olduğunu / ne işe yaradığını anlatan kısa açıklama.
```

Bağlantıyı veya açıklamayı birinin hâlâ kontrol etmesi gerekiyorsa satırın sonuna `⚠️ *verificar*` (“kontrol edilecek”) ekleyin. İşaret yoksa madde güvenilir kabul edilir. Adım adım kılavuzun tamamına [Nasıl Katkı Verilir](../course-info/how-to-contribute.md) sayfasından ulaşabilirsiniz.
:::

## Brezilya’nın mekânsal verileri

### Nüfus sayımı / demografi / sosyoekonomik veriler

- [**GeoBR**](https://github.com/ipeaGIT/geobr) — R ve Python ile erişebileceğiniz resmî Brezilya mekânsal verileri (belediye ve eyalet sınırları, sayım bölgeleri, biyomlar vb.).
- [**ipeaData**](https://www.ipeadata.gov.br/) — Ipeadata’nın makroekonomik, finansal ve bölgesel geçmişe dönük zaman serileri.
- **Atlas do Estado Brasileiro** — Brezilya devletine ilişkin kurumsal ve bölgesel göstergeler. ⚠️ *bağlantı kontrol edilecek*

### Sağlık / epidemiyoloji

- [**DataSUS**](https://github.com/rfsaldanha/microdatasus) — SUS’tan (Brezilya’nın kamu sağlık sistemi) derlenmiş ve ön işlemden geçirilmiş veriler.
- [**Brezilya’da sağlık bilgi sistemleri**](https://rfsaldanha.github.io/sis/) — Brezilya’nın başlıca sağlık bilgi sistemlerini tanıtan bir kitap (Portekizce). **R**

### Hidroloji / iklim

- [**ANA / HidroWeb**](https://www.snirh.gov.br/hidroweb/) — Ulusal Su Ajansının geçmişe dönük akarsu debisi ve yağış zaman serileri.
- [**CPTEC / INPE**](https://www.cptec.inpe.br/) — sayısal hava tahmini ve bölgeselleştirilmiş iklim projeksiyonları.

### Arazi kullanımı ve arazi örtüsü / uzaktan algılama

- [**MapBiomas**](https://brasil.mapbiomas.org/) — uydu görüntülerinden üretilen yıllık Brezilya arazi kullanımı ve arazi örtüsü haritaları, geçmişe dönük seriler ve çeşitli çevresel izleme ürünleri.

## QGIS eklentileri

- [**NetFlora**](https://plugins.qgis.org/plugins/Netflora/) — dronlar, mekânsal teknolojiler ve yapay zekâ ile orman envanteri çıkarmaya yarayan eklenti.
- [**QuickMapServices**](https://github.com/nextgis/quickmapservices) — düzinelerce hazır altlığı (Google, Bing, OSM vb.) doğrudan QGIS’e ekler.

## Google Earth Engine (GEE)

- [**geemap**](https://geemap.org/) — Google Earth Engine ile etkileşimli görselleştirme ve analiz yapmaya yarayan Python kütüphanesi.
- [**Google Earth Engine kaynak seçkisi**](https://github.com/gee-community/awesome-google-earth-engine) — GEE için seçilmiş eğitimler, veri kümeleri ve kaynaklar.

## Yapay zekâ

- [**Hugging Face Hub**](https://huggingface.co/) — mekânsal bilgisayarlı görü için de kullanıma hazır yapay zekâ modelleri, veri kümeleri ve demolar sunar.
- [**Kaggle**](https://kaggle.com) — veri kümeleri, örnekler ve model eğitimi için haftada 10 saat "ücretsiz" GPU kullanımı.
- [**Lightning**](https://lightning.ai/clusters) — model eğitimi için hesaplama kümeleri ve GPU kotası.

## Veri tabanları

- [**PostGIS**](https://postgis.net/) — PostgreSQL için mekânsal eklenti ve mekânsal veri tabanlarında fiilî standart.
- [**DuckDB (mekânsal eklenti)**](https://duckdb.org/docs/extensions/spatial) — geometrileri destekleyen ve GeoParquet/Shapefile dosyalarını doğrudan okuyabilen yerel analitik veri tabanı.

## Bulut bilişim

- [**Zarr**](https://zarr.dev/) — iklim ve uydu veri küplerinde yaygın kullanılan, parçalara ayrılmış çok boyutlu dizi biçimi.
- [**COG (bulut için optimize edilmiş GeoTIFF)**](https://www.cogeo.org/) — ihtiyaç duyulan bölümlerin doğrudan buluttan verimli biçimde okunabilmesi için düzenlenmiş GeoTIFF.
- [**GeoParquet**](https://geoparquet.org/) — büyük ölçekli analiz için optimize edilmiş, vektör veriye yönelik sütun tabanlı biçim (Parquet).
- [**STAC (mekânsal ve zamansal varlık kataloğu)**](https://stacspec.org/) — buluttaki mekânsal verileri kataloglamak için açık bir belirtim. Planetary Computer, Earth Engine Catalog ve Brazil Data Cube bu belirtimi temel alır.

## R kütüphaneleri

- [**terra**](https://rspatial.github.io/terra/) — R’de raster ve vektör verilerle çalışmak için kullanılır.
- [**sf**](https://r-spatial.github.io/sf/) — R’de vektör verilerle çalışmak için kullanılan "basit detaylar" paketi.
- [**ggplot2**](https://ggplot2.tidyverse.org/) — statik grafikler ve haritalar üretir, mekânsal veriler için `geom_sf` içerir.
- [**stars**](https://r-spatial.github.io/stars/) — R’de mekânsal ve zamansal dizilerle (çok bantlı rasterlar, veri küpleri) çalışmak için kullanılır.
- [**SITS**](https://github.com/e-sensing/sits) — uydu görüntülerinden oluşan zaman serilerini analiz etmek için Brezilya’da geliştirilmiş paket.

## Python kütüphaneleri

### Mekânsal veriler

- [**Rasterio**](https://rasterio.readthedocs.io/) — uydu görüntüleri ve arazi modelleri gibi mekânsal raster verileri okumak, yazmak ve işlemek için kullanılan Python kütüphanesi.

### Makine öğrenmesi

- [**scikit-learn**](https://scikit-learn.org/) — Python’da "geleneksel" makine öğrenmesi için regresyon, kümeleme ve sınıflandırma araçları sunar.

### Bilgisayarlı görü

- [**OpenCV**](https://opencv.org/) — görüntü düzenleme ve işleme.
- [**scikit-image**](https://scikit-image.org/) — NumPy/SciPy ekosistemiyle bütünleşik bilimsel görüntü işleme.

### Derin öğrenme

- [**PyTorch**](https://pytorch.org/) — araştırmalarda en yaygın kullanılan derin öğrenme çatısı.
- [**transformers**](https://huggingface.co/docs/transformers) — önceden eğitilmiş modelleri (bilgisayarlı görü modelleri dâhil) uygulamalara eklemeyi kolaylaştıran Hugging Face kütüphanesi.
- [**torchgeo**](https://torchgeo.readthedocs.io/) — PyTorch üzerinde mekânsal verilerle derin öğrenme için kullanılan kütüphane (veri kümeleri, örnekleyiciler, hazır modeller).

## Kaynaklar

Başvurulabilecek diğer seçkiler:

- [**Mekânsal kaynak seçkisi**](https://github.com/sacridini/Awesome-Geospatial) — mekânsal kütüphaneler, veriler ve araçlardan oluşan kapsamlı bir liste (Brezilya’ya özgü değil).
- **Awesome-Index** — ⚠️ *tamamlanacak* (adı kaydedildi, bağlantı henüz yok)
