## Avant d'appuyer sur « lancer » {#S1}

:::presentation
Un entraînement peut échouer avant la première seconde, faute de place, ou durer trois mois de plus que promis. Quelques multiplications permettent de le savoir avant. Tu comptes les poids d'un transformeur, puis sa mémoire, ses opérations et ses jours. Tu apprends aussi où ces règles cessent d'être bonnes.
:::

:::objectifs
- Compter les paramètres d'un transformeur couche par couche.
- Estimer la mémoire pour l'entraîner et pour le servir.
- Compter ses opérations par jeton, et dire quand la règle échoue.
- Passer d'un nombre d'opérations à un nombre de jours.
:::

## Compter les poids {#S2}

:::definition id=def-couche titre="Les matrices d'une couche"
Un paramètre, ou poids, est un nombre que l'entraînement règle. La largeur $d$ est la longueur du vecteur de chaque jeton. Dans la couche étudiée ici, l'attention a quatre matrices de $d$ sur $d$ : questions, clés, valeurs, sortie. Le bloc dense en a deux : de $d$ vers $4d$, puis de $4d$ vers $d$.
:::

:::propriete id=prop-douze titre="Douze fois le carré de la largeur"
Sans les biais ni la normalisation, une telle couche a $12d^2$ poids. Avec $n$ couches et une seule table de $V$ jetons, le modèle en a $12nd^2 + Vd$.
:::

:::demonstration de=prop-douze
L'attention compte $4 \times d \times d = 4d^2$ poids. Avec $h$ têtes de largeur $d/h$, chaque matrice de $d$ sur $d$ est seulement découpée en $h$ morceaux : $h \times d \times d/h = d^2$. Le bloc dense compte $d \times 4d + 4d \times d = 8d^2$ poids. La somme fait $12d^2$ par couche. La table contient un vecteur de longueur $d$ pour chacun des $V$ jetons, et on ne la compte qu'une fois.
:::

:::attention
La table pèse $\frac{Vd}{12nd^2} = \frac{V}{12nd}$ fois les couches. La règle $12nd^2$ seule suffit donc quand $12nd$ est très grand devant $V$. Elle échoue quand $12nd$ est comparable à $V$, ou plus petit.

Deux cas inventés, avec 50 000 jetons. Pour 2 couches de largeur 100, $12nd = 2\,400$ : la table contient environ 95 % des poids. Pour 100 couches de largeur 1 000, $12nd = 1\,200\,000$ : elle n'en contient qu'environ 4 %.
:::

:::point id=P1 type=nombre reponse="30000"
Une couche a une largeur de 50, quatre matrices d'attention et un bloc dense de largeur cachée 4 fois plus grande. Combien de poids, sans les biais ?
:::

## La mémoire de chaque poids {#S3}

Un bit est un 0 ou un 1. Huit bits font un octet. Un nombre en 32 bits prend donc 4 octets, et un nombre en 16 bits en prend 2.

:::definition id=def-optimiseur titre="Ce que garde l'optimiseur"
L'optimiseur est la règle qui corrige les poids. Celui de nos exercices garde deux nombres par poids, d'un pas à l'autre : une moyenne des gradients récents, et une moyenne de leurs carrés.
:::

:::methode titre="Estimer la mémoire"
1. Pour entraîner : le poids, son gradient et les deux moyennes, soit quatre nombres par poids. Tout en 32 bits, cela fait 16 octets.
2. Ajoute les résultats intermédiaires de l'aller, gardés pour le retour : passages du lot × longueur × couches × $k \times d$ × octets. Le nombre $k$ compte les vecteurs de longueur $d$ gardés par couche et par jeton.
3. Si le code garde aussi les scores, ajoute : passages × couches × têtes × longueur² × octets.
4. Pour servir : les poids, plus le cache. Chaque couche garde une clé et une valeur par jeton, soit $2nd$ nombres par jeton lu.
:::

Le nombre $k$ dépend du code. Dans nos exercices, on prend $k = 10$ : l'entrée de l'attention, la question, la clé, la valeur, le mélange des valeurs, l'entrée du bloc dense, et sa couche cachée, qui compte pour 4. Un code qui garde d'autres étapes a un $k$ plus grand. Un code qui en recalcule une partie au retour a un $k$ plus petit.

