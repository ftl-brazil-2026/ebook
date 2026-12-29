---
title: "Nasıl katkı verilir"
---

Bu kitabın öğrencilerin katkılarıyla büyümesi amaçlandı. Şimdilik doğrudan birkaç farklı şekilde katkı verebilirsiniz, fakat kitabın GitHub deposunu farklı biçimlerde hep birlikte geliştirmeyi hedefliyoruz. Bu yüzden bootcamp boyunca başka yollarla da katkı verebileceksiniz.

Herhangi bir değişiklik yapmadan önce kendi dalınızı oluşturun! [Kurulum](setup.md) sayfasındaki 3. adıma bakın. Böylece depoda daha sonra yapılacak güncellemelerle çakışma yaşamazsınız.

## Awesome Geospatial listesine katkı verme

[Awesome Geospatial](../awesome-geospatial/index.md) sayfasında araçlar platforma göre listelenir (QGIS, Google Earth Engine, makine öğrenmesi, yapay zekâ, veri tabanları, bulut bilişim).

Araç eklemek için [`awesome-geospatial/index.md`](../awesome-geospatial/index.md) dosyasını düzenleyin ve ilgili platformun bölümündeki listeye bir madde ekleyin:

```markdown
- [**Ad**](https://link.com) — aracın ne olduğunu / ne işe yaradığını anlatan kısa açıklama.
```

Bağlantının veya açıklamanın doğru ve güncel olduğundan emin değilseniz satırın sonuna `⚠️ *verificar*` ekleyin. Listenin özgün dosyası Portekizce olduğu için işaret de Portekizce yazılır; Türkçe sayfada “bağlantı kontrol edilecek” olarak görünür. Böylece başkaları bu maddeye güvenmeden önce onu kontrol etmesi gerektiğini bilir. Bu işaret yoksa madde güvenilir kabul edilir.

Eklemek istediğiniz platform için henüz bir bölüm yoksa dosyanın sonunda yeni bir `## Platform Adı` başlığı açın.

## Sağlayıcı diyagramına (balon grafik) katkı verme

[Mekânsal Veri Sağlayıcıları](provedores.qmd) sayfasındaki balon grafik, ilgi duyulan konuları mekânsal veri sağlayıcılarıyla ilişkilendirir. Grafik tek bir dosyadan oluşturulur: [`course-info/data/provedores.json`](data/provedores.json). Grafiği güncellemek için bu dosyayı düzenlemeniz yeterli.

Mevcut bir konuya sağlayıcı eklemek için ilgili kategorinin `provedores` listesine yeni bir nesne ekleyin:

```json
{
  "nome": "Sağlayıcının adı",
  "escopo": "BR",
  "url": "https://example.gov.br/",
  "dado": "Hangi verinin ne amaçla kullanıldığını anlatan kısa bir cümle"
}
```

`escopo` (kapsam) her zaman `"BR"` veya `"GLOBAL"` değerini alır. Yeni bir konu oluşturmak için `categorias` listesine (JSON’un kök düzeyinde) bir nesne ekleyin. Nesnede `nome` (ad), `votos` (oy sayısı, konu ilk anketten gelmediyse `0` yazabilirsiniz) ve konuya ait `provedores` listesi yer alsın.

Commit atmadan önce JSON’un hâlâ geçerli olduğunu kontrol edin:

``` bash
python3 -m json.tool course-info/data/provedores.json > /dev/null
```

Hata mesajı yok = JSON geçerli.

## Bitirme projenizi ekleme

Tüm bitirme projeleri tek bir dosyada listelenir: [`capstone_projects/projects.yml`](../capstone_projects/index.qmd). Her kayıt [Bitirme Projeleri](../capstone_projects/index.qmd) sayfasında bir kart olarak görünür. Başka bir dosyayı düzenlemeniz gerekmez.

Dosyanın sonuna bir kayıt ekleyin:

```yaml
- title: "Proje adı"
  author: "Adınız"
  description: "Hangi problemi ele aldığınızı, hangi verileri kullandığınızı ve hangi sonucu elde ettiğinizi anlatan bir veya iki cümle."
  categories: [Sensoriamento Remoto, Machine Learning]
  site: "https://your-username.github.io/your-project/"   # isteğe bağlı, projenin herkese açık bir sayfası varsa
  repo: "https://github.com/your-username/your-project"   # isteğe bağlı
  # image: images/project-name.png                       # isteğe bağlı: kart için ekran görüntüsü
```

`categories` alanında yalnızca `projects.yml` dosyasının başındaki listede yer alan adları, orada yazıldığı biçimiyle, yani Portekizce kullanın. Türkçe sayfadaki karşılıkları `projects.tr.yml` dosyasında yer alır. Önce 1–2 **konu** (ör. `Ilhas de Calor`, `Riscos e Desastres`), ardından 1–3 **teknik** (ör. `Sensoriamento Remoto`, `Machine Learning`, `WebGIS`) ekleyin. Böylece sayfadaki kategori filtresi düzenli kalır.

`site` ve `repo` alanlarından en az birini doldurun. `site` varsa kart sayfanızın canlı önizlemesini gösterir. `site` yoksa kartta depo bağlantısının bulunduğu bir bölüm görünür. Sitenizde büyük haritalar varsa veya sayfa açılırken çok miktarda veri yükleniyorsa ana sayfanın ekran görüntüsünü `capstone_projects/images/` dizinine kaydedin ve `image` alanını kullanın. Kartta önizleme yerine bu görüntü yer alır.

## Türkçe sürümü güncel tutma

Portekizce dosyalar esas alınır. Her çeviri **özgün dosyanın yanında** yer alır ve dosya uzantısından önce dil kodu gelir (İngilizce için `.en`, Türkçe için `.tr`) ([babelquarto](https://docs.ropensci.org/babelquarto/) örneğindeki gibi):

| Özgün dosya | Türkçe |
|---|---|
| `course-info/setup.md` | `course-info/setup.tr.md` |
| `fundamentals_gis_rs/week3/dem.ipynb` | `fundamentals_gis_rs/week3/dem.tr.ipynb` |
| `capstone_projects/projects.yml` | `capstone_projects/projects.tr.yml` |
| `course-info/data/provedores.json` | `course-info/data/provedores.tr.json` |

Katkı verirken Türkçe sürümü güncellemek isteğe bağlıdır. Sürümü proje sorumluları güncel tutar. Yardım etmek isterseniz:

- İlgili `.tr` dosyasını düzenleyin. `.tr` dosyası olmayan sayfalar Türkçe sitede Portekizce görünür.
- `.tr.ipynb` notebook’ları iki biçimde kaydedilebilir. **Çıktısız** kaydedilen bir kod hücresi, site oluşturulurken Portekizce notebook’ta aynı kimliği taşıyan hücrenin çıktılarını alır. Türkiye verisi kullanan veya çıktısı Türkçe olan notebook’lar ise **kendi çıktılarıyla** kaydedilir.
- Türkçe üst gezinme çubuğunun, kenar çubuğunun ve altbilginin etiketleri `_quarto.yml` dosyasının sonundaki `babelquarto:` bloğunda yer alır.
- `uv run python scripts/babel.py status` çevirisi olmayan veya çeviriden sonra değişen sayfaları listeler. `uv run python scripts/babel.py preview tr` düzenleme yaparken Türkçe siteyi önizlemenizi sağlar.

::: {.callout-note appearance="simple"}

## Sorunuz mu var?

Sorunu kendi başınıza çözmeye çok zaman harcamadan önce bootcamp kanalında sorun.
:::
