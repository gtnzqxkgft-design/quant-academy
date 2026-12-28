## Vrai, faux, et rien d'autre {#S1}

:::presentation
« Tous les groupes ont été payés. » « Si le contrat est gros, il porte deux signatures. » « Il existe un modèle bon pour tous les marchés. » Ces phrases ont l'air simples, et l'on se trompe sur chacune d'elles. Dans ce chapitre, tu apprends à dire précisément ce qui trahit une phrase. C'est la grammaire des mathématiques, celle des contrats, et celle de toutes les démonstrations qui suivront.
:::

:::objectifs
- Dire quand une phrase en « et », « ou », « si… alors » est vraie ou fausse.
- Séparer une implication, sa réciproque et sa contraposée.
- Reconnaître une condition nécessaire, suffisante, ou les deux.
- Savoir si un cas suffit à trancher un « pour tout » ou un « il existe ».
- Écrire la négation d'une phrase, même à plusieurs étages.
- Expliquer ce que change l'ordre de « pour tout » et « il existe ».
:::

Le festival, ses contrats, ses employés et ses comptes sont des exemples fictifs. Les variations de l'indice S&P 500 sont réelles.

:::definition id=def-proposition titre="Proposition et négation"
Une **proposition** est une phrase qui est soit vraie, soit fausse, et jamais les deux. La **négation** de $P$, notée « non $P$ », est vraie quand $P$ est fausse, et fausse quand $P$ est vraie.
:::

« $91$ est un nombre premier » est une proposition : elle est fausse, car $91 = 7 \times 13$. « $x > 5$ » n'en est pas une tant que l'on ne sait pas qui est $x$ : c'est une phrase à trous, vraie pour certains $x$, fausse pour d'autres.

:::definition id=def-connecteurs titre="Et, ou"
« $P$ **et** $Q$ » est vraie quand les deux sont vraies. « $P$ **ou** $Q$ » est vraie quand l'une **au moins** est vraie : les deux ensemble conviennent. Dans des livres d'informatique, on rencontre les symboles $\land$ (et), $\lor$ (ou) et $\neg$ (non).
:::

:::propriete id=prop-et-ou titre="Nier un « et », nier un « ou »"
- La négation de « $P$ et $Q$ » est « non $P$ **ou** non $Q$ ».
- La négation de « $P$ ou $Q$ » est « non $P$ **et** non $Q$ ».
:::

Un contrat promet une chambre et un repas. S'il est rompu, il manque la chambre ou le repas, peut-être les deux. On ne peut pas en dire plus.

:::attention
**Un contraire ne laisse aucun trou.** Le contraire de « $n \geq 5$ et $n \leq 9$ » n'est pas « $n < 5$ et $n > 9$ » : aucun nombre ne vérifie cette seconde phrase. C'est « $n < 5$ **ou** $n > 9$ ». Pour tout $n$, une phrase et sa négation doivent se partager le travail : l'une des deux est vraie, et une seule.
:::

:::point id=P1 type=nombre reponse="7"
Parmi les entiers de $1$ à $20$, combien rendent **fausse** la phrase « $n$ est pair ou $n \leq 6$ » ?
:::

## La promesse et ce qui la trahit {#S2}

:::definition id=def-implication titre="Implication"
$P \Rightarrow Q$ se lit « si $P$, alors $Q$ », ou « $P$ entraîne $Q$ ». $P$ est l'**hypothèse**, $Q$ la **conclusion**. Elle est fausse dans un seul cas : $P$ vraie et $Q$ fausse. Dans les trois autres cas, elle est vraie.
:::

« S'il pleut, le concert a lieu sous le chapiteau. » Un soir de ciel sec, l'organisatrice fait ce qu'elle veut : elle n'a rien promis. C'est pourquoi une implication dont l'hypothèse est fausse compte comme vraie. « Si $2 > 5$, alors $1 = 3$ » est une phrase vraie, et sans intérêt.

