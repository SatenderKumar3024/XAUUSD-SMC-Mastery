#!/usr/bin/env python3
"""Check local links, anchors to files and secrets in tracked text. External links are not opened."""
import re, subprocess, sys
from pathlib import Path
from urllib.parse import unquote
ROOT = Path(__file__).resolve().parents[1]; bad = []; n = 0
files = [ROOT/f for f in subprocess.run(['git', 'ls-files', '--cached', '--others', '--exclude-standard'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()]
SKIP = ('01-research/original-reports/', '02-master-prompts/original', '02-master-prompts/premium', '02-master-prompts/project')
SECRET = re.compile(r'(ghp_[A-Za-z0-9]{30,}|github_pat_\w{30,}|AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9]{32,}|-----BEGIN [A-Z ]*PRIVATE KEY)')
for f in files:
    if not f.is_file() or f.suffix not in {'.md', '.html', '.json', '.js', '.css', '.py', '.yml', '.csv', '.txt', '.svg', '.mmd'}: continue
    s = f.read_text(encoding='utf-8'); r = f.relative_to(ROOT).as_posix()
    if SECRET.search(s): bad.append(f'{r}: looks like a secret')
    if f.suffix not in {'.md', '.html'} or r.startswith(SKIP): continue
    links = re.findall(r'\]\(([^)\s]+)\)', re.sub(r'```.*?```', '', s, flags=re.S)) if f.suffix == '.md' else re.findall(r'(?:href|src)="([^"]+)"', s)
    page_ids = set(re.findall(r'id="([^"]+)"', s))
    for l in links:
        if re.match(r'(https?:|mailto:|data:)', l): continue
        n += 1; path, _, frag = unquote(l).partition('#')
        if not path:
            if f.suffix == '.html' and frag not in page_ids and not re.search(r'source/pages/', r): bad.append(f'{r}: missing anchor #{frag}')
        elif not (f.parent/path).exists(): bad.append(f'{r}: broken link {l}')
print('\n'.join('FAIL '+b for b in bad) or f'PASS {n} local links in {len(files)} files; no secrets found')
sys.exit(bool(bad))
