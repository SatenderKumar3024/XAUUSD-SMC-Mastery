#!/usr/bin/env python3
"""Write the SVG and Mermaid diagrams and 06-visual-knowledge/asset-index.json."""
import html, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; OUT = ROOT / '06-visual-knowledge'
sys.path.insert(0, str(ROOT / '05-premium-book/source/components'))
from primitives import *            # noqa
from curriculum import DATA         # noqa
import topic_diagrams as DG         # noqa
import atlas_pages                  # noqa
FONT = {'Manrope': 'Manrope, Inter, Segoe UI, Arial, sans-serif', 'Playfair': 'Playfair Display, Georgia, serif', 'Plex': 'IBM Plex Mono, Consolas, monospace'}
KIND = {1:'architecture',2:'architecture',4:'hierarchy',5:'schematic',6:'schematic',7:'schematic',17:'architecture',18:'timeline',20:'relationship map',21:'decision tree',25:'workflow',26:'workflow',27:'comparison',28:'pipeline',29:'matrix',30:'feedback loop'}
ALT = {1:'Three gold markets feed one gold price, which reaches your chart through a broker.',2:'An example order ladder showing sellers, buyers and the spread between them.',3:'Three price paths: rising swings, falling swings and a sideways range.',4:'A large rise with small waves inside it and a protected low marked.',5:'Two breaks with the trend marked BOS, then a break of the last higher low marked CHoCH.',6:'Price between an area of likely buy orders above old highs and likely sell orders below old lows.',7:'A price path with four marked levels.',8:'A range box with targets at its edges and inside it.',9:'Left: a wick above an old high that closes back inside. Right: closes that stay above it.',10:'Price takes a small low before reaching a deeper zone, then turns.',11:'Small overlapping candles beside large clean candles.',12:'Bullish and bearish three-candle gaps with candles numbered.',13:'Three special gap types: inversion, overlap and volume imbalance.',14:'The last down candle before a strong rise, and price returning to it.',15:'A failed block after a sweep beside a failed block without one.',16:'A swing divided at 50% into premium and discount.',17:'Large chart for direction, middle chart for place, small chart for timing.',18:'Asian, London and New York hours in India time for winter and summer.',19:'A quiet start, a false move down, then a larger move up.',20:'Four influences on gold, each marked as often but not always.',21:'Evidence leads to up, down or no trade, then to a cancelling price.',22:'Four numbered steps of a reversal: sweep, shift, pullback, plan.',23:'Four numbered steps of a continuation: trend, break, pullback, resume.',24:'Four ICT setups shown as combinations of basic parts.',25:'A price path with entry, stop and target beside a blank order ticket.',26:'A worked example turning $50 of risk into a 0.10 lot position.',27:'Exit choices measured in multiples of initial risk.',28:'Data split into build, check and final test, with an expectancy example.',29:'Four boxes comparing rule-following with winning and losing.',30:'Write, practice, record, review and improve, in a loop.'}


def fam(s): return re.sub(r'font-family="(\w+)"', lambda m: f'font-family="{FONT.get(m[1], m[1])}"', s)


def svg(name, title, alt, body, w, h, meta):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">'
         f'<title id="t">{html.escape(title)}</title><desc id="d">{html.escape(alt)}</desc><metadata>{html.escape(json.dumps(meta))}</metadata>{fam(body)}</svg>\n')
    (OUT / 'svg' / f'{name}.svg').write_text(s, encoding='utf-8')


def titled(title, c, body, w=746, h=330, note='Conceptual schematic. Not market data.'):
    return (R(.5, .5, w-1, h-1, '#fff', '#DDD6C4', 1, 8) + R(0, 0, w, 4, c) + T(20, 32, title, 17, 700, NAVY, 'Playfair')
            + (T(w-20, 31, note, 11, 600, SLATE, a='end') if note else '') + f'<g transform="translate(20 50)">{body}</g>')