:::definition id=def-reciproque titre="Réciproque et contraposée"
La **réciproque** de $P \Rightarrow Q$ est $Q \Rightarrow P$. Sa **contraposée** est $\text{non } Q \Rightarrow \text{non } P$.
:::

:::propriete id=prop-contraposee titre="La contraposée dit la même chose"
Une implication et sa contraposée sont vraies ensemble ou fausses ensemble. La réciproque, elle, peut être fausse alors que l'implication est vraie.
:::

:::demonstration de=prop-contraposee
$P \Rightarrow Q$ est fausse seulement quand $P$ est vraie et $Q$ fausse. La contraposée est fausse seulement quand « non $Q$ » est vraie et « non $P$ » fausse, c'est-à-dire quand $Q$ est fausse et $P$ vraie. C'est le même cas : les deux phrases ont donc toujours la même valeur. Pour la réciproque, un exemple suffit : « si $x > 2$, alors $x^2 > 4$ » est vraie pour tout réel $x$, et sa réciproque est fausse pour $x = -3$.
:::

:::exemple titre="Quelles chemises ouvrir ?"
Règle : si un contrat dépasse $10\,000$ €, alors il porte deux signatures. Chaque chemise fermée ne montre qu'un renseignement. Lesquelles peuvent cacher une faute ?

--- solution ---

1. Une faute est un contrat de plus de $10\,000$ € avec une seule signature.
2. Une chemise qui montre un gros montant peut cacher une seule signature : on l'ouvre.
3. Une chemise qui montre une seule signature peut cacher un gros montant : on l'ouvre.
4. Un petit montant, ou deux signatures, ne peuvent pas cacher de faute : on les laisse fermées.
:::

:::definition id=def-equivalence titre="Suffisant, nécessaire, équivalent"
Si $P \Rightarrow Q$ est vraie, $P$ est une condition **suffisante** de $Q$, et $Q$ est une condition **nécessaire** de $P$. Si les deux sens sont vrais, $P$ et $Q$ sont **équivalentes** : on écrit $P \Leftrightarrow Q$, et on lit « $P$ si et seulement si $Q$ ».
:::

Pour un entier, être un multiple de $10$ suffit pour être pair. Ce n'est pas nécessaire : $4$ est pair. En revanche, « $x^2 = 9$ » et « $x = 3$ ou $x = -3$ » sont équivalentes.

:::point id=P2 type=ensemble forme=numeros reponse="{1 ; 4}"
Pour tout entier $n$, « si $n$ est un multiple de $15$, alors $n$ est un multiple de $5$ » est vraie. Lesquelles de ces phrases sont vraies, elles aussi, pour tout entier $n$ ?

1. Si $n$ n'est pas un multiple de $5$, alors $n$ n'est pas un multiple de $15$.
2. Si $n$ est un multiple de $5$, alors $n$ est un multiple de $15$.
3. Si $n$ n'est pas un multiple de $15$, alors $n$ n'est pas un multiple de $5$.
4. Il suffit que $n$ soit un multiple de $15$ pour qu'il soit un multiple de $5$.
5. Il faut que $n$ soit un multiple de $15$ pour qu'il soit un multiple de $5$.

Écris les numéros.
:::

## Pour tout, il existe {#S3}

:::definition id=def-quantificateurs titre="Les deux quantificateurs"
- $\forall x \in \mathbb{R}, P(x)$ se lit « pour tout réel $x$, $P(x)$ est vraie ».
- $\exists x \in \mathbb{R}, P(x)$ se lit « il existe un réel $x$ tel que $P(x)$ soit vraie ». Cela veut dire **au moins un**.
:::

L'ensemble compte autant que la phrase. « Il existe un réel dont le carré vaut $5$ » est vraie, grâce à $\sqrt{5}$. « Il existe un entier naturel dont le carré vaut $5$ » est fausse : $2^2 = 4$, $3^2 = 9$, et les suivants sont encore plus grands.

:::propriete id=prop-trancher titre="Quand un cas suffit"
- Un « pour tout » tombe avec **un** contre-exemple. Des exemples, même nombreux, ne le prouvent pas s'il reste des cas à voir.
- Un « il existe » est prouvé par **un** exemple. Des essais ratés ne le réfutent pas s'il reste des cas à voir.
:::

