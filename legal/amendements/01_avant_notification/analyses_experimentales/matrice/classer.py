import json,csv
d=json.load(open('/home/claude/work/matrice/extrait.json'))
P={int(k):v for k,v in d['paras'].items()}
cov={}
for f,b in d['blocs'].items():
    for r in b['requete']: cov.setdefault(r,[]).append(f.replace('.md',''))
T={'T1':"Père désengagé des soins",'T2':"Père absent ou qui part",'T3':"Garde : refus justifié, entente acceptée",
   'T4':"Désintérêt pour les accès",'T5':"Refus de coopérer, autorité parentale",'T6':"Refus d'assumer (finances, maison)",'—':"—"}
G="Garde à la mère"; A="Accès : dimanche 16 h-20 h"; M="Pension majorée à 820 $ (« accès limités exercés par le père »)"; S="Signature seule : soins, éducation, passeport, voyage"; F="Frais de santé, assurances"; PA="Pension"
# §: (type, trait, verdict, fait omis / pièce clé, connaissance, force, ordonnance, direction)
C={
1:("Fait non contesté","—","Exact","","","","",""),
2:("Fait non contesté","—","Exact","","","","",""),
3:("Fait non contesté","—","Exact","","","","",""),
4:("Fait contesté","T1","Trompeur : cause de la fin de la vie commune contredite","Séparation décidée en 2012, abandonnée à l'annonce de la grossesse ; coparentalité jusqu'en 2015 (courriel du 23 juillet 2012)","A vécu la décision de 2012","à reprendre des rapports",G,"Favorise la requérante"),
5:("Fait contesté","T1","Trompeur : lien causal contredit","Voir § 4 ; axe 4","Vie commune vécue","à reprendre",G,"Favorise la requérante"),
6:("Fait contesté","T1","Faux : répartition des soins contredite","Axe 4 (participation effective) ; annexe du rôle de père","Courriel du 11 janvier 2016 : « J'ai dit à l'avocat d'enlever cette partie »","Forte (distanciation)",G,"Favorise la requérante"),
7:("Fait contesté","T1, T2","Faux sur la durée (au plus quatre mois, non un an) ; constat de thérapie contesté","Exigence de départ de la défenderesse ; compte Riverside février-mai 2011 ; factures de thérapie","A exigé le départ et vécu la séparation","à reprendre",G,"Favorise la requérante"),
8:("Fait non contesté","—","Exact ; lu avec le § 4, il appuie la thèse du demandeur","Grossesse et maintien de la vie commune","","",""," "),
9:("Fait contesté","T2","Faux : le demandeur vit avec les enfants et les voit chaque jour","Courriels des 11 et 26 juin 2013 ; séjour à Cuba organisé par la défenderesse","A vécu l'été 2013","à reprendre",G,"Favorise la requérante"),
10:("Fait contesté","T6","Faux sur le motif : le rachat aboutit au partage engagé par le demandeur en juin 2013","Plan du 11 juin 2013 ; mandat d'évaluation ; courriel à Me Pringle","Partie au partage","à reprendre","—","Favorise la requérante"),
11:("Fait admis","—","Exact","","","","",""),
12:("Fait admis","—","Exact (garde de fait) ; entente contestée au § 18","","","",G,""),
13:("Fait admis avec contexte","T4","Exact mais hors contexte","Aucune entente prévoyant des couchers ; lettre du 13 août 2015","Connaissait les offres de nuitées et le désaccord","à reprendre",M,"Favorise la requérante"),
14:("Fait contesté","T3","Trompeur : raison du refus substituée après coup","Raison de 2015 : maintien de la routine (lettre du 27 avril 2015)","Lettre de son avocate du 27 avril 2015","à reprendre",G,"Favorise la requérante"),
15:("Fait contesté","T1, T3","Faux (portrait des soins) ; motif substitué","Axe 4 ; lettre du 27 avril 2015","Courriel du 11 janvier 2016 ; lettre du 27 avril","à reprendre",G,"Favorise la requérante"),
16:("Fait contesté","T1","Faux (portrait des soins)","Axe 4","Vie commune vécue","à reprendre",G,"Favorise la requérante"),
17:("Fait contesté","T1","Faux (portrait des soins)","Axe 4","Vie commune vécue","à reprendre",G,"Favorise la requérante"),
18:("Fait contesté","T3","Faux : l'entente n'a jamais existé","Offre de garde partagée du 20 avril 2015 ; proposition du 2 septembre","Écrit le 8 octobre 2015 qu'il n'y avait pas d'entente","Forte",G,"Favorise la requérante"),
19:("Fait contesté","T3, T4","Trompeur : augmentation offerte dans des termes que le motif adverse rendait inacceptables","Lettre du 27 avril ; projet d'août","Lettres de son avocate","à reprendre",A,"Favorise la requérante"),
20:("Fait contesté","T4","Trompeur par omission : la routine a été opposée à la garde partagée","Lettre du 27 avril 2015","Lettre de son avocate","à reprendre",A+" ; "+M,"Favorise la requérante"),
21:("Fait contesté","T4","Exact mais hors contexte : accès chez les grands-parents, sans nuitée, maintenus par la routine opposée","Régime sans nuitée ; critère de la routine","Lettre du 27 avril","à reprendre",A+" ; "+M,"Favorise la requérante"),
22:("Fait admis","—","Exact","","","","",""),
23:("Fait contesté","T4","Trompeur : offres présentées comme refusées, démarches du demandeur omises","Alternance 2-2-3 ; proposition du 2 septembre","Échanges d'avril à septembre","à reprendre",A+" ; "+M,"Favorise la requérante"),
24:("Fait contesté","T4","Exact mais hors contexte","Routine opposée ; offres du demandeur","Échanges d'avril à septembre","à reprendre",M,"Favorise la requérante"),
25:("Fait admis","—","Non contesté","","","","",""),
26:("Demande","T4","Reconduit le régime hebdomadaire justifié par les §§ 13, 20 et 21","","","",A,""),
27:("Fait admis","—","Non contesté","","","","",""),
28:("Fait contesté","T5","Faux : aucune médiation proposée ; consultation individuelle annulée","Courriels de la psychologue des 16 septembre et 7 octobre 2015","P-4, reçue le 7 octobre 2015","Forte sur l'objet du refus",S,"Favorise la requérante"),
29:("Fait contesté","T5","Partiellement exact ; accumulation avec le § 28","P-4","P-4","Fort sur la portée du refus",S,"Favorise la requérante"),
30:("Fait contesté","T5","Trompeur par omission","Baptême du 19 juillet 2015 sans en informer le demandeur ; position du 2 septembre ; réponse du 3 septembre","Échanges de septembre 2015","à reprendre",S,"Favorise la requérante"),
31:("Fait contesté","T5","Exact mais hors contexte (messages d'août 2015, pièce P-5)","Position écrite du 2 septembre 2015","Échanges de septembre 2015","à reprendre",S,"Favorise la requérante"),
32:("Fait admis","T5","Non contesté","","","","",""),
33:("Fait contesté","T4","Hors contexte","Voir bloc des accès","","à reprendre",M,"Favorise la requérante"),
34:("Fait contesté","T4","Hors contexte","Voir bloc des accès","","à reprendre",M,"Favorise la requérante"),
35:("Fait contesté","T4","Hors contexte","Voir bloc des accès","","à reprendre",M,"Favorise la requérante"),
36:("Fait admis","T4","Non contesté","","","","",""),
37:("Fait admis","—","Non contesté","","","","",""),
38:("Fait admis","T4","Non contesté","","","","",""),
39:("Fait admis","T4","Non contesté","","","","",""),
40:("Fait admis","T4","Non contesté","","","","",""),
41:("Demande","T5","Demande (signature seule)","","","",S,""),
42:("Demande","T5","Demande (voyage, passeport)","","","",S,""),
43:("Offre","—","Offre","","","","",""),
44:("Demande","—","Demande (pension)","","","",PA,""),
45:("Demande","—","Demande (rétroactivité)","","","",PA,""),
46:("Demande","—","Demande (indexation)","","","",PA,""),
47:("Fait non traité","—","Non examiné","","","","",""),
48:("Fait non traité","—","Non examiné","","","","",""),
49:("Fait non traité","—","Exact ; versements de 425 $ puis 443 $ (cité au bloc des assurances, note 10)","","","",PA,""),
50:("Fait admis","T6","Non contesté","","","",PA,""),
51:("Demande","T4, T6","Demande de majoration de 20 % « compte tenu des circonstances et des agissements du défendeur »","Axe 3 (majoration prévue au projet d'août)","","",M,""),
52:("Fait non traité","T1","Non examiné","","","","",""),
53:("Fait non traité","—","Non examiné","","","","",""),
54:("Offre","—","Offre","","","","",""),
55:("Demande","—","Liste des frais particuliers","","","",F,""),
56:("Fait admis","—","Exact","","","","",""),
57:("Fait contesté","T6","Faux : régime utilisé exclusivement hors des accès ; aucune demande ni refus documentés","Relevés de l'assureur 2015 et 2016 ; §§ 20, 21, 23 de la requête","Ses propres allégations ; consultations du § 22","Forte (blocage effectif, exclusivité)",F,"Favorise la requérante"),
58:("Demande","T6","Fondée sur le refus du § 57","","","",F,""),
59:("Fait contesté, écarté","T5","Écarté (P605 : « son rendement est faible »)","","","","",""),
60:("Demande","—","Demande (ordonnance de sauvegarde)","","","","",""),
61:("Demande","T3","Demande (garde)","","","",G,""),
62:("Offre","—","Offre","","","","",""),
63:("Demande","T5","Demande (passeport)","","","",S,""),
64:("Demande","T5","Demande (voyage)","","","",S,""),
65:("Fait admis","—","Non contesté (P605)","","","","",""),
66:("Fait admis","—","Non contesté (P605)","","","","",""),
67:("Conclusion","—","Conclusion","","","","",""),
}
rows=[]
for n in sorted(P):
    t,tr,v,o,k,f,ordo,dirn=C[n]
    rows.append({"§":n,"Allégation":P[n][:240],"Type":t,"Blocs":", ".join(cov.get(n,[])),
      "Trait":" ; ".join(T[x.strip()] for x in tr.split(',')) if tr!='—' else '—',
      "Verdict proposé":v,"Fait omis / pièce clé":o,"Connaissance (source)":k,"Force P596":f,"Ordonnance liée (14 janv. 2016)":ordo,"Direction":dirn.strip(),"Validé":""})
with open('/home/claude/work/matrice/matrice.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
from collections import Counter
print(Counter(r['Type'] for r in rows))
print(Counter(r['Direction'] for r in rows if r['Type'].startswith('Fait contesté')))
tc=Counter()
for r in rows:
    if r['Type'].startswith('Fait contesté') or r['Type'].startswith('Fait admis avec'):
        for x in r['Trait'].split(', '): tc[x]+=1
print(tc)
