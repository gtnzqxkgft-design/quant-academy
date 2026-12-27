## Succès ou échec, encore et encore {#S1}

:::presentation
Un opérateur a gagné $60$ fois sur $100$. Une banque a vu $5$ prêts sur $100$ faire défaut. Une stratégie gagne $55$ jours sur $100$. À chaque fois, la même question : est-ce un vrai signal, ou juste le hasard ? La loi binomiale répond, car elle décrit exactement ce que le hasard seul sait faire. Tu vas la démontrer en comptant des chemins, trouver son centre et sa largeur en deux lignes, puis apprendre où elle cesse d'être vraie. C'est le premier vrai outil de tri d'un quant : il sert surtout à ne pas se raconter d'histoires.
:::

:::objectifs
- Reconnaître une loi binomiale et donner $n$ et $p$, ou dire quelle condition manque.
- Retrouver la formule $P(X = k)$ en comptant des trajets, et l'appliquer.
- Calculer une probabilité « au moins » ou « au plus », en passant par le contraire quand c'est plus court.
- Calculer $np$ et $\sqrt{np(1-p)}$, et mesurer un résultat en écarts-types.
- Prévoir l'effet d'un nombre d'épreuves plus grand, sur le nombre de succès et sur leur proportion.
- Repérer les situations où les épreuves sont liées ou choisies après coup.
:::

Les fréquences du S&P 500 ont été calculées sur les cours de clôture de 2007 à 2013. Les opérateurs, prêts, stratégies, compagnies et options sont des exemples fictifs.

:::definition id=def-binomiale titre="Loi binomiale"
On répète $n$ fois la même épreuve à deux issues, succès ou échec, avec la même probabilité de succès $p$, de façon indépendante. Le nombre $X$ de succès suit la **loi binomiale** de paramètres $n$ et $p$, notée $B(n ; p)$. Un « succès » est simplement l'événement que l'on compte.
:::

Trois conditions, à vérifier dans l'ordre : le nombre d'épreuves $n$ est fixé d'avance ; $p$ ne change pas ; une épreuve ne renseigne pas sur les autres.

:::exemple titre="Binomiale ou pas ?"
Dans chaque cas, le nombre décrit suit-il une loi binomiale ?

1. Le nombre de pièces défectueuses parmi $50$, avec $2$ % de risque chacune, sans lien.
2. Le nombre de cœurs parmi $5$ cartes distribuées d'un jeu de $52$.
3. Le nombre de lancers d'un dé jusqu'au premier $6$.

--- solution ---

1. Oui : $B(50 ; 0{,}02)$.
2. Non : les cartes ne sont pas remises, chaque carte distribuée change ce qui reste.
3. Non : le nombre d'épreuves n'est pas fixé, c'est lui que l'on compte.
:::

:::attention
Un sondage interroge des personnes différentes : en toute rigueur, les tirages sont liés. Mais avec $1\,000$ personnes sur $50$ millions, retirer les premières ne change presque rien à la proportion restante. On utilise la loi binomiale, et l'erreur est invisible.
:::

:::point id=P1 type=nombre reponse="0.6" forme=probabilite
Un livreur traverse $5$ carrefours. Chaque feu est vert avec une probabilité de $0{,}4$ et rouge sinon, sans lien entre eux. Le nombre $X$ de feux **rouges** suit une loi $B(5 ; p)$. Que vaut $p$ ?
:::

## Compter les chemins {#S2}

:::propriete id=prop-formule titre="Formule de la loi binomiale"
Si $X$ suit la loi $B(n ; p)$, alors pour tout entier $k$ de $0$ à $n$ :
$$P(X = k) = \binom nk\,p^k(1-p)^{n-k}.$$
:::

:::demonstration de=prop-formule
**Idée.** Tous les trajets qui contiennent le même nombre de succès ont la même probabilité : on en pèse un, puis on les compte.

1. Un trajet est une suite de $n$ résultats. S'il contient $k$ succès, il contient $n - k$ échecs. Les épreuves sont indépendantes : on multiplie le long du trajet, et on trouve $p^k(1-p)^{n-k}$, quel que soit l'ordre.
2. Un tel trajet est déterminé par la place de ses $k$ succès parmi $n$ épreuves : il y en a $\binom nk$.
3. Deux trajets différents ne se produisent jamais ensemble : on additionne leurs probabilités. On obtient $\binom nk$ fois le même nombre.
:::