Le nombre $n^2 + n + 41$ est premier pour $n = 0, 1, 2, \dots, 39$. Quarante succès. Pour $n = 40$, il vaut $40 \times 41 + 41 = 41 \times 41$ : la formule tombe.

:::python
```python
def premier(v):
    d = range(2, v)
    return all(v % k != 0 for k in d)

# de n = 0 à n = 40
r = [premier(n*n + n + 41)
     for n in range(41)]
print(all(r[:40]))  # sans n = 40
print(all(r))       # avec n = 40
```
```sortie
True
False
```
:::

:::attention
**Un « tous » qui ne parle de personne.** « Toutes les plaintes de la nuit ont eu une réponse » est vraie quand il n'y a eu aucune plainte : on ne peut montrer aucune plainte sans réponse. Devant un « 100 % », demande de combien de cas il s'agit.
:::

:::propriete id=prop-negation titre="Nier une phrase"
- La négation de « pour tout $x$, $P(x)$ » est « il existe $x$ tel que non $P(x)$ ».
- La négation de « il existe $x$ tel que $P(x)$ » est « pour tout $x$, non $P(x)$ ».
- La négation de $P \Rightarrow Q$ est « $P$ **et** non $Q$ ».
:::

:::methode titre="Écrire une négation"
1. De gauche à droite, échange chaque « pour tout » avec un « il existe », et inversement.
2. Garde les domaines : « un concert d'au moins $200$ spectateurs » reste tel quel.
3. Nie la fin de la phrase.
4. Relis : ta phrase décrit-elle tous les cas qui trahissent celle de départ, et eux seuls ?
:::

:::exemple titre="Une promesse chiffrée"
Un concert de $n$ spectateurs a pour résultat $18n - 4\,060$ €. Promesse : « pour tout concert d'au moins $200$ spectateurs, le résultat est positif ou nul ». Est-elle tenue ?

--- solution ---

1. Négation : il existe un concert d'au moins $200$ spectateurs dont le résultat est strictement négatif.
2. $18n - 4\,060 < 0$ quand $n < \dfrac{4\,060}{18}$, soit $n \leq 225$ pour un entier.
3. $n = 225$ convient : le concert perd $10$ €. La promesse est fausse.
4. $n = 150$ ne prouvait rien : la promesse ne parle pas de ce concert.
:::

:::finance faits="sp500_var_2022_pct,sp500_var_2023_pct,sp500_var_2024_pct,sp500_var_2025_pct"
Hors dividendes, l'indice américain S&P 500 a varié de $-19{,}44$ % en 2022, $+24{,}23$ % en 2023, $+23{,}31$ % en 2024 et $+16{,}39$ % en 2025. « L'indice a monté chaque année de 2022 à 2025 » est fausse : 2022 est un contre-exemple. « L'indice n'a monté aucune de ces années » est fausse aussi. Le contraire exact de la première phrase est « il existe une année où l'indice n'a pas monté ».
:::

:::point id=P3 type=nombre reponse="26"
Le résultat d'un concert de $n$ spectateurs est $18n - 4\,060$ €. On promet : « à partir de $200$ spectateurs, le concert ne perd pas d'argent ». Combien de nombres de spectateurs trahissent cette promesse ?
:::

## Qui choisit en premier ? {#S4}

« Pour chaque concert, il existe un technicien présent » : le technicien peut changer d'un concert à l'autre. « Il existe un technicien présent à tous les concerts » : c'est le même partout.

:::propriete id=prop-ordre titre="L'ordre des quantificateurs"
« Il existe $y$ tel que, pour tout $x$, $P(x, y)$ » entraîne « pour tout $x$, il existe $y$ tel que $P(x, y)$ ». La réciproque est fausse en général. En revanche, on peut échanger deux « pour tout » voisins, ou deux « il existe » voisins.
:::

