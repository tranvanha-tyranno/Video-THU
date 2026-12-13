from pathlib import Path
import os,sys
B=Path(__file__).resolve().parents[1]
p=(B/'src/voice.py').read_text('utf-8-sig')
for seed in (97,23):
 q=p.replace(next(x.strip() for x in p.splitlines() if x.strip().startswith('seed=')),f'seed={seed}').replace('src/takes.json',f'src/takes{seed}.json').split('for key in')[0]
 exec(compile(q,'variant','exec'),{'__file__':__file__})

