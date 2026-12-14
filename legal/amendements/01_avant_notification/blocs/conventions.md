# Conventions de rédaction des blocs

*Version minimale du 23 novembre 2026. À lire avec `METHODE.md` avant de rédiger ou de modifier un bloc. Sauf mention contraire, les règles viennent des décisions du demandeur consignées au registre des précisions (numéro de l'entrée entre parenthèses). Une règle marquée **[proposition, non tranchée]** est une suggestion de Claude que le demandeur n'a pas adoptée : elle n'oblige pas et ne justifie aucune modification d'un bloc tant qu'elle n'est pas tranchée.*

## 1. Personnes et désignations

- **Le demandeur** : Louis-Philippe David. Ne jamais écrire « le défendeur » pour lui, sauf dans une citation de la requête de 2015.
- **Élise Ayoub** : « la défenderesse Élise Ayoub » à la première mention dans un bloc, puis « la défenderesse » ou « Élise Ayoub ». Pour ses actes et déclarations, son nom (P229).
- **Me Marie-Josée Ayoub** : « Me Marie-Josée Ayoub », puis « Me Ayoub ». Ne pas écrire « Mme Ayoub » (confusion avec Élise Ayoub) [proposition, non tranchée ; P422].
- **Règle par personne.** Me Ayoub n'a ni rédigé la requête de 2015 ni représenté sa sœur devant le tribunal (2013 à janvier 2016). Elle répond de ses propres écrits (courriel du 11 juin 2013 ; lettres de négociation de 2015), jamais de la requête ni de l'audience.
- Les enfants : Alexia, Nicolas.

## 2. Ce que le texte ne fait pas

- **Aucune qualification juridique ou morale.** Mots exclus du texte des blocs : « parjure », « calomnie », « mensonge », « manipulation », « tromperie », « gaslighting », « domination », « hostile », « agressif », « témérité », « chantage », « tricher », « mauvaise foi ». On décrit les actes et on juxtapose les pièces ; le tribunal conclut (P363, P365, P367, P386).
- **Pas de règle de droit affirmée sans validation.** Une référence législative ou jurisprudentielle n'entre dans un bloc que si elle est solide et utile ; sinon, en note, « à valider par un avocat » (P322).
- **Allégations de 2013 (décision du demandeur, P448).** Elles sont citées, et répétées chaque fois qu'une restriction des accès est exposée : l'objet de la demande n'est pas de récupérer la garde, mais d'exposer la situation qui a mené aux restrictions. À chaque mention : les mots exacts du courriel du 11 juin 2013 (`legal/piece_pdf-1.md`), leur autrice (Me Marie-Josée Ayoub) et leur destinataire (Élise Ayoub) ; le lien avec la restriction en cause ; le fait qu'elles n'ont été ni étayées ni retirées (aucune plainte, aucun signalement, aucune mesure de protection dans le plan). Ne pas plaider le fond au-delà de ces faits documentés. La proposition contraire de Claude (P438) est écartée.
- **« supervision » (décision du demandeur, P506, 8 décembre 2026).** Le mot est maintenu : la supervision est d'abord une mesure protectrice pour les enfants, qui dépend de leur situation, qu'elle soit ou non ordonnée par le tribunal. La proposition de Claude d'écrire « en présence de tiers » (P428) est écartée.
- **Ne pas raisonner sur la conduite attendue d'une victime (décision du demandeur, P505, 9 décembre 2026 ; art. 2858.1 C.c.Q.).** L'insincérité des allégations ne s'établit pas à partir de ce qu'une victime aurait normalement fait (quitter son conjoint, porter plainte, éviter les sorties avec lui), mais à partir de la contradiction entre les justifications formulées par les défenderesses et les décisions qu'elles cherchent à obtenir au nom de l'intérêt des enfants.
- **Pas de présomption légale** quant au régime de garde (P359) ; écrire « le poids du statu quo ».
- **Pas de reproche professionnel** aux tiers (psychologue, avocats du demandeur).

## 3. Dates et fenêtre de preuve

- Ce que la défenderesse savait s'apprécie **au 19 novembre 2015** (assermentation), pour les faits survenus depuis le départ du demandeur (23 février 2015) (P315).
- **Le 14 janvier 2016** (audience, jugement rendu en l'absence du demandeur) est une seconde date : celle de la présentation au tribunal (P370).
- Les écrits de 2016 et de 2020 **éclairent la conception**, ils ne prouvent pas les faits de 2015 (P358). À placer en note ou en annexe, sauf décision contraire.

## 4. Citations et pièces

- **Orthographe source**, sans correction ni « [sic] ». « […] » pour une coupure ; crochets pour un ajout éditorial.
- Toute citation doit se retrouver dans une fiche `piece_*.md` (`outils/verif_citations.py`). Une source hors corpus (courriel Gmail non versé, par exemple) est signalée en note.
- Pièces désignées par le chemin de leur fiche, entre accents graves : (`legal/piece_pdf-3.md`). Les cotes seront substituées à l'assemblage. Ne jamais recycler une cote.
- **Secret professionnel.** Les courriels du demandeur à ses avocats (Me Poirier, Me Pringle) ne sont pas cités sans sa décision de renoncer au secret. Renonciation décidée : courriel du 26 juin 2013 à Me Pringle (`legal/piece_thread-89_email-365.md`), dans tous les contextes (P511, 10 décembre 2026).
- **Négociation.** Les lettres « Sous toutes réserves » peuvent être citées dans les blocs, mais leur production reste à valider par un avocat (note dans le bloc).

## 5. Forme

- Phrases courtes ; un paragraphe numéroté = une idée.
- Concéder d'abord ce qui est exact, puis contester ce qui ne l'est pas.
- Présenter une inférence comme telle (« en découle par élimination », « le rapprochement repose sur… »).
- Les paragraphes de la requête de 2015 s'écrivent en toutes lettres (« paragraphe 20 de la requête ») ; les renvois internes passent par des étiquettes (`METHODE.md`, § 4).
- **Un fait par paragraphe (décision du demandeur, P461, 23 novembre 2026).** Chaque paragraphe numéroté énonce un seul fait (voir `legal/CLAUDE.md`, liste de faits, règle 1). La règle s'applique à tout bloc rédigé ou modifié à compter du 23 novembre 2026. Les blocs antérieurs seront découpés lors de la révision d'ensemble (objection O9).
- **Cotes (décision du demandeur, P467, 23 novembre 2026).** Les cotes de l'ancien régime (« P-__ », P113, cotes du dépôt de juillet) ne figurent pas dans le texte. Une pièce est désignée par le nom de sa fiche, qui sert de cote temporaire ; une pièce sans fiche, par son identifiant en base (Event, PhotoDocument). Les cotes de la requête de 2015 (P-2, P-4, P-5) restent, parce qu'elles sont citées. Les cotes définitives seront attribuées au bordereau à partir des noms de fiches, sans jamais recycler une cote du dépôt.
- **Critère de découpage (P468, 23 novembre 2026).** Un paragraphe est scindé si la défense pourrait en admettre une partie et en nier une autre. Types : fait (un par paragraphe), citation (non scindée, avec son attribution), raisonnement (une conclusion par paragraphe, qui renvoie aux faits), mixte (faits et conclusions séparés). On ne sépare jamais un fait de la précision qui le rend exact, une citation de son attribution, ni une concession de sa limite. Détail : `blocs/consignes/decoupage_01_essai.md`. Les blocs antérieurs au découpage sont archivés dans `blocs/archive/2026-11-23_avant_decoupage/`.
- **Rédaction des paragraphes découpés (P470, 23 novembre 2026).** Chaque paragraphe est une phrase complète (sujet et verbe ; les deux-points ne remplacent pas un verbe) ; aucun paragraphe ne commence par un connecteur ; aucun pronom ni démonstratif sans antécédent dans le paragraphe ; un renvoi seulement quand le fait visé n'est pas le paragraphe qui précède immédiatement ; un renvoi entrant n'est jamais redirigé vers d'autres paragraphes que ceux qu'il visait. Détail : `blocs/consignes/decoupage_01_essai.md`, « Règles de rédaction ».
- **Énumérations et thèses (P474-P475, 23 novembre 2026).** Une énumération d'actes de même nature, tirés de la même pièce ou de la même annexe, reste un seul paragraphe (« les repas, les bains, les couchers et les jeux ») ; on ne la scinde que si les sources, les dates ou les acteurs diffèrent. Une thèse en italique devient un paragraphe de conclusion placé après les faits qu'elle résume, et porte toujours un renvoi à ces faits (règle 7, reformulée le 5 décembre 2026 : voir ci-dessous). Un renvoi à une annexe passe par `{annexe:id}`, jamais par une cote écrite à la main (« annexes A-1 à A-4 »).
- **Les deux bornes du régime recherché (décision du demandeur, P504).** Chaque fois que le régime recherché par la partie adverse est évoqué, en nommer les deux bornes : plus qu'une fin de semaine sur deux pour le père, mais la garde à la mère avec des visites plusieurs fois par semaine.
- **Thèses (règle 7, P492, 5 décembre 2026).** La demande doit à la fois permettre au lecteur de vérifier chaque thèse et le conduire au raisonnement qui y mène ; l'un est au service de l'autre. Une thèse du demandeur s'écrit en italique et renvoie toujours aux faits qui la fondent. Dans une section longue, elle est annoncée en tête d'axe ou de section, avec renvoi vers l'avant, puis reprise en conclusion après les faits. L'annonce ne prétend rien démontrer : elle dit ce que le demandeur soutient et entreprend d'établir. La règle de 23 novembre (P474-P475) visait l'uniformité ; elle n'était pas une exigence du C.p.c.
- **Annexes : une copie de référence (décision du demandeur, P572, 14 décembre 2026).** La copie de référence des annexes est `blocs/annexes/`, que lit l'outil d'assemblage ; `annexes_axe4/` est figé (forme d'origine du 19 novembre 2026), sauf pour l'inventaire des courriels, qui n'existe que là. Avant de modifier une annexe de `blocs/annexes/`, sa version en vigueur est copiée dans `blocs/archive/<date>_<raison>/`. Une précision de détail proposée pour un axe va à l'annexe (P571).
