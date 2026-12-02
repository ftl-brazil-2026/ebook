---
title: "How to Contribute"
---

This ebook grows with contributions from students. For now there are two direct ways to contribute, but the repository is meant to be a collective effort in many ways, so other options will appear throughout the bootcamp.

Before editing anything, create your own branch! See step 3 on the [Setup](setup.md) page. This avoids conflicts with future updates to the repository.

## Contributing to Awesome Geospatial

The [Awesome Geospatial](../awesome-geospatial/index.md) page is a list of tools organized by platform (QGIS, Google Earth Engine, Machine Learning, AI, Databases, Cloud Computing).

To add a tool, edit [`awesome-geospatial/index.md`](../awesome-geospatial/index.md) and add an item to the list, under the matching platform's section:

```markdown
- [**Name**](https://link.com) — short description of what it is / what it is for.
```

If you are not sure the link or description is correct/up to date, add `⚠️ *verificar*` ("to check") at the end of the line, so someone else knows to check it before relying on it. Without that mark, the item is considered reliable.

If the platform you want doesn't have a section yet, create a new `## Platform Name` at the end of the file.

## Contributing to the providers diagram (bubble chart)

The bubble diagram on [Geospatial Data Providers](provedores.qmd), which links topics of interest to geospatial data providers, is generated from a single file: [`course-info/data/provedores.json`](data/provedores.json). Editing that file is enough to update the chart.

To add a provider to an existing topic, add a new object to the `provedores` list of the matching category:

```json
{
  "nome": "Provider name",
  "escopo": "BR",
  "url": "https://example.gov.br/",
  "dado": "One short sentence: which data, for what use"
}
```

`escopo` (scope) is always `"BR"` or `"GLOBAL"`. To create a whole new topic, add an object to the `categorias` list (the root level of the JSON) with `nome` (name), `votos` (votes; you can use `0` if it didn't come from the original survey) and its own list of `provedores`.

Before committing, check that the JSON is still valid:

``` bash
python3 -m json.tool course-info/data/provedores.json > /dev/null
```

No error printed = valid JSON.

## Adding your Capstone Project

All final projects are listed in a single file: [`capstone_projects/projects.yml`](../capstone_projects/index.qmd). Each item becomes a card on the [Capstone Projects](../capstone_projects/index.qmd) page; you don't need to edit anything else.

Add an item at the end of the file:

```yaml
- title: "Project Name"
  author: "Your Name"
  description: "One or two sentences: which problem, which data, which result."
  categories: [Sensoriamento Remoto, Machine Learning]
  site: "https://your-username.github.io/your-project/"   # optional, if the project has a public page
  repo: "https://github.com/your-username/your-project"   # optional
  # image: images/project-name.png                       # optional: screenshot for the card
```

In `categories`, use only the names from the list at the top of `projects.yml`, written exactly as they appear: first 1–2 **topics** (e.g. `Ilhas de Calor`, `Riscos e Desastres`), then 1–3 **techniques** (e.g. `Sensoriamento Remoto`, `Machine Learning`, `WebGIS`). That keeps the page's category filter organized.

Provide at least `site` or `repo`. With `site`, the card shows a live preview of your page; without `site`, it shows a block with the repository link. If your site is heavy (large maps, lots of data loading live), save a screenshot of its home page in `capstone_projects/images/` and use the `image` field; the card will show the image instead of the preview.

## Keeping the English edition in sync

The Portuguese files are the source of truth. Each translation sits **next to its original**, with `.en` before the extension (as in [babelquarto](https://docs.ropensci.org/babelquarto/)):

| Original | English |
|---|---|
| `course-info/setup.md` | `course-info/setup.en.md` |
| `fundamentals_gis_rs/week3/dem.ipynb` | `fundamentals_gis_rs/week3/dem.en.ipynb` |
| `capstone_projects/projects.yml` | `capstone_projects/projects.en.yml` |
| `course-info/data/provedores.json` | `course-info/data/provedores.en.json` |

Updating the English edition is optional when you contribute: the maintainers keep it in sync. If you want to help:

- Edit the matching `.en` file. A page without an `.en` file is shown in Portuguese on the English site.
- The `.en.ipynb` notebooks are saved **without outputs**: when the site is built, each code cell gets the outputs of the cell with the same id in the Portuguese notebook.
- The English navbar, sidebar and footer labels are in the `babelquarto:` block at the end of `_quarto.yml`.
- `uv run python scripts/babel.py status` lists pages with no translation and pages that changed after they were translated; `uv run python scripts/babel.py preview en` previews the English site while you edit.

::: {.callout-note appearance="simple"}

## Questions?

Ask in the bootcamp channel before spending a lot of time trying to solve it on your own.
:::
