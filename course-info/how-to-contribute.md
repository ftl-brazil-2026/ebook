---
title: "Como Contribuir"
---

Esse ebook cresce com contribuição dos alunos. Por enquanto, tem duas formas diretas de contribuir, contudo o repositório visa ser uma contribução coletiva de muitas formas, então diversas outras maneiras aparecerão ao longo do bootcamp.

Antes de editar qualquer coisa, crie sua própria branch! Veja o passo 3 da página de [Setup](setup.md). Isso evita conflito com atualizações futuras do repositório.

## Contribuindo com o Awesome Geospatial

A página [Awesome Geospatial](../awesome-geospatial/index.md) é uma lista de ferramentas organizadas por plataforma (QGIS, Google Earth Engine, Machine Learning, AI, Databases, Cloud Computing).

Para adicionar uma ferramenta, edite [`awesome-geospatial/index.md`](../awesome-geospatial/index.md) e inclua um item na lista, sob a seção da plataforma correspondente:

```markdown
- [**Nome**](https://link.com) — descrição curta do que é / para que serve.
```

Se você não tem certeza que o link ou a descrição estão corretos/atualizados, adicione `⚠️ *verificar*` no fim da linha — assim outra pessoa sabe que precisa conferir antes de confiar no item. Sem essa marcação, o item é considerado confiável.

Se a plataforma que você quer ainda não tem uma seção, crie um novo `## Nome da Plataforma` no fim do arquivo.

## Contribuindo com o diagrama de provedores (bubble chart)

O diagrama de bolhas em [Provedores de Dados Geoespaciais](provedores.qmd) — temas de interesse ligados a provedores de dados geoespaciais — é gerado a partir de um único arquivo: [`course-info/data/provedores.json`](data/provedores.json). Editar esse arquivo é suficiente para atualizar o gráfico (a versão em inglês tem sua própria cópia, veja abaixo).

Para adicionar um provedor a um tema já existente, inclua um novo objeto na lista `provedores` da categoria correspondente:

```json
{
  "nome": "Nome do provedor",
  "escopo": "BR",
  "url": "https://exemplo.gov.br/",
  "dado": "Uma frase curta: qual dado, para qual uso"
}
```

`escopo` é sempre `"BR"` ou `"GLOBAL"`. Para criar um tema novo inteiro, adicione um objeto à lista `categorias` (nível raiz do JSON) com `nome`, `votos` (pode deixar `0` se não veio do questionário original) e sua própria lista de `provedores`.

Antes de commitar, valide que o JSON continua válido:

``` bash
python3 -m json.tool course-info/data/provedores.json > /dev/null
```

Sem erro impresso = JSON válido.

## Adicionando seu Capstone Project

Todos os projetos finais ficam listados em um único arquivo: [`capstone_projects/projects.yml`](../capstone_projects/index.qmd). Cada item vira um card na página [Capstone Projects](../capstone_projects/index.qmd) — não precisa editar mais nada.

Adicione um item no fim do arquivo:

```yaml
- title: "Nome do Projeto"
  author: "Seu Nome"
  description: "Uma ou duas frases: qual problema, quais dados, qual resultado."
  categories: [Sensoriamento Remoto, Machine Learning]
  site: "https://seu-usuario.github.io/seu-projeto/"   # opcional, se o projeto tiver uma página pública
  repo: "https://github.com/seu-usuario/seu-projeto"   # opcional
  # image: images/nome-do-projeto.png                  # opcional: screenshot para o card
```

Em `categories`, use apenas os nomes da lista no topo de `projects.yml`, escritos exatamente como estão: primeiro 1–2 **temas** (ex.: `Ilhas de Calor`, `Riscos e Desastres`), depois 1–3 **técnicas** (ex.: `Sensoriamento Remoto`, `Machine Learning`, `WebGIS`). Assim o filtro de categorias da página continua organizado.

Informe pelo menos `site` ou `repo`. Com `site`, o card mostra uma prévia ao vivo da sua página; sem `site`, mostra um bloco com o link do repositório. Se o seu site for pesado (mapas grandes, muitos dados carregando ao vivo), salve um screenshot da página inicial em `capstone_projects/images/` e use o campo `image` — o card passa a mostrar a imagem em vez da prévia.

## Mantendo a edição em inglês sincronizada

Os arquivos em português são a fonte oficial. Cada tradução fica **ao lado do original**, com `.en` antes da extensão (como no [babelquarto](https://docs.ropensci.org/babelquarto/)):

| Original | Inglês |
|---|---|
| `course-info/setup.md` | `course-info/setup.en.md` |
| `fundamentals_gis_rs/week3/dem.ipynb` | `fundamentals_gis_rs/week3/dem.en.ipynb` |
| `capstone_projects/projects.yml` | `capstone_projects/projects.en.yml` |
| `course-info/data/provedores.json` | `course-info/data/provedores.en.json` |

Atualizar o inglês é opcional quando você contribui, os mantenedores cuidam da sincronização. Se quiser ajudar:

- Edite o arquivo `.en` correspondente. Uma página sem arquivo `.en` aparece em português no site em inglês.
- Os notebooks `.en.ipynb` são salvos **sem outputs**: na hora de gerar o site, cada célula de código recebe os outputs da célula de mesmo id no notebook em português.
- Os textos do menu, da barra lateral e do rodapé em inglês ficam no bloco `babelquarto:` no fim do `_quarto.yml`.
- `uv run python scripts/babel.py status` lista as páginas sem tradução e as que mudaram depois da tradução; `uv run python scripts/babel.py preview en` mostra o site em inglês enquanto você edita.

::: {.callout-note appearance="simple"}

## Dúvida?

Pergunta no canal do bootcamp antes de gastar muito tempo tentando resolver sozinho.
:::
