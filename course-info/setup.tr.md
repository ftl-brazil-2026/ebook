---
title: "Standart kurulum"
---

Bootcamp’i keşfetmeye başlamadan önce bu kılavuzu uygulayın. Python ortamını doğru şekilde kurmayı ve sonuçları kendi bilgisayarınızda yeniden elde etmeyi öğreneceksiniz.

## 1. Ön koşullar

- **Git** — <https://git-scm.com/downloads>
- **uv** (Python paket ve sürüm yöneticisi) — <https://docs.astral.sh/uv/getting-started/installation/>
- **VS Code** (önerilen editör, Python + Jupyter eklentileriyle) — <https://code.visualstudio.com/download>
- **Quarto** — *(isteğe bağlı, notebook’ları çalıştırmanın yanı sıra sitenin de önizlemesini görmek istiyorsanız)* <https://quarto.org/docs/get-started/>
- **PostgreSQL + PostGIS** — *(isteğe bağlı, ancak mekânsal bir veri tabanıyla çalışmaya başladığımızda gerekecek)*

::: {.callout-note appearance="simple"}
Oturumlarımız boyunca kullanacağımız kütüphaneleri yüklemek için `uv sync` komutunu çalıştırmayı unutmayın.
:::

## 2. Depoyu klonlayın

``` bash
git clone https://github.com/emanuel-gf/spacetech-gis-ebook.git
cd spacetech-gis-ebook
```

## 3. Kendi dalınızı oluşturun

Bu depo her hafta güncellenir. Dosyaları doğrudan `main` dalında değiştirirseniz yeni bölümler yayımlandığında bunları çekmekte (`git pull`) zorlanabilirsiniz. Bu yüzden kendi dalınızı oluşturup değişikliklerinizi orada yapmanızı öneririz. Böylece `main` dalı temiz kalır.

``` bash
git checkout -b week0
```

**VEYA**

``` bash
git checkout -b any-name-here
```

Böylece depo her güncellendiğinde `main` dalına geçip `git pull` komutunu çalıştırmanız yeterli olur.

``` bash
git checkout main
git pull
git checkout my-work
git merge main
```

Böylece `main` dalı temiz ve değişikliklerinizden ayrı kalır. İleride sorun yaşamanızı önler.

## 4. Python kütüphanelerini eşitleyin

Önce `uv venv` ile oluşturduğunuz bir uv ortamınız olduğundan ve bu ortamı **etkinleştirdiğinizden** emin olun.

``` bash
uv sync
```

Bu komut `pyproject.toml` / `uv.lock` dosyalarını okur ve derste kullandığımız paketlerin (geopandas, cartopy, plotly vb.) tam olarak aynı sürümlerini içeren yerel bir `.venv` oluşturur.

## 5. Hazırsınız!

Artık notebook’ları çalıştırabilirsiniz. Birini açıp çekirdeği seçin, gerisi kendiliğinden hallolur.


## 6. Web sitesini Quarto ile yeniden oluşturun

Bu bölüm, Quarto’nun özelliklerini biraz daha keşfetmek isteyenler için. Önce belgeleri okuyun. Ardından proje dizinindeyken terminalde şu komutu çalıştırın:

``` bash
uv run quarto preview
```

`quarto preview` sitenin Portekizce sürümünü gösterir. Türkçe sürümün önizlemesini görmek için `uv run python scripts/babel.py preview tr` komutunu çalıştırın. Tüm sürümleri oluşturmak için (Portekizce `_site/`, İngilizce `_site/en/`, Türkçe `_site/tr/` dizininde) `uv run python scripts/babel.py render` komutunu çalıştırın.

::: {.callout-warning appearance="simple"}

## "Jupyter kullanılamıyor" / Quarto çekirdeğinizi bulamıyor

Quarto bazen `uv` aracının `.venv` içinde az önce oluşturduğu Python ortamı yerine sistemdeki Python’u bulur. `quarto check jupyter` komutu Jupyter’ı bulamazsa Quarto’ya sanal ortamın yolunu açıkça belirtin:

``` bash
export QUARTO_PYTHON=$(pwd)/.venv/bin/python
quarto check jupyter
```

:::

::: {.callout-note appearance="simple"}

## Takıldınız mı?

Discord kanalımızda sorun. Sınıf arkadaşlarınızdan biri mutlaka yardımcı olur.
:::
