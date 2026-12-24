"""Loads 03-curriculum/curriculum.json in the shapes the page builders use."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
DATA=json.loads((ROOT/'03-curriculum/curriculum.json').read_text(encoding='utf-8'))
def compact(ids):
    """[2,18,20,21,22] -> ['02','18','20–22']"""
    out=[];i=0
    while i<len(ids):
        j=i
        while j+1<len(ids) and ids[j+1]==ids[j]+1:j+=1
        if j-i>=2:out.append(f'{ids[i]:02d}–{ids[j]:02d}')
        else:out+=[f'{x:02d}' for x in ids[i:j+1]]
        i=j+1
    return out
D={t['id']:(t['title_lines'],t['book_evidence'],compact(t['prerequisites']),t['book_subtopics']) for t in DATA['topics']}
T2={t['id']:(t['plain']['question'],t['plain']['answer'],t['plain']['words'],t['plain']['watch_out'],t['assignment'],t['plain']['evidence']) for t in DATA['topics']}
