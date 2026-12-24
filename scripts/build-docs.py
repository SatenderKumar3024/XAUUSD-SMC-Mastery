#!/usr/bin/env python3
"""Write every page that is generated from 03-curriculum/curriculum.json.

Do not edit the generated files by hand: change curriculum.json, then run this script.
"""
import csv, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; C = ROOT / '03-curriculum'
D = json.loads((C / 'curriculum.json').read_text(encoding='utf-8')); T = {t['id']: t for t in D['topics']}; M = {m['id']: m for m in D['modules']}; S = D['sources']
EV = {'A': 'Established knowledge', 'B': 'Practitioner framework', 'C': 'Unverified hypothesis', 'Preliminary': 'Preliminary evidence, not peer-reviewed'}
NOTE = '<!-- Generated from curriculum.json by scripts/build-docs.py. Do not edit by hand. -->\n'
ul = lambda xs: '\n'.join(f'- {x}' for x in xs)
def link(n, up='../'): t = T[n]; return f"[{n:02d} {t['title']}]({up}{t['file']})"
def write(p, s): p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s.rstrip()+'\n', encoding='utf-8')
used_by = {n: [t['id'] for t in D['topics'] if n in t['prerequisites']] for n in T}


def topic(t):
    n = t['id']; m = M[t['module']]; p = t['plain']; pre = ' · '.join(link(x) for x in t['prerequisites']) if n != 30 else 'All earlier topics, 01 to 29'
    nxt = [x for x in used_by[n] if x != 30][:6]
    nav = ' | '.join(([f'← {link(n-1)}'] if n > 1 else []) + [f'[Day {t["day"]}](README.md)'] + ([f'{link(n+1)} →'] if n < 30 else []))
    return f"""{NOTE}# {n:02d} · {t['title']}

> **{p['question']}** {p['answer']}

| Topic | Module | Level | Timeframes |
|---|---|---|---|
| {n:02d} of 30 | Day {t['day']}: {m['title']} | {t['difficulty']} | {t['timeframes']} |

![{t['title']}: conceptual diagram](../../06-visual-knowledge/svg/topic-{n:02d}.svg)

## Learning objective

{t['objective']}

## Learn these first

{pre or 'Nothing. Start here.'}

## Words to know

| Word | Plain meaning |
|---|---|
""" + '\n'.join(f'| **{a}** | {b} |' for a, b in p['words']) + f"""

## Subtopics

| # | Subtopic | What it means |
|---:|---|---|
""" + '\n'.join(f"| {n}.{i} | {s['name']} | {s['meaning']} |" for i, s in enumerate(t['subtopics'], 1)) + f"""

## How it works

{t['mechanism']}

## Why it matters for XAUUSD

{t['xauusd_application']}

## What to look for on the chart

{ul(t['identification'])}

## Rules to apply

These are starting rules for practice, not optimised settings.

{chr(10).join(f'{i}. {x}' for i, x in enumerate(t['rules'], 1))}

| Supports it | Cancels it |
|---|---|
| {t['validation']} | {t['invalidation']} |

## Practice

{t['assignment']}

## Common mistake

{p['watch_out']}

## Limits

{t['limitations']}

## Evidence, claim by claim

| Claim | Grade |
|---|---|
""" + '\n'.join(f"| {c['text']} | **{c['evidence']}** · {EV[c['evidence']]} |" for c in t['claims']) + f"""

## Checkpoint

- [ ] {t['checkpoint']}
- [ ] I can explain this topic in my own words.

## Sources

{ul(f"[{S[k]['author']}: {S[k]['title']}]({S[k]['url']})" for k in t['sources'])}

## Related topics

{ul(link(x) for x in nxt) if nxt else ul([link(n-1)] if n > 1 else [link(2)])}

## Revision history

| Version | Date | Change |
|---|---|---|
| {t['revision']['version']} | {t['revision']['date']} | {t['revision']['note']} |{'' if t['revision']['version'] == '0.9.0' else chr(10)+'| 0.9.0 | 2026-12-24 | First version |'}

---

{nav}
"""