:::exemple titre="Cinq prêts, deux défauts"
Chacun de $5$ prêts a $10$ % de risque de défaut, sans lien entre eux (exemple fictif). Quelle est la probabilité d'avoir exactement deux défauts ?

--- solution ---

1. Un trajet : $0{,}1^2 \times 0{,}9^3 = 0{,}01 \times 0{,}729 = 0{,}00729$.
2. Il y en a $\binom52 = 10$.
3. $P(X = 2) = 10 \times 0{,}00729 = 0{,}0729$.
:::

:::exemple titre="Au moins deux défauts sur dix"
Dix prêts, $5$ % de risque chacun, sans lien (exemple fictif). Quelle est la probabilité d'au moins deux défauts ?

--- solution ---

1. Le contraire de « au moins deux » est « zéro ou un ».
2. $P(X = 0) = 0{,}95^{10} \approx 0{,}599$ et $P(X = 1) = 10 \times 0{,}05 \times 0{,}95^9 \approx 0{,}315$.
3. $P(X \geq 2) \approx 1 - 0{,}599 - 0{,}315 = 0{,}086$.
:::

:::exemple titre="Un arbre de prix"
Un prix de $100$ € monte ou baisse de $10$ % à chaque étape, une fois sur deux, sans mémoire (exemple fictif). Quels sont les prix possibles après deux étapes, et leur moyenne ?

--- solution ---

1. $121$ €, $99$ € et $81$ €. Hausse puis baisse donne le même prix que baisse puis hausse : les trajets se rejoignent.
2. Nombre de trajets : $1$, $2$ et $1$ sur $4$.
3. Moyenne : $\dfrac{121 + 2 \times 99 + 81}{4} = \dfrac{400}{4} = 100$ €. Le prix ne bouge pas en moyenne, mais il se disperse.
4. Cet **arbre binomial** sert à évaluer des options : on calcule ce que l'option rapporte à chaque bout, puis on en prend l'espérance.
:::

:::python
```python
def trajets(n, k):
    c = 1
    for i in range(k):
        c = c * (n - i) / (i + 1)
    return c

def proba(n, p, k):
    return trajets(n, k) * p**k * (1 - p)**(n - k)

total = 0
for k in range(8, 11):
    total = total + proba(10, 0.5, k)
print(trajets(10, 8), round(total, 4))
```

```sortie
45.0 0.0547
```
:::

Le programme calcule $P(X \geq 8)$ pour $10$ lancers d'une pièce équilibrée : environ $5{,}5$ %. Huit piles sur dix, c'est peu fréquent, mais cela arrive une fois sur dix-huit.

:::point id=P2 type=nombre reponse="0.384" forme=probabilite
Un commercial appelle $3$ clients. Chacun répond avec une probabilité de $0{,}2$, sans lien entre eux (exemple fictif). Quelle est la probabilité qu'**exactement un** réponde ? Donne la valeur exacte.
:::

## Le centre et la largeur {#S3}

:::propriete id=prop-esperance titre="Espérance et écart-type d'une loi binomiale"
Si $X$ suit la loi $B(n ; p)$, alors
$$E(X) = np \quad \text{et} \quad V(X) = np(1-p),$$
$$\text{donc} \quad \sigma(X) = \sqrt{np(1-p)}.$$
:::

:::demonstration de=prop-esperance
**Idée.** Écrire $X$ comme une somme de compteurs, au lieu de manipuler des $\binom nk$.

1. Soit $X_i$ le compteur qui vaut $1$ si l'épreuve numéro $i$ réussit et $0$ sinon. Alors $X = X_1 + X_2 + \dots + X_n$.
2. $E(X_i) = 1 \times p + 0 \times (1-p) = p$. Par linéarité, $E(X) = np$.
3. Comme $X_i$ ne vaut que $0$ ou $1$, $X_i^2 = X_i$, donc $E(X_i^2) = p$ et $V(X_i) = p - p^2 = p(1-p)$.
4. Les épreuves sont indépendantes : les variances s'additionnent, et $V(X) = np(1-p)$.
5. L'étape 2 est vraie même si les épreuves sont liées. L'étape 4, non : c'est elle qui casse quand le modèle casse.
:::