:::demonstration de=prop-ordre
Si un même $y$ convient à tous les $x$, alors, pour chaque $x$, il suffit de répondre par ce $y$. Pour la réciproque, un exemple suffit. Avec des réels et $P(x, y)$ : « $y > x$ », chaque $x$ a une réponse, $x + 1$. Mais aucun $y$ ne dépasse tous les réels, puisqu'il ne dépasse pas $y + 1$.
:::

On peut lire ces phrases comme un jeu. De gauche à droite, « pour tout $x$ » laisse l'adversaire choisir $x$, « il existe $y$ » te laisse choisir $y$. Répondre en second, c'est s'adapter ; parler en premier, c'est se protéger contre son pire choix.

:::exemple titre="Nier deux étages"
Nier « pour tout réel $x$, il existe un réel $y$ tel que $xy = 1$ », puis dire laquelle des deux phrases est vraie.

--- solution ---

1. « Pour tout $x$ » devient « il existe $x$ ». « Il existe $y$ » devient « pour tout $y$ ».
2. On nie la fin : $xy \neq 1$.
3. Négation : il existe un réel $x$ tel que, pour tout réel $y$, $xy \neq 1$.
4. $x = 0$ la rend vraie, car $0 \times y = 0$. La phrase de départ est donc fausse.
:::

:::finance sans_donnees="exemple fictif de clause bancaire"
Un contrat de prêt exige que, à tout moment, l'entreprise garde plus de $2$ M€ en banque. C'est un « pour tout ». Quatre relevés favorables, un par trimestre, ne prouvent pas que la clause est respectée entre deux dates. Un seul relevé défavorable prouve qu'elle est rompue. Un contrôle ponctuel sait trouver une faute ; il ne sait pas prouver son absence.
:::

:::point id=P4 type=nombre reponse="15"
Cinq techniciens se partagent quatre concerts. On sait qu'**aucun** technicien n'est présent à tous les concerts. On compte une présence chaque fois qu'un technicien est à un concert. Combien de présences y a-t-il au plus ?
:::

## Comme un quant {#S5}

Une bonne partie du métier consiste à traduire des phrases floues en phrases exactes, puis à chercher ce qui les trahirait.

:::methode titre="Quatre questions devant une phrase"
1. Est-ce un « pour tout », un « il existe », un « si… alors » ? Écris-la avec ces mots.
2. Qu'est-ce qui la trahirait, exactement ?
3. L'a-t-on confondue avec sa réciproque ?
4. S'il y a plusieurs étages, qui choisit en premier ?
:::

:::exemple titre="Un modèle bon pour tous les marchés"
Comparer « il existe un modèle bon pour tous les marchés » et « pour tout marché, il existe un bon modèle ».

--- solution ---

1. Première phrase : un seul modèle, le même partout. Elle entraîne la seconde.
2. Seconde phrase : le modèle peut changer à chaque marché.
3. Trois modèles, trois marchés, chaque modèle bon sur un seul marché, à chaque fois un autre : la seconde est vraie, la première est fausse.
4. En deux phrases : « Un modèle universel règle tous les marchés. Un bon modèle par marché ne donne pas de modèle universel. »
:::

:::resume
- Nier un « et » donne un « ou » ; nier un « ou » donne un « et ».
- $P \Rightarrow Q$ est fausse dans un seul cas : $P$ vraie et $Q$ fausse.
- La contraposée dit la même chose que l'implication ; la réciproque dit autre chose.
- $P$ suffit pour $Q$ ; $Q$ est nécessaire à $P$ ; les deux sens à la fois : équivalence.
- Un contre-exemple fait tomber un « pour tout » ; un exemple prouve un « il existe ».
- Pour nier : échanger chaque étage, garder les domaines, nier la fin.
- « Il existe… pour tout » est plus fort que « pour tout… il existe ».
:::

:::references
- [exo7-algebre] couvre : logique, connecteurs, quantificateurs, réciproque et contraposée ; en français.
- [lehman-mcs] couvre : propositions, implications et quantificateurs, avec beaucoup d'exemples ; en anglais.
:::
