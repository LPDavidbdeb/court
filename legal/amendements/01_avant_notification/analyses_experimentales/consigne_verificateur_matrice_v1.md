# Consigne au réviseur — Matrice des allégations, version 1

19 décembre 2026 · Branche `fiches/email-16-portee-retrait`

## Objet

`analyses_experimentales/matrice/matrice.csv` : les 67 paragraphes de la requête du 19 novembre 2015, pré-classés par le rédacteur (`classer.py`). La matrice servira de base à la synthèse d'ensemble (nouvelle partie IV). Elle n'est pas encore validée par le demandeur.

Colonnes : §, allégation, type, blocs, trait du portrait, verdict proposé, fait omis / pièce clé, connaissance (source), force P596, ordonnance liée (14 janvier 2016), direction.

## Ce que la synthèse en tirera

1. **Direction des erreurs** : combien de faits contestés favorisent la requérante, combien la défavorisent.
2. **Convergence** : les faits contestés regroupés par trait dessinent-ils un seul portrait ?
3. **Effet sur le jugement** : quelles ordonnances chaque trait a servi à obtenir (garde, accès du dimanche, pension majorée « afin de tenir compte des accès limités exercés par le père », signature seule, frais de santé).

## Questions

1. **Exactitude par ligne.** Pour chaque fait contesté, le verdict, le fait omis et la connaissance concordent-ils avec le bloc consensuel et tes rapports ? Signale toute ligne qui excède le bloc.
2. **Force.** Remplis la colonne « Force P596 » à partir de tes rapports, pour chaque fait contesté (forte, modérée, faible, nulle, avec la lecture visée). Ne cote pas ce que tes rapports n'ont pas examiné : écris « non examiné ».
3. **Classement.** Type, trait et ordonnance liée : signale les erreurs. En particulier : §§ 13, 21, 24 et 31 (« exact mais hors contexte ») ; §§ 33 à 35 (classés sommairement) ; § 8 (non contesté, lu avec le § 4) ; § 10 (aucune ordonnance liée) ; § 59 (écarté).
4. **Direction.** Existe-t-il, dans les blocs ou les pièces, une allégation de la requête qui défavorise la requérante, ou une erreur qu'elle a corrigée ? Le décompte 25 contre 0 tient-il ?
5. **Indépendance.** Indique les lignes qui reposent sur la même pièce ou le même raisonnement (par exemple §§ 4 à 6 et 15 à 17 sur l'axe 4 ; §§ 14, 19 à 21 et 23 sur la lettre du 27 avril 2015), pour que la synthèse ne compte pas deux fois la même preuve.
6. **Admissions défavorables.** Les §§ 32, 36, 38, 39, 40 et 50 sont admis et alimentent le portrait (traits « désintérêt », « refus de coopérer », « refus d'assumer »). Comment la synthèse doit-elle en tenir compte ? Y en a-t-il d'autres ?
7. **Paragraphes non traités** (§§ 47 à 49, 52, 53) : l'un d'eux appelle-t-il un examen avant la synthèse ?

## Livrable

Rapport `analyses_experimentales/evaluation_matrice_v1_2026-12-19.md` : un tableau des corrections ligne par ligne (§, colonne, valeur actuelle, valeur proposée, motif), puis tes réponses aux questions 4 à 7. Ne modifie pas `matrice.csv`. Commit et push.
