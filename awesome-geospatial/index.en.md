---
title: "Awesome Brasil Geospatial Ecosystem"
---

A curated list of tools, data and libraries from the geospatial ecosystem, organized by category. It grows little by little throughout the bootcamp, and any student can contribute.

::: {.callout-note appearance="simple"}

## Format of each item

``` markdown
- [**Name**](https://link.com) — short description of what it is / what it is for.
```

Only add `⚠️ *verificar*` ("to check") at the end of the line if the link or description still needs to be checked by someone. Without the mark, the item is considered reliable. Full step-by-step guide in [How to Contribute](../course-info/how-to-contribute.md).
:::

## Brazilian Geospatial Data

### Census / Demographics / Socioeconomics

- [**GeoBR**](https://github.com/ipeaGIT/geobr) — official spatial data for Brazil (municipal/state boundaries, census tracts, biomes, etc.), available in R and Python.
- [**ipeaData**](https://www.ipeadata.gov.br/) — historical macroeconomic, financial and regional time series from Ipeadata.
- **Atlas do Estado Brasileiro** — institutional and territorial indicators of the Brazilian state. ⚠️ *link to check*

### Health / Epidemiology

- [**DataSUS**](https://github.com/rfsaldanha/microdatasus) — compiled and pre-processed data from SUS (Brazil's public health system).
- [**Sistema de Informação em Saúde no Brasil**](https://rfsaldanha.github.io/sis/) — a book presenting Brazil's main health information systems (in Portuguese). **R**

### Hydrology / Climate

- [**ANA / HidroWeb**](https://www.snirh.gov.br/hidroweb/) — historical streamflow and rainfall series from the National Water Agency.
- [**CPTEC / INPE**](https://www.cptec.inpe.br/) — numerical weather prediction and regionalized climate projections.

### Land Use and Land Cover / Remote Sensing

- [**MapBiomas**](https://brasil.mapbiomas.org/) — annual land use and land cover maps of Brazil produced from satellite imagery, with historical series and several environmental monitoring products.

## QGIS Plugins

- [**NetFlora**](https://plugins.qgis.org/plugins/Netflora/) — plugin for forest inventory with drones, geotechnologies and artificial intelligence.
- [**QuickMapServices**](https://github.com/nextgis/quickmapservices) — adds dozens of ready-made basemaps (Google, Bing, OSM, etc.) directly in QGIS.

## Google Earth Engine (GEE)

- [**geemap**](https://geemap.org/) — Python library for interactive visualization and analysis with Google Earth Engine.
- [**Awesome Google Earth Engine**](https://github.com/gee-community/awesome-google-earth-engine) — curated list of tutorials, datasets and resources for GEE.

## AI

- [**Hugging Face Hub**](https://huggingface.co/) — ready-to-use AI models, datasets and demos, including geospatial computer vision.
- [**Kaggle**](https://kaggle.com) — datasets, examples and 10 hours of "free" GPU time per week to train models.
- [**Lightning**](https://lightning.ai/clusters) — clusters and GPU quota to train models.

## Databases

- [**PostGIS**](https://postgis.net/) — spatial extension for PostgreSQL, the de facto standard for geospatial databases.
- [**DuckDB (spatial extension)**](https://duckdb.org/docs/extensions/spatial) — local analytical database with geometry support and direct reading of GeoParquet/Shapefile.

## Cloud Computing

- [**Zarr**](https://zarr.dev/) — chunked multidimensional array format, widely used for climate/satellite data cubes.
- [**COG (Cloud Optimized GeoTIFF)**](https://www.cogeo.org/) — GeoTIFF organized for efficient partial reads directly from the cloud.
- [**GeoParquet**](https://geoparquet.org/) — columnar (Parquet) format for vector data, optimized for analysis at scale.
- [**STAC (SpatioTemporal Asset Catalog)**](https://stacspec.org/) — open specification for cataloging geospatial data in the cloud; the basis of Planetary Computer, the Earth Engine Catalog and Brazil Data Cube.

## R libraries

- [**terra**](https://rspatial.github.io/terra/) — raster and vector data handling in R.
- [**sf**](https://r-spatial.github.io/sf/) — "simple features" package for vector data in R.
- [**ggplot2**](https://ggplot2.tidyverse.org/) — static charts and maps, including `geom_sf` for spatial data.
- [**stars**](https://r-spatial.github.io/stars/) — spatiotemporal arrays (multiband rasters, data cubes) in R.
- [**SITS**](https://github.com/e-sensing/sits) — Brazilian package for satellite image time series analysis.

## Python Libraries

### Geospatial Data

- [**Rasterio**](https://rasterio.readthedocs.io/) — Python library for reading, writing and processing geospatial raster data, such as satellite images and terrain models.

### Machine Learning

- [**scikit-learn**](https://scikit-learn.org/) — "traditional" machine learning in Python: regression, clustering, classification.

### Computer Vision

- [**OpenCV**](https://opencv.org/) — image manipulation and processing.
- [**scikit-image**](https://scikit-image.org/) — scientific image processing, integrated with the NumPy/SciPy ecosystem.

### Deep Learning

- [**PyTorch**](https://pytorch.org/) — the most widely used deep learning framework in research.
- [**transformers**](https://huggingface.co/docs/transformers) — Hugging Face library that makes it easy to integrate pre-trained models (including vision).
- [**torchgeo**](https://torchgeo.readthedocs.io/) — library for deep learning with geospatial data on top of PyTorch (datasets, samplers, ready-made models).

## References

Reference awesome-pages:

- [**Awesome Geospatial**](https://github.com/sacridini/Awesome-Geospatial) — an extensive list of geospatial libraries, data and tools (not Brazil-specific).
- **Awesome-Index** — ⚠️ *to complete* (name noted, no link yet)
