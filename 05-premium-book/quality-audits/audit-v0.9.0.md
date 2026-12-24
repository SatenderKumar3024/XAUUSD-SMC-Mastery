# Quality audit: version 0.9.0

24 December 2026. Local checks, before the first run on GitHub.

## Checked

| Area | Check | Result |
|---|---|---|
| Curriculum | 30 topics, six modules, four practice days, 285 unique subtopics, valid order | Pass |
| Links | 733 local links and a secret scan | Pass |
| Atlas | Ten A4 pages, embedded fonts, all headings, topics and subtopics present, no banned wording | Pass |
| Plain edition | 36 A4 pages, every topic question present | Pass |
| Layout | Text overlap and page-edge test in both books | No warnings |
| Atlas pages | Every page looked at; pages 8 and 10 again at full size after the final build | No clipping seen |
| Diagrams | 41 SVG files parse; all Mermaid diagrams render | Pass |
| Dashboard | Tick, reload, export, reset, import, bad file, phone width | Pass in Chromium |
| Validators | Four deliberate errors were introduced | All caught |
| Rebuild | Lessons and diagrams built twice | Identical |
| Calculations | Sizing answers and India times recalculated | Pass |

## Found and fixed

- Lists overflowed their boxes on atlas page 8.
- The New York label was hidden on the session chart.
- Dashboard ticks were not saved.
- Two supplied reports used an old figure for London’s share of trading.

## Not checked

- The dashboard in Safari, Firefox or on a real phone
- A printed copy
- The diagrams’ appearance on GitHub, where fallback fonts are used
- External links, apart from the sources opened during research
- Review by a trading, legal or teaching professional

## Remaining weaknesses

- The atlas is dense. Subtopics print at about 8.6 pt.
- ICT definitions rest on summaries and secondary pages, because the videos were not watched.
- No market data was tested, so no setup has a measured result.
- Topic files are concise lessons, not full textbook chapters.

No overall score is given. A number would suggest an independent rating that did not take place.
