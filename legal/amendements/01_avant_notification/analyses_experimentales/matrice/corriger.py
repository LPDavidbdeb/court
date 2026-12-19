import re,csv,json
R='/home/claude/court/legal/amendements/01_avant_notification/analyses_experimentales/evaluation_matrice_v1_2026-12-19.md'
rep=open(R).read()
sec=rep[rep.index('## 1 à 3'):rep.index('## 4 —')]
corr={}
for line in sec.splitlines():
    m=re.match(r'^\| (\d+) \| ([^|]+) \| (.*?) \| (.*?) \| (.*?) \|$',line)
    if m: corr.setdefault(int(m.group(1)),{})[m.group(2).strip()]=m.group(4).strip()
req=open('/home/claude/court/legal/piece_document-1.md').read()
full={}
for m in re.finditer(r'^\*\*§(\d+)\*\*(.*?)(?=^\*\*§\d+\*\*|\Z)',req,re.M|re.S):
    lines=[]
    for i,l in enumerate(m.group(2).strip().splitlines()):
        l=re.sub(r'`\[[^`]*\]`\s*','',l).strip()
        l=re.sub(r'^—\s*','',l)
        l=re.sub(r'^- \(sous-alinéa\)\s*(—\s*)?','',l)
        l=re.sub(r'^- ','',l)
        if l and not l.startswith('>') and not l.startswith('#'): lines.append(l)
    full[int(m.group(1))]=' '.join(lines)
rows=list(csv.DictReader(open('/home/claude/work/matrice/matrice.csv')))
T={'T1':"Père désengagé des soins",'T2':"Père absent ou qui part",'T3':"Garde : refus justifié, entente acceptée",'T4':"Désintérêt pour les accès",'T5':"Refus de coopérer, autorité parentale",'T6':"Refus d'assumer (finances, maison)"}
O={'G':"Garde à la mère",'A':"Accès : dimanche 16 h-20 h",'M':"Pension majorée à 820 $",'S':"Signature seule : soins, éducation, passeport, voyage",'F':"Frais de santé, assurances"}
colmap={'Verdict':'Verdict proposé','Pièce':'Fait omis / pièce clé','Connaissance':'Connaissance (source)','Force P596':'Force P596','Type':'Type','Blocs':'Blocs'}
typeover={13:"Fait admis, sens contesté",20:"Fait admis, sens contesté",21:"Fait admis, sens contesté",24:"Fait admis, sens contesté",29:"Fait admis, sens contesté",31:"Fait admis, sens contesté",33:"Récit non vérifié, sens contesté",34:"Récit non vérifié, sens contesté",35:"Récit non vérifié, sens contesté",19:"Progression envisagée, portée contestée"}
A=[4,5,6,7,9,10,14,15,16,17,18,23,28,30,57]; B=[13,19,20,21,24,29,31]; C=[33,34,35]
unite={**{n:"U1 Répartition des soins" for n in (4,5,6,8,15,16,17)},7:"U2 Durée de 2011",9:"U3 Été 2013",10:"U4 Motif du rachat",14:"U5 Motif du refus de la garde partagée",18:"U6 Entente alléguée",**{n:"U7 Offres et routine" for n in (13,19,20,21,23,24,26)},28:"U8 Médiation",29:"U8 Médiation",30:"U9 Autorité parentale",31:"U9 Autorité parentale",57:"U10 Assurances",58:"U10 Assurances"}
favpere={14:"Oui : demande de garde partagée",22:"Oui : consentement à la consultation",29:"Oui : accord pour communiquer",37:"Oui : accord d'Alexia aux visites hebdomadaires",49:"Oui : versements de 425 $ puis 443 $",56:"Oui : couverture des enfants",20:"Fait favorable, présenté comme un choix limitatif",24:"Fait favorable, présenté comme un choix limitatif"}
out=[]
for r in rows:
    n=int(r['§']); c=corr.get(n,{})
    r['Allégation']=full[n]
    for k,v in c.items():
        if k in colmap:
            r[colmap[k]]=('' if v=='∅' else v)
        elif k=='Trait':
            if v.startswith('T3 et T4'): r['Trait']=T['T3']+' ; '+T['T4']
            elif v.startswith('T4'): r['Trait']=T['T4']+' (élément de sens opposé)'
        elif k=='Ordonnance':
            r['Ordonnance liée (14 janv. 2016)']=v
    if n in typeover: r['Type']=typeover[n]
    if r['Ordonnance liée (14 janv. 2016)'].startswith('Pension majorée à 820 $ ('): r['Ordonnance liée (14 janv. 2016)']="Pension majorée à 820 $"
    r['Direction']=("Favorise la requérante" if n in A else "Sens contesté : favorise la requérante" if n in B else "Indéterminée" if n in C else "")
    r['Unité de preuve']=unite.get(n,'')
    r['Fait favorable au père rapporté par la requête']=favpere.get(n,'')
    out.append(r)
cols=["§","Allégation","Trait","Verdict proposé","Validé","Type","Unité de preuve","Direction","Force P596","Connaissance (source)","Ordonnance liée (14 janv. 2016)","Fait omis / pièce clé","Fait favorable au père rapporté par la requête","Blocs"]
with open('/home/claude/work/matrice/matrice_v2.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=cols,extrasaction='ignore'); w.writeheader(); w.writerows(out)
grid=[]
for r in out:
    line=[]
    for c in cols:
        v=r.get(c,'')
        if c=='§': v=int(v)
        elif v=='' or v is None: v=None
        elif v[:1] in '=+-@': v="'"+v
        line.append(v)
    grid.append(line)
json.dump({'cols':cols,'rows':grid},open('/home/claude/work/matrice/rows_v2.json','w'),ensure_ascii=False)
print(len(corr),'§ corrigés;', sum(len(v) for v in corr.values()),'cellules')
print({k for v in corr.values() for k in v})
print(full[7][:200]); print(full[2])
