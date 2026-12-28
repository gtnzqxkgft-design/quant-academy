## Le bilan qui boite {#S1}

:::presentation
Le bilan prévu referme le modèle : il rassemble ce que les autres états ont calculé, et vérifie que rien ne s'est perdu. S'il ne s'équilibre pas, l'écart est un indice. Ce chapitre apprend à le construire, à lire l'écart, et à repérer les erreurs qu'il ne montre pas.
:::

:::objectifs
- Construire le bilan prévu à partir du résultat, de la caisse et de la dette.
- Lire un écart : sa première année, sa forme, son montant et sa moitié.
- Ajouter des tests de vraisemblance.
- Suivre une opération à travers les trois états.
:::

Orvaline est une entreprise fictive. Tous les montants sont en millions d'euros.

## Construire le bilan {#S2}

:::definition id=def-prevu titre="Le bilan prévu"
Chaque ligne part de la clôture précédente, ou reprend un calcul déjà fait :

- immobilisations nettes = ouverture + achats − dotations ;
- BFR = jours de BFR × ventes ÷ 360 ;
- caisse = clôture du tableau de caisse ;
- dette = clôture de l'échéancier ;
- capitaux propres = ouverture + résultat net − dividendes.
:::

La caisse ne doit jamais se calculer par différence entre le passif et les autres actifs : le contrôle ne contrôlerait plus rien.

:::exemple titre="Orvaline, année 1"
Immobilisations $200$, achats $40$, dotations $30$. BFR $75$, caisse $10$, dette $160$. Capitaux propres $90$, résultat net $45$, pas de dividende.

--- solution ---
Immobilisations : $200 + 40 - 30 = 210$. Actif : $210 + 75 + 10 = 295$.

Capitaux propres : $90 + 45 = 135$. Passif : $160 + 135 = 295$. Écart nul.
:::

:::point id=P1 type=nombre reponse="515" unite="M€"
Immobilisations à l'ouverture : $500$ M€. Achats $60$, dotations $45$. Combien valent-elles à la clôture, en M€ ?
:::

## L'écart est un indice {#S3}

:::methode titre="Lire un écart"
1. Trouver la première année où il apparaît.
2. Calculer l'écart nouveau de chaque année.
3. Regarder sa forme : constant (une erreur unique), croissant (une erreur répétée), isolé (une case fausse au bilan).
4. Chercher une ligne qui vaut ce montant : elle est sans doute oubliée.
5. Chercher une ligne qui en vaut la moitié : son signe est sans doute inversé.
:::

:::attention
Deux erreurs peuvent se compenser une année. On vérifie toujours toutes les années.
:::

:::point id=P2 type=nombre reponse="18" unite="M€"
Un modèle affiche un écart de $36$ M€. Aucune ligne ne vaut $36$. Si un signe est inversé, quel montant faut-il chercher, en M€ ?
:::

## Ce que l'équilibre ne voit pas {#S4}

:::definition id=def-vraisemblance titre="Test de vraisemblance"
Un test qui compare un ratio du modèle à une valeur attendue : l'impôt divisé par le résultat avant impôt, le BFR en jours de ventes, la marge, les intérêts divisés par la dette d'ouverture. Il repère des erreurs que l'équilibre du bilan laisse passer.
:::

Une erreur dans le compte de résultat change la caisse et les capitaux propres du même montant : le bilan reste équilibré. L'équilibre dit que rien ne s'est perdu, pas que tout est juste.

:::point id=P3 type=nombre reponse="30" unite="%"
Un modèle affiche $40$ M€ de résultat avant impôt et $12$ M€ d'impôt. Quel taux applique-t-il, en % ?
:::

## Réparer un modèle {#S5}

:::methode titre="Réparer sans casser"
1. Ne rien taper : on répare une formule, jamais un résultat.
2. Réparer une seule erreur à la fois, puis relire l'écart de toutes les années.
3. Recopier la formule réparée sur toute la ligne.
4. Finir par les tests de vraisemblance.
:::

L'écart se teste avec une petite tolérance, par exemple `=ABS(C35-C38)<0,01`, car le tableur garde des différences minuscules, invisibles à l'écran.

## Une opération, trois états {#S6}

:::propriete id=prop-double titre="Toute opération a deux effets"
Une opération change au moins deux lignes du bilan, et laisse le total de l'actif égal au total du passif.
:::

:::exemple titre="Une machine financée par un emprunt"
Une société achète une machine de $100$ M€ avec un emprunt à $6$ %. Un an plus tard : dotation $10$, intérêts $6$, impôt $25$ %, aucun remboursement.

--- solution ---
Résultat net : $-(10 + 6) \times 0{,}75 = -12$ M€.

Caisse : $-12 + 10 = -2$ M€, l'emprunt ayant payé la machine.

Bilan : machine $+90$, caisse $-2$, soit $+88$ à l'actif. Dette $+100$, capitaux propres $-12$, soit $+88$ au passif.
:::

:::point id=P4 type=nombre reponse="0" unite="M€"
Une société paie comptant une machine de $80$ M€. De combien change le total de son actif ce jour-là, en M€ ?
:::

## Comme en entretien {#S7}

:::finance sans_donnees="entreprise fictive, pour montrer le geste"
En banque, un modèle passe de main en main. Celui qui le reçoit regarde d'abord la ligne d'écart, puis les ratios. Un écart signalé, avec sa piste et une échéance, inspire plus confiance qu'un équilibre obtenu par bouche-trou.
:::

:::resume
- Le bilan prévu ne contient que des liens.
- L'écart est un indice : première année, forme, montant, moitié.
- La caisse n'est jamais un bouche-trou.
- L'équilibre ne voit ni une mauvaise hypothèse, ni une erreur de résultat : on ajoute des tests de vraisemblance.
- Toute opération touche au moins deux lignes.
:::

:::references
- [icaew-modelling] couvre : les contrôles d'un modèle et la chasse aux erreurs ; en anglais.
- [vernimmen-feuilles] couvre : des exemples de plans financiers sur tableur.
- [openstax-finance] couvre : les liens entre les états financiers ; gratuit, en anglais.
:::
