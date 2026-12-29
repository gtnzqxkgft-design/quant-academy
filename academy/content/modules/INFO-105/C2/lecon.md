## Le jour où tout s'est décalé {#S1}

:::presentation
Un prix sans date ne veut rien dire. Ici, tu changes le rythme d'une série, tu fais glisser une fenêtre, tu rapproches deux marchés qui n'ont pas les mêmes jours fériés. Une question revient partout : à cette date, le savait-on déjà ?
:::

:::objectifs
- Passer du jour au mois avec le bon geste.
- Calculer une statistique sur les derniers jours.
- Rapprocher deux séries par leurs dates.
- N'utiliser que l'information déjà connue.
:::

## Changer de rythme {#S2}

:::definition id=def-resample titre="Regrouper par période"
`s.resample('ME')` fait un paquet par mois. On ajoute le geste : `last()` pour un prix, `sum()` pour un volume, `mean()` pour une température. `'W'` donne la semaine, `'YE'` l'année.
:::

:::point id=P1 type=nombre reponse="150"
Le 30 janvier, on échange 100 actions. Le 31, on en échange 50. Quel volume `resample('ME').sum()` donne-t-il pour janvier ?
:::

## Une fenêtre qui glisse {#S3}

:::definition id=def-rolling titre="Fenêtre glissante"
`s.rolling(n)` regarde les $n$ dernières valeurs, jour après jour. On ajoute un geste : `mean()`, `std()`, `max()`. Les $n - 1$ premières cases restent vides.
:::

:::propriete id=prop-glisse titre="Mettre à jour une moyenne"
Quand $a$ sort de la fenêtre et que $b$ y entre, la moyenne change de $\frac{b - a}{n}$.
:::

:::demonstration de=prop-glisse
La somme de la fenêtre perd $a$ et gagne $b$ : elle change de $b - a$. La moyenne est cette somme divisée par $n$, donc elle change de $\frac{b - a}{n}$.
:::

:::point id=P2 type=nombre reponse="9"
Une série vaut 3, 6, 9, 12. Que vaut la dernière case de `rolling(3).mean()` ?
:::

## Deux calendriers {#S4}

:::propriete id=met-aligner titre="Rapprocher deux séries"
`pd.concat([a, b], axis=1)` met deux séries côte à côte d'après leurs étiquettes. Une date absente d'un côté laisse un trou. `dropna()` garde les dates communes. On calcule les rendements ensuite.
:::

:::point id=P3 type=nombre reponse="2"
Paris a un prix lundi et mercredi. New York a un prix lundi, mardi et mercredi. Combien de jours communs ?
:::

## Ce que l'on savait à cette heure {#S5}

:::definition id=def-asof titre="Le dernier connu"
`pd.merge_asof(a, b, on='h')` donne à chaque ligne de `a` la dernière ligne de `b` dont l'heure n'est pas plus tard. Les deux tables doivent être triées selon `h`.
:::

:::attention
Une fenêtre centrée, une moyenne du mois en cours, un maximum de la journée : ces trois nombres utilisent l'avenir si on s'en sert trop tôt.
:::

:::point id=P4 type=nombre reponse="52"
Des prix sont notés à 9 h (50), à 10 h (52) et à 12 h (55). Quel est le dernier prix connu à 11 h ?
:::

## Comme un quant {#S6}

:::exemple titre="Paris et New York"
Tu veux mesurer le lien entre deux indices quotidiens. Que fais-tu ?

--- solution ---

Je trie les deux séries et je les rapproche par date. Je garde les dates communes, je compte celles que j'ai retirées, puis je calcule les rendements. Comme Paris ferme avant New York, je compare aussi Paris au jour précédent de New York.
:::

:::methode titre="Avant de croire une série"
1. Dates triées, sans doublon, avec un fuseau connu.
2. Un rythme choisi, et le bon geste pour chaque colonne.
3. Des fenêtres qui ne regardent que le passé.
4. Un rapprochement par date, avec le nombre de jours perdus.
5. Pour chaque colonne : à quelle heure est-elle connue ?
:::

**Ton tour.** Prends deux séries de ton choix et compte les dates qui n'existent que d'un côté. Cherche pourquoi.

## Récapitulatif {#S7}

:::resume
- `resample`, puis `last`, `sum` ou `mean`.
- `rolling(n)` : les $n$ derniers jours, et rien d'autre.
- `concat` par étiquette, `dropna`, puis les rendements.
- `merge_asof` : le dernier connu, jamais le suivant.
- Même date ne veut pas dire même moment.
:::

:::references
- [pandas-10-minutes] couvre : les séries de dates et `resample` ; en anglais.
- [python-tutoriel-fr] couvre : les listes et les fonctions utilisées ici.
:::
