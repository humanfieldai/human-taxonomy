# Human Taxonomy

**An open, faceted classification of human interest for AI systems.** By [In Situ](https://insitu.media).

Language models organize the world by probability. Search organizes it by popularity. Both treat the unusual mix of interests that makes a person who they are as noise. Human Taxonomy gives a model the structure it is missing: it tells the model what kind of thing someone means before it answers.

- **15 categories · 147 class IDs · 1,470 seed terms**
- One JSON file, about 84 KB, small enough to put in a single LLM prompt
- Data released under **CC BY 4.0**, code under **MIT**

Browse every class ID at **[insitu.media](https://insitu.media/#explorer)**.

---

## Who this repository is for

**Integrators** build Human Taxonomy into apps, agents and pipelines. You want stable files that don't change under you: use [`dist/`](dist/en/).

**Taxonomists** improve the taxonomy itself: new classes, better seeds, clearer definitions. You work with the source of truth in [`data/`](data/) and open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Get the data

| File | Format | Use it for |
|---|---|---|
| [`dist/en/taxonomy.json`](dist/en/taxonomy.json) | Full taxonomy: categories, classes, definitions, seeds | Apps, LLM prompts, classifiers |
| [`dist/en/codes.csv`](dist/en/codes.csv) | One row per class, seeds joined with `\|` | Spreadsheets, pandas, databases |
| [`dist/en/taxonomy.txt`](dist/en/taxonomy.txt) | `class ID<TAB>Category > Name` | Quick lookups, grep |
| [`dist/en/categories.txt`](dist/en/categories.txt) | `id<TAB>Category` | Top-level lists |

```bash
curl -O https://raw.githubusercontent.com/insitu-media/human-taxonomy/main/dist/en/taxonomy.json
```

## Categories

| # | Category | Classes | What it covers |
|---|---|---|---|
| 1 | Place | 6 | Cities, landscapes, architecture, territories, cosmos, civic venues |
| 2 | Social | 6 | Platforms, creators, content creation, shows and podcasts, online communities, memes |
| 3 | Brand | 15 | Companies and brands, by industry |
| 4 | Media | 6 | Books, film and TV, music, visual art, games, folklore |
| 5 | Assets | 6 | Financial, property, commodity, digital, intangible and collectible holdings |
| 6 | Matter | 7 | Raw, organic, chemical, engineered, non-solid and particle matter, and food |
| 7 | Nature | 3 | Animals, plants, fungi and microorganisms as living things |
| 8 | Era | 7 | Design movements, historical periods, deep time, subcultures, life-stage memories |
| 9 | Theory | 7 | Philosophies, law, classification, notation, critical theory, slang, languages |
| 10 | Persona | 17 | Occupations, archetypes and kinds of public figure |
| 11 | Event | 7 | Shows, gatherings, sport, operations, natural and human-caused events, conflicts |
| 12 | Pursuit | 30 | Hobbies, practices and lifestyle habits |
| 13 | Field | 12 | Academic disciplines and economic concepts |
| 14 | Technology | 9 | Software, devices, AI, infrastructure, hardware, platforms, digital assets |
| 15 | Feeling | 9 | Joy, love, awe, nostalgia, sadness, fear, anger, calm, bodily sensation |

## The shape of a class

Each class has a permanent **class ID** (such as `15D`), stored in the `code` field.

```json
{
  "code": "15D",
  "name": "Nostalgia & Longing",
  "definition": "Bittersweet feelings directed at the past or at something absent, such as nostalgia, homesickness and yearning. The periods and memories themselves are in 8F.",
  "seeds": ["nostalgia", "longing", "wistfulness", "homesickness", "saudade", "bittersweet", "sentimentality", "missing someone", "yearning", "poignancy"]
}
```

| Field | Meaning |
|---|---|
| `code` | The class ID: a permanent identifier, such as `12D` |
| `name` | Human-readable label |
| `definition` | What belongs in the class, and often what doesn't |
| `seeds` | Ten example terms. Examples, not an exhaustive list. |

## Quick start

**JavaScript**

```js
import tax from "./taxonomy.json" with { type: "json" };

const byCode = Object.fromEntries(
  tax.categories.flatMap(c => c.codes.map(x => [x.code, x]))
);

byCode["12D"].name; // "Culinary & Beverage"
```

**Python**

```python
import json

tax = json.load(open("taxonomy.json"))
by_code = {x["code"]: x for c in tax["categories"] for x in c["codes"]}

by_code["12D"]["name"]  # "Culinary & Beverage"
```

**Classify with an LLM**

```text
Classify the query using Human Taxonomy v1.
Return up to 3 class IDs, most specific first,
as JSON: [{"code": "...", "why": "..."}]

Class IDs:
{{taxonomy.json}}

Query: "slow fermentation in cold cellars"
```

**Compound discovery: pair two class IDs**

```text
Using Human Taxonomy v1, resolve the concept "mushroom" through the
intersection of 12D Culinary & Beverage and 7C Fungi & Microorganisms.
Return 5 specific subtopics that belong to both classes at once.
```

## Choosing a class ID

Some subjects appear in more than one category. Sports, for example, has a brand class (3E), a persona class (10H), an event class (11D) and a pursuit class (12A). **Classify by the role the thing plays:** a company is a Brand, a person is a Persona, an activity someone does is a Pursuit, a creative work is Media.

**Feelings are a facet, not a topic.** A Feeling class ID (15) is meant to sit beside other class IDs: "gift ideas for my dad’s 70th, he still plays his old records every Sunday" is 11B + 8F + 4C + 15D. Use one when the feeling is part of what the person means.

**Social gets its own category.** Social platforms, creators, internet shows, content creation, online communities and memes all live in 2 Social, even though the same roles exist elsewhere. Classify a YouTuber as 2B, not as a Persona, and TikTok-the-app as 2A (TikTok-the-company is 3K).

## Responsible use

Category 14 classifies feelings that people express or ask about. Use it to understand what someone means, not to profile them. Don't use it to infer a person's emotional state from biometric or behavioral data without their consent, or to target people at emotionally vulnerable moments.

## Stability

- Before 1.0, class IDs were renumbered once (rc.4, when Social became category 2). The full old-to-new map is in [`data/migrations/`](data/migrations/). From 1.0 on, class IDs never change.

- **Class IDs are permanent.** A published class ID is never renumbered, removed or given a different meaning. The build fails if one disappears.
- Retired class IDs move to [`data/reserved.yml`](data/reserved.yml) so their meaning is never reused.
- Releases follow semantic versioning. Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## Repository layout

```
data/
  categories/*.yml   source of truth, one file per category
  reserved.yml       class IDs that must never be assigned
  VERSION            current version
dist/en/             generated files for integrators (don't edit by hand)
scripts/build.py     validates data/ and writes dist/
tests/               checks run on every pull request
docs/                the explorer, served by GitHub Pages
```

## License

Taxonomy data (`data/` and `dist/`) is released under [CC BY 4.0](LICENSE-DATA.md): use, share and adapt it, including commercially, with credit. Code (`scripts/`, `tests/`, `docs/`) is released under the [MIT License](LICENSE).

Suggested credit: *Human Taxonomy by In Situ (insitu.media), CC BY 4.0.*