def boxrow(items, y, c, w=122, gap=20, h=58, x0=0, arrows=True):
    s = ''
    for i, (a, b) in enumerate(items):
        x = x0+i*(w+gap); s += R(x, y, w, h, c, r=6)+T(x+w/2, y+h/2-3, a, 13.5, 800, '#fff', a='middle')+T(x+w/2, y+h/2+15, b, 11, 600, '#fff', a='middle')
        if arrows and i < len(items)-1: s += L(x+w+2, y+h/2, x+w+gap-2, y+h/2, GOLD, 2.4, arrow=True)
    return s


def treefig(root, branches, c, w=706):
    n = len(branches); cw = w/n; s = R(w/2-130, 0, 260, 40, NAVY, GOLD, 1.4, 6)+T(w/2, 25, root, 14, 800, GOLD, a='middle')
    s += L(w/2, 40, w/2, 58, c, 1.8)+L(cw/2, 58, w-cw/2, 58, c, 1.8)
    for i, (a, leaves) in enumerate(branches):
        x = i*cw; m = x+cw/2; s += L(m, 58, m, 72, c, 1.8, arrow=True)+R(x+5, 74, cw-10, 34, c, r=5)+T(m, 96, a, 12.5, 800, '#fff', a='middle')
        s += tree(x+14, 134, leaves, c, 22, 11.5)
    return s


blue, teal, purple, amber, green, navy = (MOD[k]['text'] for k in ('blue', 'teal', 'purple', 'amber', 'green', 'navy'))