L'écart-type grandit comme $\sqrt n$ : cent fois plus d'épreuves, dix fois plus de dispersion **en nombre**, mais dix fois moins **en proportion**. Un repère utile, admis ici : quand il y a beaucoup d'épreuves, le résultat tombe à moins de deux écarts-types du centre environ $95$ fois sur $100$.

:::exemple titre="55 jours sur 100, puis 550 sur 1 000"
Une stratégie gagne $55$ jours sur $100$. Une autre, $550$ jours sur $1\,000$ (exemples fictifs). Laquelle est difficile à expliquer par le hasard ?

--- solution ---

1. Hasard seul : une chance sur deux chaque jour.
2. Sur $100$ jours : centre $50$, écart-type $\sqrt{100 \times 0{,}25} = 5$. On est à $1$ écart-type. Le hasard fait au moins aussi bien dans $18$ % des cas : on ne peut rien conclure.
3. Sur $1\,000$ jours : centre $500$, écart-type $\sqrt{250} \approx 15{,}8$. On est à $\dfrac{50}{15{,}8} \approx 3{,}2$ écarts-types. Le hasard n'y arrive même pas une fois sur mille.
4. Le même taux de réussite ne veut pas dire la même chose : tout dépend du nombre d'épreuves.
:::

:::exemple titre="La précision d'un score"
Un modèle d'intelligence artificielle a raison $80$ % du temps. On mesure son taux de réussite sur $n$ exemples. Quel est l'écart-type de ce taux pour $n = 100$, puis $n = 1\,600$ ?

--- solution ---

1. Le nombre de bonnes réponses a un écart-type de $\sqrt{n \times 0{,}8 \times 0{,}2} = 0{,}4\sqrt n$.
2. On divise par $n$ pour obtenir le taux : $\dfrac{0{,}4}{\sqrt n}$.
3. $n = 100$ : $0{,}04$, soit $4$ points. $n = 1\,600$ : $0{,}01$, soit $1$ point.
4. Seize fois plus d'exemples pour une précision quatre fois meilleure.
:::

:::attention
Des lancers plus nombreux ne « rattrapent » rien. Après $10\,000$ lancers, l'écart habituel est de $50$ piles, dix fois plus qu'après $100$. C'est la proportion qui se rapproche de $50$ %, car on divise par un nombre bien plus grand.
:::

:::point id=P3 type=nombre reponse="6"
Un centre passe $225$ appels. Chacun aboutit avec une probabilité de $0{,}2$, sans lien avec les autres (exemple fictif). Calcule l'écart-type du nombre d'appels qui aboutissent.
:::

## Quand le modèle casse {#S4}

:::finance faits="sp500_2007_2013_nb_rendements,sp500_2007_2013_nb_hausses,sp500_2007_2013_nb_grands,sp500_2007_2013_grand_pct,sp500_grand_sachant_grand_pct"
De 2007 à 2013, le S&P 500 a monté lors de 964 séances sur 1 761. Une pièce équilibrée donnerait $880{,}5$ en moyenne, avec un écart-type de $21$ : l'indice est à $4$ écarts-types au-dessus. Il montait donc plus souvent qu'une pièce, et le hasard seul l'explique mal. Second test, l'indépendance : 211 séances ont bougé de plus de 2 %, soit 11,98 % du total. Sans lien, on attendrait environ $1\,760 \times 0{,}1198^2 \approx 25$ couples de grandes séances voisines. On en a compté $52$ : une grande séance était suivie d'une autre dans 24,64 % des cas. La loi binomiale décrit mal l'agitation des marchés, et elle se trompe du mauvais côté : elle sous-estime les séries de tempêtes. Ces fréquences décrivent le passé, elles ne prédisent rien.
:::

:::exemple titre="Cent prêts qui tombent ensemble"
Cent prêts ont chacun $5$ % de risque de défaut (exemple fictif). Compare deux situations : ils sont indépendants, ou ils font tous défaut en même temps.

--- solution ---

1. Espérance : $100 \times 0{,}05 = 5$ défauts dans les deux cas.
2. Indépendants : $\sigma = \sqrt{100 \times 0{,}05 \times 0{,}95} \approx 2{,}2$ défauts.
3. Totalement liés : $X$ vaut $100$ avec une probabilité de $0{,}05$, et $0$ sinon. $\sigma = 100 \times \sqrt{0{,}05 \times 0{,}95} \approx 21{,}8$ défauts.
4. Dix fois plus de risque, pour la même espérance. Une banque qui suppose l'indépendance à tort croit son risque dix fois plus petit qu'il n'est.
:::

