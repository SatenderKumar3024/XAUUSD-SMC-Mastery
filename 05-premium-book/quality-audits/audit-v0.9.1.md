# Quality audit: version 0.9.1

24 December 2026. Version 0.9.0 also passed both GitHub workflows. This page covers the update.

## Checked

| Area | Check | Result |
|---|---|---|
| Curriculum | 30 topics, six modules, four practice days, 303 unique subtopics, valid order | Pass |
| Links | All local links and a secret scan | Pass |
| Atlas | Ten A4 pages, embedded fonts, all headings, topics and subtopics present, no banned wording | Pass |
| Plain edition | 36 A4 pages, every topic question present | Pass |
| Layout | Text overlap and page-edge test in both books | No warnings |
| Atlas pages | All ten pages viewed on the contact sheet; full-size page review was done for 0.9.0 | No clipping seen |
| Diagrams | 41 SVG files rebuilt, six viewed; Mermaid rendering was tested for 0.9.0 | Pass |
| Dashboard | Tick, reload, export, reset, import, bad file, phone width | Pass in Chromium |
| Validators | Four deliberate errors were introduced (tested for 0.9.0) | All caught |
| Rebuild | Lessons and diagrams built twice (tested for 0.9.0) | Identical |
| Calculations | Sizing answers and India times recalculated (for 0.9.0); US release time confirmed with BLS | Pass |

## Found and fixed

- Several items named in the brief had no subtopic of their own. They now do.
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