def mindmap():
    s = R(0, 0, 1180, 760, IVORY)+C(590, 380, 86, NAVY, GOLD, 2.4)+T(590, 374, 'XAUUSD', 24, 700, GOLD, 'Playfair', 'middle')+T(590, 398, '30 topics · 6 days', 13, 700, IVORY, a='middle')
    back = ''
    for i, m in enumerate(DATA['modules']):
        left = i in (0, 1, 2); y = 130+(i % 3)*250; c = MOD[m['color']]['text']; nx = 330 if left else 850
        back += P(f'M590 380C{(590+nx)/2} 380 {(590+nx)/2} {y} {nx} {y}', c, 3.4)
        s += R(nx-100, y-28, 200, 56, c, r=28)+T(nx, y-4, f'Day {i+1}', 12, 700, CHAMP, a='middle')
        words = m['title'].replace(' and ', ' & '); s += T(nx, y+14, words, 11.5 if len(words) < 27 else 10.4, 800, '#fff', a='middle')
        for k, t in enumerate([t for t in DATA['topics'] if t['day'] == i+1]):
            ly = y-84+k*42; ex = nx-100 if left else nx+100; lx = ex-26 if left else ex+26; lab = t['title'].split(':')[0]
            back += P(f'M{ex} {y}C{(ex+lx)/2} {y} {(ex+lx)/2} {ly} {lx} {ly}', c, 1.4)
            a, b = (lab, '') if len(lab) < 27 else (' '.join(t['title_lines'][:1]), ' '.join(t['title_lines'][1:]))
            if not b and len(lab) >= 27: q = lab.split(); a, b = ' '.join(q[:len(q)//2]), ' '.join(q[len(q)//2:])
            an = 'end' if left else 'start'; tx = lx-6 if left else lx+6
            s += C(lx, ly, 3, '#fff', c, 1.6)+T(tx, ly+(4 if not b else -2), f"{t['id']:02d}  {a}", 11.8, 700, INK, a=an)+(T(tx, ly+12, b, 11.8, 700, INK, a=an) if b else '')
    return s.replace(R(0, 0, 1180, 760, IVORY), R(0, 0, 1180, 760, IVORY)+back)


def execution():
    s = ''
    for i, (a, b) in enumerate((('Context', 'Bias written?'), ('Setup', 'Model fits?'), ('Confirmation', 'Candle closed?'), ('Risk check', 'Within limits?'))):
        x = i*146; s += R(x, 20, 120, 60, green, r=6)+T(x+60, 46, a, 14, 800, '#fff', a='middle')+T(x+60, 65, b, 11.5, 600, '#fff', a='middle')+L(x+122, 50, x+144, 50, green, 2, arrow=True)+T(x+133, 41, 'yes', 10.5, 700, green, a='middle')
        s += L(x+60, 80, x+60, 126, RED, 1.8, arrow=True)+T(x+68, 106, 'no', 11.5, 700, RED)
    return s+R(584, 20, 122, 60, NAVY, GOLD, 1.6, 6)+T(645, 46, 'Simulated', 13.5, 800, GOLD, a='middle')+T(645, 64, 'execution', 13.5, 800, GOLD, a='middle')+R(0, 128, 560, 40, RED, r=5)+T(280, 153, 'NO TRADE: stand aside and write down why', 14, 800, '#fff', a='middle')+L(645, 80, 645, 126, GOLD, 2, arrow=True)+R(584, 128, 122, 40, '#fff', NAVY, 1.4, 5)+T(645, 153, 'Journal it', 13, 800, NAVY, a='middle')


def progression():
    s = ''
    for i, d in enumerate(DATA['practical_days']):
        c = (blue, purple, amber, green)[i]; x = i*178; y = 112-i*36; s += R(x, y, 168, 210-y, c, r=6)+T(x+84, y+28, f"Day {d['day']}", 13, 700, CHAMP, a='middle')+T(x+84, y+48, d['title'], 13.2 if len(d['title']) < 20 else 12, 800, '#fff', a='middle')+T(x+84, 196, d['stage'], 15, 700, '#fff', 'Playfair', 'middle')
    return s


EXTRA = [
 ('curriculum-mind-map', 'Complete curriculum mind map', 'All 30 topics grouped by the six theory days.', 'mind map', None, 'B', mindmap, (1180, 760)),
 ('order-block-classification-tree', 'Order-block classification tree', 'How block types differ, by formation and by what happened before failure.', 'tree', 15, 'B', lambda: treefig('Order blocks', [('Original block', ['Bullish: last down candle', 'Bearish: last up candle', 'Fresh or mitigated']), ('Failed block', ['Breaker: sweep first', 'Mitigation: no sweep', 'Role may flip']), ('Other variants', ['Rejection: wick zone', 'Propulsion: taps a block', 'Needs its own rule'])], purple), None),
 ('imbalance-hierarchy', 'Imbalance hierarchy', 'Ordinary gaps, changed gaps and grouped gaps.', 'tree', 13, 'B', lambda: treefig('Imbalances', [('Ordinary gap', ['Bullish FVG', 'Bearish FVG', 'Midpoint (CE)']), ('Changed gap', ['Inversion FVG', 'Balanced price range']), ('Other shapes', ['Volume imbalance', 'Liquidity void', 'Stacked gaps'])], purple), None),
 ('execution-decision-flow', 'Trade execution decision flow', 'Four yes-or-no gates lead to simulated execution. Any no leads to no trade.', 'decision tree', 25, 'B', execution, None),
 ('risk-management-architecture', 'Risk management architecture', 'Limits per trade, per day, per account and per system.', 'architecture', 26, 'A', lambda: treefig('Risk limits', [('Each trade', ['Cash at risk', 'Stop distance', 'Costs added']), ('Each day', ['Daily loss limit', 'Two broken rules: stop', 'News stand-down']), ('Account', ['Weekly limit', 'Linked positions', 'Drawdown limit']), ('System', ['Pause rule', 'Review date', 'Version change'])], RED), None),
 ('backtesting-pipeline', 'Backtesting validation pipeline', 'Six steps from written rule to final test, with rejection allowed at every step.', 'pipeline', 28, 'A', lambda: boxrow([('Hypothesis', 'one claim'), ('Rules', 'yes or no'), ('Data', 'clean, timed')], 0, navy, 200, 53)+boxrow([('Test', 'costs included'), ('Baseline', 'random entries'), ('Final test', 'unseen data')], 100, navy, 200, 53)+P('M606 60V80H100V94', GOLD, 2.4)+head(100, 84, 100, 97, GOLD, 8)+R(0, 178, 706, 36, RED, r=5)+T(353, 201, 'Reject at any step. A failed test is a useful result.', 14, 800, '#fff', a='middle'), None),
 ('trading-system-architecture', 'Complete trading-system architecture', 'Preparation, rules, risk, records and review as one system.', 'architecture', 30, 'B', lambda: treefig('XAUUSD trading system', [('Prepare', ['Calendar', 'Levels', 'Bias']), ('Rules', ['One or two setups', 'Entry, stop, exit', 'Stand-down list']), ('Risk', ['Position size', 'Loss limits', 'Costs']), ('Record', ['Journal', 'Rule score', 'Screenshots']), ('Review', ['Weekly results', 'One change', 'New version'])], navy), None),
 ('practical-learning-progression', 'Practical learning progression', 'Four practice days rising from recognition to consistency.', 'ladder', None, 'B', progression, None),
 ('final-competency-framework', 'Final competency framework', 'Four areas checked on Day 10.', 'framework', 30, 'B', lambda: treefig('Day 10 assessment', [('Knowledge', ['20 theory questions', 'Evidence grades']), ('Charts', ['Unseen charts', 'Same rule each time']), ('Numbers', ['5 sizing problems', '100% needed']), ('Conduct', ['Journal', 'Rule score', 'Rulebook 1.0'])], green), None),
]
MERMAID = {
 'curriculum-flow': 'flowchart LR\n' + '\n'.join(f"  D{m['day']}[\"Day {m['day']}<br/>{m['title']}\"]" for m in DATA['modules']) + '\n  D7["Day 7<br/>Annotate"]\n  D8["Day 8<br/>Backtest"]\n  D9["Day 9<br/>Simulate"]\n  D10["Day 10<br/>Assess"]\n  D1 --> D2 --> D3 --> D4 --> D5 --> D6 --> D7 --> D8 --> D9 --> D10\n',
 'execution-decision-tree': 'flowchart TD\n  A{"Bias written, with a cancelling price?"} -- no --> N["No trade"]\n  A -- yes --> B{"Setup matches one written model?"}\n  B -- no --> N\n  B -- yes --> C{"Confirming candle closed?"}\n  C -- no --> N\n  C -- yes --> D{"Size, spread and limits checked?"}\n  D -- no --> N\n  D -- yes --> E["Simulated order"]\n  E --> F["Journal"]\n  N --> F\n',
 'evidence-pipeline': 'flowchart LR\n  A["Supplied reports"] --> C["Compare"]\n  B["Independent sources"] --> C\n  C --> D["Decision log"]\n  D --> E["curriculum.json"]\n  E --> F["Topic pages"]\n  E --> G["Books"]\n  E --> H["Dashboard"]\n',
 'system-feedback-loop': 'flowchart LR\n  A["Trading rules"] --> B["Risk controls"] --> C["Simulated execution"] --> D["Performance measurement"] --> E["System review"] --> A\n',
}


def prereq():
    g = {t['id']: set(t['prerequisites']) for t in DATA['topics']}
    def reach(n, seen):
        for p in g[n]:
            if p not in seen: seen.add(p); reach(p, seen)
        return seen
    out = 'flowchart LR\n'
    for m in DATA['modules']:
        out += f"  subgraph M{m['id']}[\"Day {m['day']}: {m['title']}\"]\n" + ''.join(f"    T{t['id']}[\"{t['id']:02d} {t['title'].replace('&', 'and')}\"]\n" for t in DATA['topics'] if t['day'] == m['day']) + '  end\n'
    for n, ps in g.items():
        for p in sorted(ps):
            if not any(p in reach(q, set()) for q in ps if q != p): out += f'  T{p} --> T{n}\n'
    return out


def main():
    idx = []; date = DATA['updated']; (OUT / 'svg').mkdir(parents=True, exist_ok=True); (OUT / 'mermaid').mkdir(exist_ok=True)
    def add(name, title, alt, kind, topic, ev): idx.append(dict(id=name, title=title, file=f'svg/{name}.svg', source='05-premium-book/source/components/topic_diagrams.py' if name.startswith('topic-') else 'scripts/build-visuals.py', topic=topic, kind=kind, classification='conceptual', evidence=ev, alt=alt, version=DATA['version'], updated=date))
    for t in DATA['topics']:
        n = t['id']; c = MOD[DATA['modules'][t['day']-1]['color']]['text']; name = f'topic-{n:02d}'; k = KIND.get(n, 'schematic')
        svg(name, t['title'], ALT[n], titled(t['title'], c, getattr(DG, f'd{n}')(c)), 746, 330, dict(id=name, version=DATA['version'], updated=date)); add(name, t['title'], ALT[n], k, n, '/'.join(t['book_evidence']))
    for name, title, alt, kind, topic, ev, fn, size in EXTRA:
        body = fn()
        if size: svg(name, title, alt, body, *size, dict(id=name, version=DATA['version'], updated=date))
        else: svg(name, title, alt, titled(title, navy, body, h=290, note='Conceptual diagram.'), 746, 290, dict(id=name, version=DATA['version'], updated=date))
        add(name, title, alt, kind, topic, ev)
    cover = re.search(r'<svg.*?</svg>', atlas_pages.pages[0], re.S)[0]; inner = re.sub(r'^<svg[^>]*>|</svg>$', '', cover)
    svg('front-cover', 'Front cover', 'Three gold bars, candlesticks and the book title on midnight navy.', inner, W, H, dict(id='front-cover', version=DATA['version'], updated=date)); add('front-cover', 'Front cover', 'Three gold bars, candlesticks and the book title on midnight navy.', 'cover', None, 'n/a')
    b = R(0, 0, 1280, 320, NAVY)+R(12, 12, 1256, 296, s=GOLD, sw=1.4)
    for i in range(6): b += C(1040, 160, 60+i*26, s=GOLD, sw=.7, op=.4-.05*i)
    gold = re.findall(r'<polygon[^>]*fill="#(?:B8932A|8C6D1C|E3C55A|D4AF37)"[^>]*/>', cover)[:12]
    b += f'<g transform="translate(808 -215) scale(.58)">{"".join(gold)}</g>'
    b += T(60, 128, 'XAUUSD', 84, 700, GOLD, 'Playfair', ls=2)+T(62, 176, 'Smart Money Concepts', 34, 500, IVORY, 'Playfair')+T(62, 216, 'Beginner to Advanced · The Visual Trading Knowledge Atlas', 18, 600, CHAMP)+T(62, 262, 'Satender Kumar', 20, 700, IVORY)
    svg('banner', 'Project banner', 'XAUUSD Smart Money Concepts by Satender Kumar.', b, 1280, 320, dict(id='banner')); add('banner', 'Project banner', 'XAUUSD Smart Money Concepts by Satender Kumar.', 'banner', None, 'n/a')
    MERMAID['prerequisite-map'] = prereq()
    for k, v in MERMAID.items(): (OUT / 'mermaid' / f'{k}.mmd').write_text(v, encoding='utf-8')
    (OUT / 'asset-index.json').write_text(json.dumps(dict(version=DATA['version'], assets=idx, mermaid=sorted(f'mermaid/{k}.mmd' for k in MERMAID)), ensure_ascii=False, indent=1)+'\n', encoding='utf-8')
    print(len(idx), 'SVG assets,', len(MERMAID), 'Mermaid diagrams')


if __name__ == '__main__': main()