:::exemple titre="Dix piles de suite, parmi mille personnes"
$1\,000$ personnes lancent chacune dix fois une pièce équilibrée. Faut-il s'étonner que l'une obtienne dix piles ?

--- solution ---

1. Pour une personne, la probabilité est $\dfrac{1}{2^{10}} = \dfrac{1}{1\,024}$.
2. On en attend donc $\dfrac{1\,000}{1\,024} \approx 0{,}98$ : à peu près une.
3. La probabilité qu'il y en ait au moins une est $1 - \left(\dfrac{1\,023}{1\,024}\right)^{1000} \approx 62$ %.
4. Un résultat choisi **parce qu'**il est extrême ne se juge pas comme un résultat choisi d'avance.
:::

:::point id=P4 type=nombre reponse="5"
Tu testes $200$ stratégies sans aucune valeur. Chacune a $2{,}5$ % de chances d'avoir l'air très bonne, par hasard (exemple fictif). Combien auront l'air très bonnes, en moyenne ?
:::

## Comme un quant {#S5}

Trois réflexes règlent la plupart de ces questions : chercher une symétrie, passer par le contraire, comparer un écart à $\sqrt{np(1-p)}$ avant tout calcul exact.

:::exemple titre="Une pièce de plus"
Tu lances $11$ pièces équilibrées, ton adversaire $10$. Quelle est la probabilité que tu aies strictement plus de piles ?

--- solution ---

1. **Comment y penser.** Cherche une symétrie entre pile et face.
2. Tu as une pièce de plus. Tu as donc plus de piles que lui, ou plus de faces que lui. Si tu n'as pas plus de piles, il te reste forcément plus de faces ; et tu ne peux pas avoir les deux, car il faudrait au moins deux pièces de plus.
3. Pile et face jouent le même rôle : les deux événements ont la même probabilité, donc $\dfrac12$.
:::

:::exemple titre="Combien d'opérations pour prouver un avantage ?"
Une stratégie gagne $52$ % de ses opérations au lieu de $50$ % (exemple fictif). Après combien d'opérations l'avantage attendu atteint-il deux écarts-types du hasard ?

--- solution ---

1. **Comment y penser.** L'avantage grandit comme $n$, le hasard comme $\sqrt n$ : on cherche où ils se croisent.
2. Avantage attendu : $0{,}02n$. Écart-type du hasard : $\sqrt{0{,}25n} = \dfrac{\sqrt n}{2}$.
3. $0{,}02n = 2 \times \dfrac{\sqrt n}{2} = \sqrt n$ donne $\sqrt n = 50$, donc $n = 2\,500$.
4. Un avantage deux fois plus petit demande quatre fois plus d'opérations. D'où l'intérêt d'un grand nombre de petits paris indépendants.
:::

:::resume
- Loi binomiale $B(n ; p)$ : $n$ fixé, $p$ constant, épreuves sans lien ; $X$ compte les succès.
- $P(X = k) = \binom nk\,p^k(1-p)^{n-k}$ : peser un trajet, compter les trajets, multiplier.
- « Au moins un » : $1 - (1-p)^n$. « Au moins deux » : on retire « zéro » et « un ».
- $E(X) = np$ et $\sigma(X) = \sqrt{np(1-p)}$. En nombre, la dispersion grandit comme $\sqrt n$ ; en proportion, elle diminue comme $\dfrac{1}{\sqrt n}$.
- Pour juger un résultat : combien d'écarts-types au-dessus du hasard ? Et combien d'essais a-t-on faits avant de le montrer ?
- Des épreuves liées gardent la même espérance, mais leur dispersion peut être bien plus grande.
:::

:::references
- [mit-6-041] couvre : les épreuves répétées et la loi binomiale ; en anglais.
- [bertsekas-tsitsiklis] couvre : la loi binomiale, son espérance et sa variance, avec de nombreux exercices ; en anglais.
- [mit-18-05] couvre : la loi binomiale et l'interprétation d'un résultat rare ; en anglais.
:::
