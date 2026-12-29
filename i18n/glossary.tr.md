# EN → TR glossary

Fixed terminology for the Turkish edition (the `*.tr.*` files next to each original).
Keep it consistent; add new terms here when you translate a lesson. The Portuguese
equivalents are in [glossary.md](glossary.md).

## Course / navigation

| English | Türkçe |
|---|---|
| Course | Kurs |
| General Information | Genel Bilgiler |
| Readings | Okumalar |
| CLI Utilities | Komut Satırı Araçları |
| How to Contribute | Nasıl Katkı Verilir |
| Guest Sessions / Guests | Konuk Oturumları / Konuklar |
| Geospatial (Data) Providers | Mekânsal Veri Sağlayıcıları |
| Capstone Projects / final project | Bitirme Projeleri / bitirme projesi |
| student(s) | öğrenci(ler) |
| session, class | oturum, ders |
| Week N | N. Hafta |
| repository | GitHub deposu (first use on a page), then depo |
| notebook (Jupyter) | notebook |
| Under construction | Yapım aşamasında |
| Space Tech Bootcamp, Future Tech Leaders | keep in English |

## Geospatial

| English | Türkçe |
|---|---|
| geospatial | mekânsal |
| Remote Sensing (RS) | Uzaktan Algılama (UA) |
| GIS | CBS (first use: Coğrafi Bilgi Sistemleri, CBS) |
| Geospatial ecosystem | Mekânsal teknoloji ekosistemi |
| Coordinate Reference System (CRS) | Koordinat Referans Sistemi (KRS; `crs` in code stays) |
| geographic / projected CRS | coğrafi / projeksiyonlu KRS |
| (map) projection | (harita) projeksiyon(u) |
| conversion / transformation (coordinates) | çevrim (conversion) / datum dönüşümü (transformation) |
| equal-area / conformal / equidistant | alan koruyan / açı koruyan / uzunluk koruyan |
| distortion | bozulma |
| Universal Transverse Mercator (UTM) | keep in English |
| gravity field | gravite alanı |
| geoid / ellipsoid / datum | geoit / elipsoit / datum |
| latitude / longitude | enlem / boylam |
| central meridian / zone | orta meridyen / dilim |
| vector data / raster data | vektör veri / raster veri |
| feature (GIS) | detay (öznitelikli mekânsal nesne) |
| attribute | öznitelik |
| layer | katman |
| (municipal) boundaries | (belediye) sınırları |
| census tract | sayım bölgesi |
| buffer | tampon bölge (buffer) |
| overlay / clip / dissolve | çakıştırma / kesme (clip) / birleştirme (dissolve) |
| spatial join | mekânsal birleştirme (spatial join) |
| nearest neighbor | en yakın komşu |
| Digital Elevation Model (DEM) | Sayısal Yükseklik Modeli (SYM; `dem` in code stays) |
| slope / aspect / hillshade | eğim / bakı / gölgelendirme (hillshade) |
| watershed, catchment | havza |
| flow direction / flow accumulation | akış yönü / akış birikimi |
| (spectral) band | (spektral) bant |
| spatial / temporal / spectral / radiometric resolution | mekânsal / zamansal / spektral / radyometrik çözünürlük |
| scene / satellite image | sahne / uydu görüntüsü |
| surface reflectance | yüzey yansıtımı |
| cloud mask | bulut maskesi |
| data cube | veri küpü |
| time series | zaman serisi |
| land use and land cover (LULC) | arazi kullanımı ve arazi örtüsü (LULC) |
| wildfires / fires | orman yangınları / yangınlar |
| burned area | yanmış alan |
| deforestation | ormansızlaşma |
| (urban) heat islands | (kentsel) ısı adaları |
| Earth observation | Yer gözlemi |
| Brazilian Space Agency (AEB) | Brezilya Uzay Ajansı (AEB) |
| IBGE, INPE, ANA, MapBiomas… | keep acronyms/names |

## Machine Learning / Deep Learning

| English | Türkçe |
|---|---|
| machine learning (ML) | makine öğrenmesi (ML) |
| (un)supervised learning | denetimli / denetimsiz öğrenme |
| deep learning (DL) | derin öğrenme (DL) |
| neural network | sinir ağı |
| hidden layer | gizli katman |
| neuron | nöron |
| weight / bias (parameter) | ağırlık / bias |
| activation function | aktivasyon fonksiyonu |
| loss function | kayıp fonksiyonu |
| gradient descent | gradyan inişi |
| backpropagation | geri yayılım |
| forward pass / backward pass | ileri geçiş / geri geçiş |
| learning rate | öğrenme oranı |
| optimizer | optimize edici (optimizer) |
| epoch / batch | epoch / batch |
| training / validation / test set | eğitim / doğrulama / test kümesi |
| overfitting / underfitting | aşırı öğrenme / yetersiz öğrenme |
| label | etiket |
| attention / self-attention | dikkat (attention) / öz-dikkat (self-attention) |
| embedding | gömme (embedding) |
| foundation models | temel modeller (foundation models) |
| computer vision | bilgisayarlı görü |
| convolution / kernel / stride / padding / pooling | konvolüsyon / kernel / stride / padding / pooling |
| tensor | tensör |
| clustering / cluster | kümeleme / küme |
| dimensionality reduction | boyut indirgeme |
| predictor (feature) / target | öznitelik (feature) / hedef değişken |
| accuracy / precision / recall | doğruluk / kesinlik (precision) / duyarlılık (recall) |
| confusion matrix | karışıklık matrisi |
| random forest | rastgele orman (random forest) |
| fine-tuning / transfer learning | ince ayar (fine-tuning) / transfer öğrenme |
| beach water quality (bathing suitability) | plaj suyu kalitesi (yüzmeye uygunluk) |
| spectral index | spektral indeks ("indis" only for array elements) |

## Style

- Address the reader with a friendly "siz" ("inceleyin", "göreceksiniz"); keep the informal
  tone of the original. Adapt jokes instead of translating them word by word.
- Write natural Turkish, not translated English: short sentences, active verbs, Turkish word order.
- For a term with an English word in parentheses above, write both at first use in a page, then
  only the Turkish one.
- The course was given in Brazil: Brazilian places, data and institutions stay as they are.
- Keep code identifiers, file names, URLs and function names unchanged, even if Portuguese
  (e.g. `rede4`, `dl0_introducao_pytorch.ipynb`); translate comments and printed/plot text.
- Links to external resources stay, optionally marked "(Portekizce)" or "(İngilizce)".
- Decimals keep the point (0.5), so text matches the code outputs. Thousands have no comma, which
  Turkish readers take for a decimal: 2048, 10 000. The percent sign goes first: %60.
- Dates are day first: 23.10.2018 or 25 Ocak 2019.