def day(m):
    ts = [t for t in D['topics'] if t['module'] == m['id']]
    return f"""{NOTE}# Day {m['day']}: {m['title']}

Atlas page {m['day']+2:02d}, *{m['book_title']}*.

| Topic | The question it answers | Level |
|---|---|---|
""" + '\n'.join(f"| [{t['id']:02d} {t['title']}]({Path(t['file']).name}) | {t['plain']['question']} | {t['difficulty']} |" for t in ts) + f"""

## Six-hour plan

| Time | What to do |
|---|---|
| 0:00–2:30 | Read the five topics, 30 minutes each |
| 2:30–4:30 | Do the day’s assignment |
| 4:30–5:15 | Do the short practice task in each topic |
| 5:15–5:45 | Knowledge check, without notes |
| 5:45–6:00 | Write one thing you still do not understand |

Take longer if you need to. Moving on before a topic is clear costs more time later.

## Assignment

{m['assignment']}

## Knowledge check

Answer aloud or in writing, then compare with the topic page.

""" + '\n'.join(f"{i}. {t['plain']['question']}" for i, t in enumerate(ts, 1)) + '\n' + '\n'.join(f"{i}. Explain **{t['plain']['words'][1][0]}** and name one thing it does not prove." for i, t in enumerate(ts, 6)) + f"""

## Finish the day

""" + '\n'.join(f"- [ ] Topic {t['id']:02d}: {t['checkpoint']}" for t in ts) + '\n- [ ] Assignment saved\n'