:::exemple titre="Les résultats de l'aller peuvent dépasser les poids"
Modèle inventé : 10 couches, largeur 1 000, 10 têtes, tout en 32 bits. Le lot contient 8 passages de 1 000 jetons. On néglige la table. Combien de mémoire ?

--- solution ---

Les poids : $12 \times 10 \times 1\,000^2 = 120$ millions, à 16 octets, soit 1,92 Go.

Un jeton garde $10 \times 10 \times 1\,000 \times 4 = 400\,000$ octets. Pour 8 000 jetons : 3,2 Go.

Les scores, si le code les garde : $8 \times 10 \times 10 \times 1\,000^2 \times 4$ octets, soit encore 3,2 Go.

Le total passe de 1,92 à 8,32 Go. Ici, le lot décide plus que les poids. C'est un ordre de grandeur : un court essai donne la vraie valeur.
:::

Un nombre court perd les petites corrections. La calculette à trois chiffres des cartes est une image, en base 10. La machine compte en base 2, avec plus de chiffres, mais le principe est le même. Les formats usuels en 16 et 32 bits gardent un nombre à peu près fixe de chiffres **significatifs**, comptés à partir du premier chiffre non nul.

L'arrondi est donc relatif au poids. Avec trois chiffres, 0,001 se perd à côté de 1, car 1,001 redevient 1,00. À côté de 0,001, la même correction compte : on obtient 0,002. Il n'y a pas de seuil fixe : tout dépend du rapport entre la correction et le poids.

Si l'on calcule en 16 bits, on garde souvent une copie des poids en 32 bits. Dans ce cas, la mémoire par poids vaut $2 + 2 + 4 + 8 = 16$ octets : autant que tout en 32 bits. Les résultats de l'aller, eux, prennent deux fois moins de place en 16 bits.

:::point id=P2 type=nombre reponse="64" unite="Go"
Un modèle inventé a 4 milliards de poids. On l'entraîne tout en 32 bits, avec un optimiseur à deux moyennes. Combien de Go, sans les résultats de l'aller ?
:::

## Les opérations d'un jeton {#S4}

:::propriete id=prop-six titre="Six opérations par poids"
Pour les produits avec les matrices de poids, lire un jeton demande environ 2 opérations par poids. Apprendre de ce jeton en demande environ 6.
:::

:::demonstration de=prop-six
Prenons une matrice qui lit $a$ nombres et en écrit $b$. Elle a $ab$ poids. On compte une addition par multiplication.

À l'aller, chacune des $b$ sorties demande $a$ multiplications et $a$ additions : $2ab$ opérations.

Au retour, il faut d'abord transmettre l'erreur aux $a$ entrées. Chacune demande $b$ multiplications et $b$ additions : $2ab$. Il faut ensuite la correction de chaque poids : une multiplication, puis une addition au total du lot, soit encore $2ab$.

Le tout fait $6ab$ opérations pour $ab$ poids.
:::

:::propriete id=prop-scores titre="Ce que la règle oublie"
Dans une couche, un jeton qui en regarde $T$ demande aussi environ $4dT$ opérations à l'aller : $2dT$ pour les scores, $2dT$ pour mélanger les valeurs. Ce coût égale celui des poids, $24d^2$, quand $T = 6d$.
:::

:::attention
Pour une largeur de 500, l'égalité arrive à 3 000 jetons regardés. À 9 000, les scores coûtent trois fois les poids, et la règle par poids ne donne plus qu'un quart du total.
:::

:::point id=P3 type=nombre reponse="60"
Un modèle inventé a 10 milliards de poids. Avec la règle par poids, combien de milliards d'opérations pour l'entraîner sur un jeton ?
:::

## Du compte au calendrier {#S5}

:::definition id=def-petaflop titre="Le pétaflop-jour"
Un pétaflop par seconde vaut $10^{15}$ opérations par seconde. Un pétaflop-jour est ce que l'on calcule à cette vitesse en un jour : $10^{15} \times 86\,400 = 8{,}64 \times 10^{19}$ opérations.
:::

