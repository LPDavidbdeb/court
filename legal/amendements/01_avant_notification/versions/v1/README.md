# Version 1 — Réécriture de la section sur la requête du 19 novembre 2015

**Ne jamais modifier ce dossier.** C'est une copie figée (règle : `blocs/METHODE.md`, § 11 ; registre P482).

| | |
|---|---|
| Arrêtée par le demandeur | 2 décembre 2026 : « cet ensemble de documents constitue la version 1 de la réécriture de la demande concernant la requête de novembre 2015 » |
| Dossier | 505-17-016235-261, Cour supérieure |
| Commit des sources | `580ba7d`, branche `fiches/email-16-portee-retrait` |
| Étiquette Git | `v1` (état exact de tout le dépôt, fiches comprises) |
| Document assemblé | 17 blocs, 778 paragraphes numérotés, 9 annexes ; PDF de 111 pages (la pagination varie selon le logiciel) |

## Contenu

- `demande_assemblee.md`, `.docx`, `.pdf` : le document assemblé, tel que lu par le demandeur.
- `blocs/` : les 17 sections et `ordre.txt`.
  - Partie I : `p1_these_requete.md`.
  - Partie II : `p2_axe1_plan_juin_2013.md`, `p2_axe2_grief.md`, `p2_axe3_consentement_aout_2015.md`, `p2_axe4_participation.md`.
  - Partie III : `p3_introduction.md`, `par04_06_vie_commune.md`, `par07_duree_2011.md`, `par07_role_de_pere.md`, `par09_ete_2013.md`, `par10_rachat.md`, `par14_17_motif.md`, `par18_entente.md`, `par19_35_acces_autorite.md`, `par28_29_mediation.md`, `par56_58_assurances.md`.
  - Partie IV : `p4_portee.md`.
- `blocs/annexes/` : les 9 annexes et `ordre_annexes.txt` (annexes 1 à 7 de l'axe 4, annexe 8 sur le rôle de père, annexe 9 sur l'été 2013).
- `conventions.md`, `METHODE.md`, `objections_en_attente.md` : les règles et les objections (O1 à O31), tels qu'au 2 décembre 2026.
- `SHA256SUMS` : les empreintes de tous les fichiers de ce dossier.

## Ce que la v1 ne contient pas

- Les objections O1 à O31 (sauf O22, réglée), à examiner lors de la révision.
- La correction en attente de `legal/piece_pdf-5.md`, non enregistrée.
- Les analyses en cours : `analyses_experimentales/lien_2015_2019_objectif_etranger_v1.md` (l'affidavit de 2019), et les compléments de l'argument des §§ 4 à 6 non repris dans le bloc.
- Les corrections proposées à l'analyse de `legal/piece_thread-18_27fev2015.md` (fausses citations, C3 abrégée), qui ne touchent pas le texte de la demande.

## Les pièces citées

Les sections citent les fiches par leur chemin depuis la racine du dépôt (`legal/piece_*.md`). Ces chemins restent valides depuis ce dossier. Les fiches peuvent évoluer après la v1 ; l'étiquette `v1` conserve leur état au 2 décembre 2026. Une fiche citée manque au dépôt : `legal/piece_thread-94_email-377.md` (annexe 6 ; objection O27).

## Revenir à la v1

- **La consulter :** ouvrir ce dossier.
- **Rétablir une section dans son état v1 :** copier le fichier de `versions/v1/blocs/` dans `blocs/`, puis enregistrer ce rétablissement comme un nouveau commit, inscrit au journal.
