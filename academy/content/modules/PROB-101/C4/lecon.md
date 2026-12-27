## Une information réduit l'univers {#S1}

:::presentation
Un modèle sonne l'alerte, un test est positif, un concurrent achète : à chaque instant, un quant apprend quelque chose et doit corriger ses probabilités. Ce chapitre donne la règle exacte pour le faire. Elle tient en trois gestes : réduire l'univers à ce qui reste possible, multiplier le long d'un chemin, additionner les chemins. Elle explique pourquoi un détecteur fiable à 99 % peut avoir tort presque à chaque fois, pourquoi deux prêts qui ne se connaissent pas tombent quand même ensemble, et pourquoi il vaut mieux changer de porte dans un jeu télévisé célèbre.
:::

:::objectifs
- Calculer $P(A \mid B)$ sur un tableau et avec la formule, sans le confondre avec $P(B \mid A)$.
- Construire un arbre, multiplier le long d'un chemin et additionner les chemins qui mènent au même résultat.
- Remonter d'un résultat à sa cause, en comptant sur $1\,000$ cas puis avec la formule de Bayes.
- Mettre à jour une probabilité avec deux informations de suite, de tête, en raisonnant en rapports.
- Tester si deux événements sont indépendants, et ne pas confondre « indépendants » avec « incompatibles ».
:::

Les fréquences du S&P 500 ont été calculées sur les cours de clôture de 2007 à 2013. Les alertes, tests médicaux, prêts, stratégies et entreprises sont des exemples fictifs, aux valeurs plausibles.

On lance deux dés équilibrés. La probabilité d'un double est $\dfrac{6}{36} = \dfrac16$. On t'apprend que la somme vaut au moins $10$. Les dés n'ont pas bougé, mais il ne reste que six couples possibles : $(4 ; 6)$, $(5 ; 5)$, $(5 ; 6)$, $(6 ; 4)$, $(6 ; 5)$ et $(6 ; 6)$. Deux sont des doubles : la probabilité devient $\dfrac26 = \dfrac13$. Une information enlève des issues, et on recompte parmi celles qui restent.

:::definition id=def-conditionnelle titre="Probabilité conditionnelle"
Soit $B$ un événement de probabilité non nulle. La probabilité de $A$ **sachant** $B$ est
$$P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}.$$
On ne garde que les cas où $B$ est réalisé, et on mesure la part de $A$ parmi eux. On trouve aussi, dans les manuels de lycée, la notation $P_B(A)$ : c'est le même nombre.
:::

:::exemple titre="Lire un tableau"
Un carnet d'opérations (exemple fictif) compte $150$ opérations avec un signal, dont $90$ gagnantes, et $350$ sans signal, dont $140$ gagnantes. Quelle est la probabilité qu'une opération soit gagnante, sachant que le signal était présent ? Et la probabilité que le signal ait été présent, sachant que l'opération a gagné ?

--- solution ---

1. Sachant le signal, le total devient $150$ : $\dfrac{90}{150} = 0{,}6$.
2. Sachant que l'opération a gagné, le total devient $90 + 140 = 230$ : $\dfrac{90}{230} \approx 0{,}39$.
3. Même numérateur, deux totaux, deux réponses.
:::

:::exemple titre="L'indice monte, et ton action ?"
Exemple fictif : l'indice monte $60$ % des jours ; l'indice et une action montent ensemble $45$ % des jours. L'indice monte aujourd'hui. Quelle est la probabilité que l'action monte ?

--- solution ---

1. On connaît $P(\text{indice}) = 0{,}6$ et $P(\text{indice} \cap \text{action}) = 0{,}45$.
2. $P(\text{action} \mid \text{indice}) = \dfrac{0{,}45}{0{,}6} = 0{,}75$.
3. Contrôle : on compte les mêmes jours dans un total plus petit, donc $0{,}75$ dépasse $0{,}45$.
:::

:::attention
$P(A \mid B)$ et $P(B \mid A)$ sont deux nombres différents. « $80$ % des grands gérants se lèvent tôt » (exemple fictif) ne dit pas que $80$ % des lève-tôt deviennent de grands gérants : les lève-tôt sont des millions.
:::

:::point id=P1 type=nombre reponse="0.25" forme=probabilite
Dans une équipe, $40$ % des personnes programment en Python, et $10$ % programment en Python et parlent allemand. Quelle est la probabilité qu'une personne parle allemand, sachant qu'elle programme en Python ?
:::

## L'arbre : multiplier puis additionner {#S2}

Quand une situation se déroule en étapes, on dessine un arbre. Chaque branche porte une probabilité **sachant** le chemin déjà parcouru, et les branches qui partent d'un même point totalisent $1$.