Refaisons le compte de GPT-3 à partir de son article. Il annonce 96 couches, une largeur de 12 288, 174,6 milliards de poids en annexe et 300 milliards de jetons.

:::python
```python
d, couches = 12288, 96
total = 174.6e9
poids = couches * 12 * d**2
print(f'couches : {poids / 1e9:.1f} milliards')
print(f'manque : {(total - poids) / d:.0f} lignes')
calcul = 6 * total * 300e9
print(f'calcul : {calcul:.2e} opérations')
pfj = calcul / 8.64e19
print(f'pétaflops-jours : {pfj:.1f}')
```
:::

Les couches donnent 173,9 milliards. Ce qui manque fait environ 53 000 lignes de largeur $d$ : l'ordre de grandeur d'une table de vocabulaire et de positions. Le calcul donne $3{,}14 \times 10^{23}$ opérations, soit environ 3 640 pétaflops-jours, comme dans l'article.

Cet accord dit que notre formule et le tableau comptent la même chose. Il ne dit pas combien de temps les machines ont tourné.

:::methode titre="Passer aux jours"
1. Compte les opérations : 6 × poids × jetons, si le contexte n'est pas trop long.
2. Convertis en pétaflops-jours.
3. Multiplie la vitesse annoncée des cartes par la part utile, mesurée sur un court essai.
4. Divise, puis ajoute une place pour les arrêts.
:::

:::point id=P4 type=nombre reponse="50" unite="jours"
Un compte de 500 pétaflops-jours. 20 cartes annoncent un pétaflop par seconde chacune, et sont utilisées à 50 %. Combien de jours ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Peut-on entraîner ce modèle chez nous ? »"
Cas inventé : 24 couches, largeur 2 000, 16 têtes, 50 000 jetons de vocabulaire, tout en 32 bits. Il doit lire 500 milliards de jetons. Tu as 4 cartes de 24 Go, d'un pétaflop par seconde, utilisées à 40 %.

--- solution ---

**Les poids.** $12 \times 24 \times 2\,000^2$ font 1,15 milliard, plus 0,1 pour la table, soit 1,25 milliard. À 16 octets par poids : 20 Go. Si chaque carte garde un modèle entier, il reste 4 Go pour les résultats de l'aller.

**Les 4 Go suffisent-ils ?** Avec $k = 10$, un jeton garde $24 \times 10 \times 2\,000 \times 4 = 1{,}92$ million d'octets.

- Un passage de 2 000 jetons prend 3,84 Go : cela tient à peine. Si le code garde les scores, il faut ajouter $24 \times 16 \times 2\,000^2 \times 4$ octets, soit 6,1 Go : cela ne tient plus.
- Deux passages de 500 jetons prennent 1,92 Go, plus 0,77 Go de scores, soit 2,7 Go : cela tient, avec une marge.

**Le calcul.** $6 \times 1{,}25 \times 10^9 \times 5 \times 10^{11} = 3{,}75 \times 10^{21}$ opérations, soit environ 43 pétaflops-jours. À 1,6 pétaflop par seconde utile, cela fait 27 jours.

À dire en deux phrases : « Oui, en environ quatre semaines, avec des passages courts : deux fois 500 jetons par carte tiennent, un passage de 2 000 déborde si les scores sont gardés. Je le vérifie par un essai d'une heure avant de promettre une date. »
:::

## Récapitulatif {#S7}

:::resume
- Une couche classique a $12d^2$ poids.
- Entraîner garde quatre nombres par poids, plus les résultats de l'aller.
- Une correction trop petite se perd.
- Servir demande les poids, plus un cache qui grandit.
- Un jeton coûte 2 opérations par poids à lire, 6 pour apprendre.
- Cette règle échoue quand le contexte approche $6d$.
- La durée dépend de la vitesse obtenue.
:::

:::references
- [brown-2020] couvre : les tailles de GPT-3, son nombre de jetons et le calcul dépensé (tableaux 2.1 et D.1). En anglais.
- [arxiv-attention] couvre : l'architecture du transformeur, dont on compte ici les matrices. En anglais.
:::
