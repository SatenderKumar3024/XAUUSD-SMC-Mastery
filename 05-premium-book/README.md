# Premium book

| Edition | Pages | Purpose |
|---|---:|---|
| [Visual Knowledge Atlas](editions/XAUUSD_SMC_Visual_Knowledge_Atlas_Satender_Kumar.pdf) | 10 | Daily map: what to study and practise |
| [Plain-English Edition](editions/XAUUSD_SMC_Plain_English_Edition_Satender_Kumar.pdf) | 36 | One simple page per topic. **Start here if the atlas feels confusing.** |

![All ten atlas pages](previews/contact-sheet.png)

## Build

```bash
pip install -r requirements.txt
playwright install chromium
python scripts/build-book.py
```

## Where to edit

| To change | Edit |
|---|---|
| Topic names, subtopics, plain-English text | `03-curriculum/curriculum.json` |
| Core colours | `design-system/tokens.json` |
| Atlas layout | `source/components/atlas_pages.py` |
| Topic diagrams | `source/components/topic_diagrams.py` |
| Plain-English layout | `source/components/companion_pages.py` |

`source/pages/`, `source/index.html`, `source/styles.css` and `companion/index.html` are build output. They open in a browser and can be printed, but the next build replaces them.

Versioned copies of the atlas are kept in `editions/archive/`. Fonts are included under the SIL Open Font License; the licences are in `assets/fonts/`.

See the [design system](design-system/DESIGN.md), [editorial guidelines](editorial-guidelines.md) and [quality audit](quality-audits/audit-v0.9.0.md).