:::propriete id=prop-chemin titre="Un chemin est un produit"
Si $P(B) \neq 0$, alors
$$P(A \cap B) = P(B) \times P(A \mid B).$$
:::

:::demonstration de=prop-chemin
**Idée.** C'est la définition, lue dans l'autre sens.

1. Par définition, $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$.
2. On multiplie les deux membres par $P(B)$, qui n'est pas nul : $P(A \cap B) = P(B) \times P(A \mid B)$.
:::

:::propriete id=prop-totales titre="Formule des probabilités totales"
Si $P(B)$ n'est ni $0$ ni $1$, alors pour tout événement $A$ :
$$P(A) = P(B)\,P(A \mid B) + P(\overline{B})\,P(A \mid \overline{B}).$$
Avec trois branches ou plus, on additionne de même un chemin par branche.
:::

:::demonstration de=prop-totales
**Idée.** Couper $A$ en deux morceaux faciles à calculer.

1. Quand $A$ se réalise, c'est soit avec $B$, soit sans $B$. Les événements $A \cap B$ et $A \cap \overline{B}$ sont incompatibles et forment $A$ à eux deux.
2. On peut donc additionner leurs probabilités : $P(A) = P(A \cap B) + P(A \cap \overline{B})$.
3. Chaque morceau est un chemin de l'arbre, donc un produit : $P(A \cap B) = P(B)\,P(A \mid B)$ et $P(A \cap \overline{B}) = P(\overline{B})\,P(A \mid \overline{B})$.
:::

:::exemple titre="Le jour des résultats"
Exemple fictif : les résultats d'une entreprise dépassent les attentes $60$ % du temps. L'action monte alors dans $70$ % des cas ; sinon, dans $20$ % des cas. Quelle est la probabilité qu'elle monte ?

--- solution ---

1. Bons résultats, puis hausse : $0{,}6 \times 0{,}7 = 0{,}42$.
2. Résultats décevants, puis hausse : $0{,}4 \times 0{,}2 = 0{,}08$.
3. Total : $0{,}42 + 0{,}08 = 0{,}5$.
4. Contrôle : le résultat est entre $0{,}2$ et $0{,}7$, comme tout mélange.
:::

:::exemple titre="Meilleure partout, moins bonne au total"
Exemple fictif. La stratégie A gagne $60$ % des jours calmes et $40$ % des jours agités ; la stratégie B, $55$ % et $35$ %. A joue $80$ % du temps les jours agités, B joue $80$ % du temps les jours calmes. Compare leurs taux de gain.

--- solution ---

1. A : $0{,}2 \times 0{,}6 + 0{,}8 \times 0{,}4 = 0{,}44$.
2. B : $0{,}8 \times 0{,}55 + 0{,}2 \times 0{,}35 = 0{,}51$.
3. B gagne plus souvent au total, alors qu'elle est moins bonne dans chaque situation : elle choisit des jours plus faciles. Un taux global mélange la performance et le choix des cas.
:::

:::point id=P2 type=nombre reponse="0.58" forme=probabilite
Une équipe joue $60$ % de ses matchs à domicile. Elle gagne $70$ % de ses matchs à domicile et $40$ % de ses matchs à l'extérieur. Quelle est la probabilité qu'elle gagne un match pris au hasard ?
:::

## Remonter l'arbre {#S3}

L'arbre va de la cause vers le résultat. Dans la vraie vie, on voit souvent le résultat et l'on cherche la cause : le test est positif, la personne est-elle malade ?

:::exemple titre="Compter sur 1 000 personnes"
Une maladie touche $2$ % des gens. Un test (fictif) est positif chez $95$ % des malades et chez $5$ % des personnes en bonne santé. Une personne prise au hasard a un test positif. Quelle est la probabilité qu'elle soit malade ?

--- solution ---

1. Sur $1\,000$ personnes, $20$ sont malades : $19$ ont un test positif.
2. $980$ sont en bonne santé : $49$ ont un test positif.
3. Parmi les $68$ tests positifs, $19$ viennent de malades : $\dfrac{19}{68} \approx 28$ %.
4. Le test se trompe rarement, mais il est appliqué à une foule de personnes en bonne santé. C'est l'effet du **taux de base**.
:::

:::propriete id=prop-bayes titre="Formule de Bayes"
Si $P(A)$ et $P(B)$ ne sont pas nulles :
$$P(B \mid A) = \dfrac{P(B)\,P(A \mid B)}{P(A)}.$$
Le dénominateur se calcule avec la formule des probabilités totales : le chemin voulu, divisé par la somme de tous les chemins qui mènent à $A$.
:::

