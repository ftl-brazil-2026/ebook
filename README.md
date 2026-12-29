![ftl-logo](assets/logos/Future_Tech_Leaders3-01.png)

# Future Tech Leaders Brasil 2026

Nossa pagina [Ebook page](https://ftl-brazil-2026.github.io/ebook/)


## Space Tech Bootcamp 

This repository host the ebook of the programme, with content and materials following the Remote Sensing and 
Geographic Information Systems curriculum proposed by United Nations Office for Outer Space Affair (UNOOSA) and adapted for the Brazil's reality.

The programme and bootcamp is executed by UNDP and SDG AI lab in partnership with Brazilian Space Agency (AEB) and United Nations.

This e-book is an open-source and crowd contribution dedicated to all our students of FTL Brasil intake 2026, and enthusiasts of the geospatial sector. 

Weekly updates will be added here to improve the quality of the material and align with our online sessions and meetings. 

## What is Future Tech Leaders?

FTL is a joint United Nations initiative by the UNDP Istanbul International Center for Private Sector in Development (ICPSD) and the UN Technology Bank to train young people in emerging technologies and close the digital divide in vulnerable regions. Primarily targets youth and university students, encouraging active participation and tech careers.


## Structure


Our ebook is based on [Quarto](https://quarto.org), where the materials are split into 3 big modules: Fundamentals of GIS and Remote Sensing, Fundamentals of Machine Learning and Deep Learning, and State-of-the-Art. Each module lives in its own top-level folder, with weekly content nested inside where that applies (currently only the GIS/RS module).

```text
ebook/
├── _quarto.yml                site config (sidebar navigation, theme, execute options)
├── index.qmd                  landing page
├── custom.scss                site theme overrides
├── pyproject.toml / uv.lock   Python dependencies (managed with uv)
│
├── assets/
│   └── logos/                 institutional / partner logos shown on the landing page
│
├── course-info/
│   ├── general-info.md
│   ├── reading.md
│   ├── setup.md
│   ├── cli-utils.md
│   ├── how-to-contribute.md
│   ├── provedores.qmd         diagrama de bolhas: temas x provedores de dados
│   └── data/                  provedores.json + o widget da bubble chart (html/css/js)
│
├── fundamentals_gis_rs/        Módulo 1 — Fundamentos em GIS e Sensoriamento Remoto
│   ├── week0/
│   │   ├── index.qmd
│   │   ├── space_tech_ecossystem.ipynb
│   │   └── data/                     xlsx/json/csv usados pelos notebooks da semana
│   ├── week1/
│   │   ├── index.qmd
│   │   ├── week1_introductionGIS.ipynb
│   │   └── images/
│   └── week2/ … week4/         index.md (conteúdo a ser adicionado)
│
├── ml-dl/                      Módulo 2 — Fundamentos em ML e Deep Learning (em construção)
├── state-of-art/               Módulo 3 — Estado da Arte (em construção)
├── guest-sessions/             Sessões de convidados (em construção)
├── awesome-geospatial/         lista de ferramentas do ecossistema, curada pelos alunos
│
└── .github/workflows/publish.yml   render + deploy automático pro GitHub Pages
```

## Getting Started

Please read our [course-info/setup.md](course-info/setup.md) page for a more detailed explanation in how to set up the environment in your own computer

### Local development

```bash
uv sync                # install the exact Python env (geopandas, cartopy, plotly, ...)
uv run quarto preview  # live-reload preview of the full site
```

If Quarto can't find Jupyter (it sometimes picks up a system Python instead of `.venv`), see the troubleshooting note in [course-info/setup.md](course-info/setup.md).

## Translation (PT / EN)

The site is in Portuguese at the root (`/ebook/`), in English under `/ebook/en/` and in Turkish under `/ebook/tr/`, with a PT/EN/TR switcher in the navbar. Quarto has no multilingual mode, so we follow the [babelquarto](https://docs.ropensci.org/babelquarto/) approach, implemented by [Joel Nitta](https://joelnitta.com/), reimplemented with Claude in Python in [scripts/babel.py](scripts/babel.py) for generating the multi-language:

- Each translation sits **next to its original**, with `.en` before the extension: `setup.md` → `setup.en.md`, `dem.ipynb` → `dem.en.ipynb`, `projects.yml` → `projects.en.yml`.
- To build English, the script copies the project to `.babel/en/` (gitignored), where every `x.en.ext` replaces `x.ext`, then renders it to `_site/en/`. A page without an `.en` file shows in Portuguese.
- English and Turkish labels for the navbar, sidebar and footer are in the `babelquarto:` block at the end of `_quarto.yml`.
- Turkish works the same way with `.tr` instead of `.en`: `setup.tr.md`, `.babel/tr/`, `_site/tr/`. Its terminology is in [i18n/glossary.tr.md](i18n/glossary.tr.md).
- `.en.ipynb` notebooks are saved **without outputs**. At build time, each code cell gets the outputs of the cell with the same id in the Portuguese notebook.
- This means that you need to write the document in two languages for a proper rendering

Use the uv scripts for running and generating the website. 

```bash
uv run quarto preview                       # Portuguese site
uv run python scripts/babel.py preview en   # English site, live reload
uv run python scripts/babel.py render       # build all: _site/, _site/en/ and _site/tr/
uv run python scripts/babel.py status       # missing / out-of-date translations
```

### Translating a new page or section

Say you added `fundamentals_gis_rs/week5/index.md` and listed it in the sidebar under `section: "Week 5 — Radar"`:

1. Create `fundamentals_gis_rs/week5/index.en.md` with the English text. Keep the same file names in links (`../week4/xarray.ipynb`, not `xarray.en.ipynb`).
   For a notebook, copy `lesson.ipynb` to `lesson.en.ipynb`, translate the markdown and comments, and clear the outputs.
2. Add the English label in `_quarto.yml` under `babelquarto: translations: en:`

   ```yaml
   "Week 5 — Radar": "Week 5 — Radar Imaging"
   ```

3. Check it with `uv run python scripts/babel.py preview en`.


## Contributions

We have a page dedicated to whom is willing of contributing into our repo. Please read [contributions](course-info/how-to-contribute.md)

Developed by: Emanuel Goulart

![logos](assets/logos/union_logo.png)

## License

© 2026 FTL Brazil 2026 contributors. This repository, including the course text, figures and code, is licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt it for any purpose, including commercially, as long as you give appropriate credit, link to the license, and indicate if changes were made. See [LICENSE](LICENSE) for the full text.

## Reminder for myself

When deploying the translation page from a branch:

The page shows the README because GitHub Pages publishes the branch's files as they are, and translate only holds the Quarto source. The built site isn't stored on any source branch: the publish workflow builds it and pushes the HTML to the gh-pages branch. Pages should serve gh-pages.

To deploy the translate branch:

Point Pages back to gh-pages. In the repo, go to Settings → Pages → Build and deployment. Set Source to "Deploy from a branch", choose gh-pages and / (root), then save.
Run the publish workflow on translate. Go to the Actions tab → Publish site → Run workflow. In the "Use workflow from" dropdown, pick translate, then click Run workflow.
This works because publish.yml already exists on main, which is what makes the Run workflow button appear. The run itself uses the translate copy of the workflow, which builds both PT and EN.
After it finishes (a few minutes), the site is at https://ftl-brazil-2026.github.io/ebook/ and the English version at /ebook/en/.
Watch out: there's only one Pages site per repo. This run overwrites the live site that students are using with the translate version. If you'd rather not touch the live site yet, you have two options:

Merge translate into main once you're happy with it. The workflow then runs automatically on push.
Check it locally first with uv run python scripts/babel.py render and python3 -m http.server -d _site, then open http://localhost:8000.
The next push to main rebuilds the site from main and replaces the translate version. So if you deploy translate now, merge it before anyone pushes to main, or the English site will disappear.

I couldn't check your current Pages settings or start the run from here because the GitHub CLI (gh) isn't installed, so do these steps in the browser. origin/translate already has the workflow changes