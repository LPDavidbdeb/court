import re, json, sys, pathlib
root=pathlib.Path('/home/claude/court/legal')
req=(root/'piece_document-1.md').read_text()
paras={}
for m in re.finditer(r'^\*\*§(\d+)\*\*(.*)$',req,re.M):
    t=re.sub(r'`\[[^\]]*\]`','',m.group(2)).strip(' —-')
    paras[int(m.group(1))]=t
B=root/'amendements/01_avant_notification/blocs'
order=[l.strip() for l in (B/'ordre.txt').read_text().splitlines() if l.strip().endswith('.md')]
blocs={}
for f in order:
    s=(B/f).read_text()
    m=re.search(r'^requete:\s*\[(.*?)\]',s,re.M)
    reqs=[int(x) for x in m.group(1).split(',') if x.strip()] if m else []
    body=s.split('<!-- fin-du-texte -->')[0]
    title=re.search(r'^# (.*)$',body,re.M)
    pars=re.findall(r'^1\. (.*?)\{#([a-z0-9-]+)\}\s*$',body,re.M)
    theses=[(lab,txt.strip()) for txt,lab in pars if txt.startswith('*')]
    temoins=[(lab,txt.strip()) for txt,lab in pars if txt.startswith('Selon le demandeur')]
    pieces=sorted(set(re.findall(r'`legal/(piece_[^`]+)`',body)))
    blocs[f]=dict(title=title.group(1) if title else f,requete=reqs,n=len(pars),theses=theses,temoins=temoins,pieces=pieces)
json.dump(dict(paras=paras,blocs=blocs),open('/home/claude/work/matrice/extrait.json','w'),ensure_ascii=False,indent=1)
cov={}
for f,b in blocs.items():
    for r in b['requete']: cov.setdefault(r,[]).append(f)
for n in sorted(paras):
    print(n, '|', ','.join(cov.get(n,[])) or '-', '|', paras[n][:110])
print()
for f,b in blocs.items(): print(f, b['n'], 'theses',len(b['theses']),'temoins',len(b['temoins']),'pieces',len(b['pieces']))