:::demonstration de=prop-bayes
**Idée.** Un chemin de l'arbre est le même, qu'on le lise en partant de $B$ ou de $A$.

1. En partant de $B$ : $P(A \cap B) = P(B)\,P(A \mid B)$.
2. En partant de $A$ : $P(A \cap B) = P(A)\,P(B \mid A)$.
3. Les deux membres de droite sont donc égaux : $P(A)\,P(B \mid A) = P(B)\,P(A \mid B)$.
4. On divise par $P(A)$, qui n'est pas nul.
:::

:::exemple titre="Un signal de marché"
Exemple fictif. Une anomalie de prix existe à $5$ % des séances. Un signal la voit dans $80$ % des cas, et se déclenche à tort dans $10$ % des autres séances. Il vient de se déclencher. Quelle est la probabilité que l'anomalie soit réelle ?

--- solution ---

1. Anomalie et signal : $0{,}05 \times 0{,}8 = 0{,}04$.
2. Pas d'anomalie et signal : $0{,}95 \times 0{,}1 = 0{,}095$.
3. $\dfrac{0{,}04}{0{,}04 + 0{,}095} = \dfrac{0{,}04}{0{,}135} \approx 0{,}30$ : sept signaux sur dix sont faux.
:::

:::exemple titre="Deux signaux de suite, en rapports"
Une forte hausse a $1$ chance contre $4$ de se produire. Un signal est $3$ fois plus fréquent quand elle arrive. Il apparaît, puis un second du même type. Jour de forte hausse ou non, l'un ne change pas les chances de l'autre. Où en est-on ?

--- solution ---

1. Au départ, $1$ contre $4$ : $20$ %.
2. Le chemin « hausse » est multiplié par $3$ de plus que l'autre chemin : $3$ contre $4$, soit $\dfrac37 \approx 43$ %.
3. Encore $3$ fois : $9$ contre $4$, soit $\dfrac{9}{13} \approx 69$ %.
4. En rapports, une information de plus n'est qu'une multiplication de plus.
:::

Le programme suivant garde le même détecteur et change seulement la fréquence de départ.

:::python
```python
def apres_alerte(p, detecte, fausse):
    juste = p * detecte
    faux = (1 - p) * fausse
    return juste / (juste + faux)

for p in [0.001, 0.01, 0.1, 0.5]:
    print(p, round(apres_alerte(p, 0.8, 0.1), 3))
```

```sortie
0.001 0.008
0.01 0.075
0.1 0.471
0.5 0.889
```
:::

:::point id=P3 type=nombre reponse="1/3" forme=probabilite tolerance="0.005"
Parmi les candidats à un poste, $10$ % savent vraiment coder. Un test est réussi par $90$ % de ceux qui savent coder, et par $20$ % des autres. Un candidat a réussi le test. Quelle est la probabilité qu'il sache coder ? Donne une fraction ou arrondis au centième.
:::

## Sans lien, vraiment ? {#S4}

:::definition id=def-independance titre="Événements indépendants"
Deux événements $A$ et $B$ sont **indépendants** si
$$P(A \cap B) = P(A) \times P(B).$$
Quand $P(B) \neq 0$, cela revient à dire que $P(A \mid B) = P(A)$ : savoir que $B$ est réalisé ne change rien à la probabilité de $A$.
:::

:::exemple titre="Le même dé, deux réponses"
On lance un dé équilibré. « Pair » et « au moins $5$ » sont-ils indépendants ? Et « impair » et « au plus $3$ » ?

--- solution ---

1. Pair et au moins $5$ : seul le $6$ convient, probabilité $\dfrac16$. Le produit vaut $\dfrac12 \times \dfrac13 = \dfrac16$ : ils sont indépendants.
2. Impair et au plus $3$ : $1$ et $3$ conviennent, probabilité $\dfrac13$. Le produit vaut $\dfrac12 \times \dfrac12 = \dfrac14$ : ils sont liés.
3. L'intuition ne suffit pas : il faut calculer les deux membres.
:::

:::attention
**Incompatibles** et **indépendants** ne veulent pas dire la même chose. Deux événements incompatibles ne se produisent jamais ensemble : si l'un est réalisé, l'autre devient impossible, ils sont donc très liés. Pour des incompatibles, on additionne ; pour des indépendants, on multiplie.
:::

