#!/usr/bin/env python3
"""Check the structure of the curriculum. Exits with 1 if anything is wrong."""
import csv, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; D = json.loads((ROOT/'03-curriculum/curriculum.json').read_text(encoding='utf-8')); T = D['topics']; bad = []
def ok(c, m):
    if not c: bad.append(m)
NEED = 'id day module title title_lines file difficulty prerequisites objective subtopics book_subtopics book_evidence mechanism xauusd_application timeframes identification rules validation invalidation limitations checkpoint claims sources visual_assets assignment plain status revision'.split()
ids = [t['id'] for t in T]
ok(ids == list(range(1, 31)), 'topic IDs must be 1 to 30, in order'); ok(len({t['title'] for t in T}) == 30, 'topic titles must be unique'); ok(len({t['objective'] for t in T}) == 30, 'learning objectives must be unique')
ok(len(D['modules']) == 6, 'there must be six modules'); ok([d['day'] for d in D['practical_days']] == [7, 8, 9, 10], 'practice days must be 7 to 10')
for m in D['modules']: ok(sum(t['day'] == m['day'] for t in T) == 5, f"day {m['day']} must have five topics")
assets = {a['id']: a for a in json.loads((ROOT/'06-visual-knowledge/asset-index.json').read_text(encoding='utf-8'))['assets']}; owner = {}
for t in T:
    n = t['id']
    for k in NEED: ok(k in t and t[k] not in ('', None) and (t[k] != [] or k == 'prerequisites'), f'topic {n}: missing {k}')
    names = [s['name'] for s in t['subtopics']]
    ok(8 <= len(names) <= 15, f'topic {n}: needs 8 to 15 subtopics'); ok(8 <= len(t['book_subtopics']) <= 12, f'topic {n}: needs 8 to 12 book subtopics'); ok(set(t['book_subtopics']) <= set(names), f'topic {n}: unknown book subtopic'); ok(all(s['meaning'].strip() for s in t['subtopics']), f'topic {n}: subtopic without a meaning')
    for s in names: ok(s.lower() not in owner, f'subtopic “{s}” is owned by topics {owner.get(s.lower())} and {n}'); owner[s.lower()] = n
    ok(all(p in ids and p < n for p in t['prerequisites']), f'topic {n}: a prerequisite is unknown or taught later')  # earlier-only also rules out cycles
    ok(all(c['evidence'] in 'ABC' for c in t['claims']), f'topic {n}: bad evidence grade'); ok(all(s in D['sources'] for s in t['sources']), f'topic {n}: unknown source')
    ok(all(a in assets for a in t['visual_assets']), f'topic {n}: unknown diagram'); ok((ROOT/'03-curriculum'/t['file']).is_file(), f'topic {n}: lesson file missing'); ok(len(t['plain']['words']) == 5, f'topic {n}: needs five words to know')
for a in assets.values(): ok((ROOT/'06-visual-knowledge'/a['file']).is_file() and a['alt'], f"diagram {a['id']}: file or alt text missing")
for k, s in D['sources'].items(): ok(s['url'].startswith('https://'), f'source {k}: needs an https link')
p = json.loads((ROOT/'09-learning-progress/progress.json').read_text(encoding='utf-8')); ok([x['id'] for x in p['topics']] == ids, 'progress.json does not match the topics')
with open(ROOT/'01-research/evidence-register.csv', encoding='utf-8') as f: ok(sum(1 for _ in csv.reader(f))-1 == sum(len(t['claims']) for t in T), 'the evidence register is out of date')
print('\n'.join('FAIL '+b for b in bad) or f"PASS 30 topics, 6 modules, 4 practice days, {len(owner)} unique subtopics, {sum(len(t['claims']) for t in T)} graded claims, {len(assets)} diagrams")
sys.exit(bool(bad))