def main():
    for t in D['topics']: write(C / t['file'], topic(t))
    for m in D['modules']: write(C / m['folder'] / 'README.md', day(m))
    write(C / 'master-topic-index.md', NOTE+'# Master topic index\n\n| # | Topic | Day | Level | Needs | Subtopics |\n|---:|---|---:|---|---|---:|\n' + '\n'.join(f"| {t['id']:02d} | [{t['title']}]({t['file']}) | {t['day']} | {t['difficulty']} | {('01–29' if t['id'] == 30 else ', '.join(f'{x:02d}' for x in t['prerequisites'])) or 'None'} | {len(t['subtopics'])} |" for t in D['topics']) + f"\n\nTotal subtopics: {sum(len(t['subtopics']) for t in D['topics'])}, each owned by one topic.")
    mm = (ROOT / '06-visual-knowledge/mermaid/prerequisite-map.mmd').read_text(encoding='utf-8')
    write(C / 'prerequisite-map.md', NOTE+'# Prerequisite map\n\nArrows show the closest prerequisites only. The [topic index](master-topic-index.md) lists them all.\n\n```mermaid\n'+mm+'```\n')
    write(C / 'README.md', NOTE+f"""# Curriculum

30 topics over six theory days. `curriculum.json` is the single source: the topic pages, books, diagrams, dashboard and progress lists are all built from it.

| Day | Module | Topics |
|---:|---|---|
""" + '\n'.join(f"| {m['day']} | [{m['title']}]({m['folder']}/README.md) | {m['id']*5-4:02d}–{m['id']*5:02d} |" for m in D['modules']) + """

- [Master topic index](master-topic-index.md)
- [Prerequisite map](prerequisite-map.md)
- [Practice days 7 to 10](../04-practical-training/README.md)

## Change a topic

1. Edit the topic in `curriculum.json`.
2. Run `python scripts/build-visuals.py`, `python scripts/build-docs.py` and `python scripts/build-book.py`.
3. Run `python scripts/validate-curriculum.py`.
4. Record the change in the [changelog](../CHANGELOG.md).
""")
    cited = {k: [t['id'] for t in D['topics'] if k in t['sources']] for k in S}
    write(ROOT / '01-research/verified-sources.md', NOTE+f"""# Verified sources

{len(S)} sources, last checked {D['updated']}. “Checked” means the page or its search record was opened and matched to the note. It does not mean every paper was read in full.

| Key | Source | Type | Strength | What it supports | Topics |
|---|---|---|---|---|---|
""" + '\n'.join(f"| {k} | [{v['author']}: {v['title']}]({v['url']}) | {v['type']} | {v['strength']} | {v['note']} | {', '.join(f'{x:02d}' for x in cited[k]) or 'Research notes'} |" for k, v in S.items()) + """

**Strength:** A = official, regulatory or academic source. B = practitioner teaching; it defines terms and proves nothing. Preliminary = a working paper or public code test that has not been peer-reviewed.
""")
    with open(ROOT / '01-research/evidence-register.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['claim_id', 'topic_id', 'topic', 'claim', 'evidence_grade', 'topic_source_keys', 'last_reviewed'])
        for t in D['topics']:
            for i, c in enumerate(t['claims'], 1): w.writerow([f"T{t['id']:02d}-{i}", t['id'], t['title'], c['text'], c['evidence'], ' '.join(t['sources']), t['revision']['date']])
    P = ROOT / '09-learning-progress'
    write(P / 'daily-checklists.md', NOTE+'# Daily checklists\n\nTick a box by editing this file and changing `[ ]` to `[x]`.\n' + ''.join(f"\n## Day {m['day']}: {m['title']}\n\n" + '\n'.join(f"- [ ] {t['id']:02d} [{t['title']}](../03-curriculum/{t['file']})" for t in D['topics'] if t['module'] == m['id']) + f"\n- [ ] Assignment: {m['assignment']}\n" for m in D['modules']) + ''.join(f"\n## Day {d['day']}: {d['title']}\n\n- [ ] [{d['subtitle']}](../04-practical-training/{d['folder']}/README.md)\n" for d in D['practical_days']))
    write(P / 'competency-matrix.md', NOTE+'# Competency matrix\n\nLevels: 0 = not started, 1 = can define it, 2 = can find it on a chart, 3 = can apply the rule without help, 4 = passed the checkpoint.\n\n| Topic | Checkpoint | Level (0–4) | Date |\n|---|---|---:|---|\n' + '\n'.join(f"| [{t['id']:02d} {t['title']}](../03-curriculum/{t['file']}) | {t['checkpoint']} | 0 | |" for t in D['topics']))
    pj = P / 'progress.json'
    old = json.loads(pj.read_text(encoding='utf-8')) if pj.exists() else {}
    done = {x['id']: x for x in old.get('topics', [])}; dd = {x['day']: x for x in old.get('practical_days', [])}
    pj.write_text(json.dumps(dict(schema=1, note='Progress committed to GitHub. The dashboard keeps its own copy in your browser until you export it.', updated=old.get('updated'), topics=[done.get(t['id'], dict(id=t['id'], status='not_started', completed_on=None)) for t in D['topics']], practical_days=[dd.get(d['day'], dict(day=d['day'], status='not_started', completed_on=None)) for d in D['practical_days']]), indent=1)+'\n', encoding='utf-8')
    idx = json.loads((ROOT / '06-visual-knowledge/asset-index.json').read_text(encoding='utf-8'))
    write(ROOT / '06-visual-knowledge/README.md', NOTE+f"""# Visual knowledge library

{len(idx['assets'])} editable SVG files and {len(idx['mermaid'])} Mermaid diagrams. All chart drawings are conceptual; none shows real prices. [`asset-index.json`](asset-index.json) holds the alt text, topic, source and version of each one.

Rebuild with `python scripts/build-visuals.py`.

Browse by type: [mind maps](mind-maps/README.md) · [trees](tree-diagrams/README.md) · [market schematics](market-schematics/README.md) · [system architectures](system-architectures/README.md) · [decision trees](decision-trees/README.md) · [timelines](timelines/README.md)

| Diagram | Kind | Topic |
|---|---|---|
""" + '\n'.join(f"| [{a['title']}]({a['file']}) | {a['kind']} | {'' if not a['topic'] else link(a['topic'], '../03-curriculum/')} |" for a in idx['assets']) + '\n\n## Mermaid sources\n\n' + ul(f"[{x.split('/')[1]}]({x})" for x in idx['mermaid']))
    GAL = {'mind-maps': ('Mind maps', {'mind map'}), 'tree-diagrams': ('Tree diagrams', {'tree', 'hierarchy', 'framework', 'ladder'}), 'market-schematics': ('Market schematics', {'schematic', 'comparison', 'matrix', 'relationship map'}), 'system-architectures': ('System architectures', {'architecture', 'pipeline', 'workflow', 'feedback loop'}), 'decision-trees': ('Decision trees', {'decision tree'}), 'timelines': ('Timelines', {'timeline'})}
    for folder, (name, kinds) in GAL.items():
        write(ROOT / '06-visual-knowledge' / folder / 'README.md', NOTE+f'# {name}\n\nAll drawings are conceptual. [Full library](../README.md)\n' + ''.join(f"\n## {a['title']}\n\n![{a['alt']}](../{a['file']})\n" + (f"\nLesson: {link(a['topic'], '../../03-curriculum/')}\n" if a['topic'] else '') for a in idx['assets'] if a['kind'] in kinds))
    grades = [c['evidence'] for t in D['topics'] for c in t['claims']]
    data = dict(research=dict(sources=len(S), checked=max(v['checked'] for v in S.values()), claims={g: grades.count(g) for g in 'ABC'}), book=dict(edition='First Edition', version=D['version']), version=D['version'], updated=D['updated'], modules=[dict(day=m['day'], title=m['title'], color=m['color'], folder=m['folder'], assignment=m['assignment']) for m in D['modules']], practical=D['practical_days'], topics=[dict(id=t['id'], day=t['day'], title=t['title'], q=t['plain']['question'], a=t['plain']['answer'], file=t['file'], level=t['difficulty'], pre=t['prerequisites'], subs=[s['name'] for s in t['subtopics']], task=t['assignment'], goal=t['objective'], check=t['checkpoint'], claims={g: sum(c['evidence'] == g for c in t['claims']) for g in 'ABC'}) for t in D['topics']])
    write(ROOT / '10-dashboard/data.js', '// Generated by scripts/build-docs.py. Do not edit by hand.\nwindow.CURRICULUM = '+json.dumps(data, ensure_ascii=False, separators=(',', ':'))+';')
    print('Wrote 30 topics, 6 days, indexes, sources, progress lists and dashboard data')


if __name__ == '__main__': main()