:::finance faits="sp500_2007_2013_hausse_pct,sp500_hausse_sachant_hausse_pct,sp500_hausse_sachant_sans_hausse_pct,sp500_grand_sachant_grand_pct,sp500_grand_sachant_calme_pct"
De 2007 à 2013, le S&P 500 a monté lors de 54,74 % des séances. Après une séance de hausse, cette fréquence valait 52,65 % ; après une séance sans hausse, 57,21 %. La veille ne dit presque rien du sens du lendemain. La **taille** des mouvements, elle, a de la mémoire : une séance où l'indice bougeait de plus de 2 % était suivie d'une autre dans 24,64 % des cas, contre 10,26 % après une séance plus calme. La direction se prévoit mal, l'agitation se regroupe. Cette période contient la crise de 2008 ; ce sont des fréquences observées, pas des probabilités pour demain.
:::

:::exemple titre="Deux prêts, une même tempête"
Exemple fictif. Une année sur dix est une récession : un prêt fait alors défaut avec une probabilité de $23$ %, contre $3$ % les autres années. Une fois l'année connue, les prêts ne s'influencent pas. Compare la probabilité que deux prêts fassent défaut la même année avec le produit de leurs probabilités.

--- solution ---

1. Un prêt : $0{,}1 \times 0{,}23 + 0{,}9 \times 0{,}03 = 0{,}05$.
2. S'ils étaient indépendants, les deux échoueraient avec une probabilité de $0{,}05^2 = 0{,}0025$, soit $0{,}25$ %.
3. En réalité : $0{,}1 \times 0{,}23^2 + 0{,}9 \times 0{,}03^2 = 0{,}0061$, soit $0{,}61$ %, plus du double.
4. Les prêts ne se parlent pas, mais ils vivent la même récession : une cause commune les lie.
:::

:::point id=P4 type=nombre reponse="0.35" forme=probabilite
Deux événements $A$ et $B$ sont indépendants. On sait que $P(A) = 0{,}2$ et $P(A \cap B) = 0{,}07$. Calcule $P(B)$.
:::

## Comme en entretien {#S5}

Ces questions sont courtes et leur réponse surprend. Elles se résolvent toutes avec les gestes du chapitre : dire précisément ce qu'on sait, puis compter ce qui reste.

:::exemple titre="Changer de porte"
Une voiture est cachée derrière l'une de trois portes. Tu en choisis une. L'animateur, qui sait où est la voiture, ouvre une autre porte, vide, et te propose de changer. Faut-il accepter ?

--- solution ---

1. **Comment y penser.** Suis ton premier choix, pas les portes. Il est bon une fois sur trois.
2. S'il était bon, changer perd. S'il était mauvais, l'animateur a été obligé d'ouvrir l'autre porte vide, et changer gagne à coup sûr.
3. Changer gagne donc deux fois sur trois. L'animateur ne t'a rien appris sur ta porte ; il t'en a appris beaucoup sur l'autre.
:::

:::exemple titre="À partir de combien de piles faut-il douter ?"
Un sac contient $99$ pièces équilibrées et une pièce à deux côtés pile. Tu en prends une au hasard. Combien de piles de suite faut-il pour que la pièce truquée devienne l'explication la plus probable ?

--- solution ---

1. **Comment y penser.** Au départ, $1$ contre $99$. Chaque pile est deux fois plus fréquent avec la pièce truquée : le rapport double.
2. Après six piles : $64$ contre $99$. Après sept : $128$ contre $99$.
3. Il en faut sept, et la pièce truquée n'a encore que $\dfrac{128}{227} \approx 56$ % de chances. Plus une explication est rare au départ, plus il faut de preuves pour y croire.
:::

:::resume
- $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$ : l'information devient le nouveau total. $P(A \mid B)$ et $P(B \mid A)$ sont deux nombres différents.
- Dans un arbre, on multiplie le long d'un chemin et on additionne les chemins : $P(A) = P(B)\,P(A \mid B) + P(\overline{B})\,P(A \mid \overline{B})$.
- Pour remonter du résultat à la cause, compter sur $1\,000$ cas, ou diviser le chemin voulu par la somme des chemins possibles : c'est la formule de Bayes.
- Quand un événement est rare, la plupart des alertes sont fausses, même avec un bon détecteur.
- En rapports, chaque information multiplie le rapport. Condition : que l'événement ait lieu ou non, elle ne dépend pas des informations précédentes.
- Indépendants : $P(A \cap B) = P(A) \times P(B)$. Ce n'est pas « incompatibles ». Une cause commune lie des événements qui ne s'influencent pas.
:::

:::references
- [mit-6-041] couvre : la probabilité conditionnelle, la formule de Bayes et l'indépendance ; en anglais.
- [bertsekas-tsitsiklis] couvre : le conditionnement, les probabilités totales, la formule de Bayes et l'indépendance, avec de nombreux exercices ; en anglais.
- [mit-18-05] couvre : les arbres, le taux de base et la mise à jour des probabilités en rapports ; en anglais.
:::
