## « Je veux de bonnes chaises, vite » {#S1}

:::presentation
Tu as besoin de quelque chose. Cinq entreprises peuvent te le vendre. Comment choisir, et surtout comment expliquer ton choix ? Ce chapitre t'apprend à écrire un besoin vérifiable, à préparer une grille avant de lire les offres, à noter un prix, et à tester si le gagnant tient. Les offres sont des exemples fictifs. L'histoire de l'avion ravitailleur est vraie. Les achats publics suivent des règles de droit précises : ce chapitre ne les remplace pas.
:::

:::objectifs
- Écrire une exigence que l'on peut vérifier.
- Pondérer des critères avant de lire les offres.
- Transformer un prix en note, et voir le défaut de la règle.
- Trouver le poids qui ferait changer le gagnant.
:::

## Un besoin que l'on peut vérifier {#S2}

:::definition id=def-besoin titre="Exigence vérifiable"
Une phrase avec **un nombre, une unité et une façon de mesurer**. Deux personnes qui la lisent doivent dire oui, ou non, ensemble. On distingue les exigences **éliminatoires**, qui ouvrent ou ferment la porte, et les **critères notés**, où plus vaut mieux.
:::

:::methode titre="Écrire le besoin"
- Regarde travailler ceux qui s'en serviront.
- Dis ce que la chose doit **faire**, pas comment elle est faite.
- Ajoute quoi, combien, pour quand, et comment on vérifie.
- Barre tout ce qui ne te ferait pas dire non.
:::

:::exemple titre="« Un emballage solide »"
Rends cette demande vérifiable.

--- solution ---

« Sur 50 verres lâchés d'un mètre, emballés, au moins 49 arrivent entiers. » On sait quoi faire, combien de fois, et quand s'arrêter. Et personne n'est obligé d'utiliser de la mousse.
:::

:::point id=P1 type=nombre reponse="5" unite="%"
Tu contrôles 5 000 pièces. 250 dépassent la limite demandée. Quel pourcentage est refusé ?
:::

## La grille, avant les offres {#S3}

:::definition id=def-grille titre="Grille pondérée"
Une liste de critères, un **poids** pour chacun, et un total de 100 %. On l'écrit, on la date, et **ensuite** on ouvre les offres. La note d'une offre est la somme de chaque note multipliée par son poids.
:::

:::exemple titre="L'avion à refaire"
En 2008, l'armée de l'air américaine choisit un avion ravitailleur. Le perdant proteste. Que retient l'organisme de contrôle ?

--- solution ---

Que des erreurs ont pu changer le résultat : une évaluation mal expliquée, des échanges inégaux avec les deux candidats, des calculs de coût à reprendre. Il recommande de rouvrir le marché. Il rejette aussi une partie des reproches. Il ne dit pas quel avion est le meilleur : ce n'était pas la question.
:::

:::point id=P2 type=nombre reponse="7.2" unite="sur 10"
La qualité pèse 60 %, le prix 40 %. Une offre a 8 en qualité et 6 en prix. Sa note totale ?
:::

## Transformer un prix en note {#S4}

:::propriete id=prop-prix titre="Deux règles pour noter un prix"
**En proportion** : note = $T \times \dfrac{p_{\min}}{p}$, avec $p$ ton prix, $p_{\min}$ le plus bas et $T$ la note maximale. **En ligne droite** : chaque euro de moins rapporte le même nombre de points, à partir d'un prix fixé d'avance.
:::

:::demonstration de=prop-prix
Avec la première règle, l'écart de points entre A et B vaut $T \times p_{\min} \times \left(\dfrac{1}{p_A} - \dfrac{1}{p_B}\right)$. Il dépend de $p_{\min}$, donc du prix d'un **troisième** candidat. S'il baisse, l'écart rétrécit, et la qualité peut faire passer B devant A. Avec la seconde règle, l'écart vaut $k \times (p_B - p_A)$ : personne d'autre n'y entre.
:::

:::attention
Enlève les offres **éliminées** avant de calculer les notes de prix. Un prix que tu ne peux pas acheter ne doit noter personne.
:::

:::point id=P3 type=nombre reponse="16" unite="sur 20"
Le prix le plus bas est 80 euros. Une offre coûte 100 euros. Sa note sur 20, en proportion ?
:::

## Le choix tient-il ? {#S5}

:::propriete id=prop-equilibre titre="Le poids d'équilibre"
A a $d$ points de **plus** que B en qualité, et $e$ points de **moins** en prix. Les deux sont à égalité quand la qualité pèse $\dfrac{e}{d+e}$. Au-dessus, A gagne.
:::

:::demonstration de=prop-equilibre
Soit $w$ le poids de la qualité. A gagne $w \times d$ et perd $(1-w) \times e$. À l'égalité, $w \times d = (1-w) \times e$, donc $w \times (d+e) = e$, et $w = \dfrac{e}{d+e}$.
:::

:::exemple titre="Secouer un résultat"
A mène de 0,2 point avec une qualité à 50 %. Que fais-tu avant d'annoncer ?

--- solution ---

Tu cherches le poids d'équilibre. S'il est à 48 %, ton choix dépend d'un nombre que tu as posé sans y penser : on en parle. S'il est à 20 %, A gagne presque partout : tu peux l'annoncer, et l'expliquer.
:::

:::point id=P4 type=nombre reponse="25" unite="%"
A a 3 points de plus que B en qualité, et 1 point de moins en prix. Quel poids de la qualité, en %, les met à égalité ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Pourquoi lui, et pas l'autre ? »"
Tu défends ton choix devant quelqu'un qui n'a pas vu la grille.

--- solution ---

« Il nous fallait des pièces en dix jours, sans défaut. Il est le seul des quatre à l'avoir prouvé à l'essai. Il coûte 4 % de plus, et il resterait premier même si le prix comptait deux fois plus. » Le besoin, la preuve, la faiblesse, la solidité.
:::

## Récapitulatif {#S7}

:::resume
- Une exigence a un nombre, une unité, une mesure.
- Des portes d'abord, des échelles ensuite.
- La grille s'écrit avant d'ouvrir les offres.
- Une règle de prix peut laisser un tiers décider.
- Cherche le poids qui change le gagnant.
:::

:::references
- [gao-kcx] couvre : la décision de 2008 et les reproches retenus.
- [gao-kcx-temoignage] couvre : le détail, et les reproches rejetés.
- [global-value-chain] couvre : le vocabulaire des achats.
:::
