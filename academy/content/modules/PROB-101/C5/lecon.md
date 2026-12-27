## Du hasard à un nombre {#S1}

:::presentation
Combien vaut un billet de loterie, une assurance, une option, un droit de relancer un dé ? La réponse tient dans deux nombres. Le premier, l'espérance, est le prix juste : ce que le pari rapporte en moyenne, à la longue. Le second, l'écart-type, mesure la distance habituelle entre ce qu'on attendait et ce qui arrive : le risque. Un quant passe ses journées à calculer ces deux nombres, à les comparer et à les additionner. Ce chapitre donne les règles exactes, dont une qui surprend toujours : les moyennes s'additionnent sans condition, les risques non.
:::

:::objectifs
- Donner la loi d'une variable aléatoire et calculer une probabilité comme $P(X \leq x)$.
- Calculer une espérance et dire si un pari est équitable, en distinguant gain brut et gain net.
- Additionner des espérances, même quand les variables sont liées, et savoir pourquoi c'est permis.
- Calculer une variance et un écart-type, et prévoir leur évolution quand on change la taille d'une position.
- Calculer le risque d'une somme de gains indépendants.
- Évaluer un jeu où l'on a un choix, en partant de la fin.
:::

Les probabilités de la roulette viennent du jeu lui-même : $37$ cases, dont $18$ rouges. Les opérations, prêts, primes, contrats et prix sont des exemples fictifs.

On fait deux opérations ; chacune rapporte $3$ € ou fait perdre $2$ €. Il y a quatre issues possibles, mais seulement trois totaux : $6$, $1$ et $-4$ €, car gagner puis perdre revient au même que perdre puis gagner. Le plus souvent, on ne s'intéresse pas à l'issue elle-même : on veut le nombre qui en sort.

:::definition id=def-variable titre="Variable aléatoire"
Une **variable aléatoire** $X$ associe un nombre à chaque issue d'une expérience aléatoire. L'événement « $X$ prend la valeur $x$ » se note $X = x$.
:::

:::definition id=def-loi titre="Loi d'une variable aléatoire"
La **loi** de $X$ est la liste de ses valeurs $x_1, \dots, x_n$ avec leurs probabilités $p_1, \dots, p_n$, où $p_i = P(X = x_i)$. Le total des probabilités vaut $1$. La probabilité $P(X \leq x)$ est la somme des $p_i$ pour toutes les valeurs $x_i$ qui ne dépassent pas $x$.
:::

:::exemple titre="Deux obligations"
Deux obligations, c'est-à-dire deux prêts à des entreprises, remboursent chacune $100$ €, ou rien avec une probabilité de $0{,}1$. Elles sont indépendantes (exemple fictif). Quelle est la loi de la somme récupérée $X$ ?

--- solution ---

1. $X$ vaut $200$, $100$ ou $0$ €.
2. $P(X = 200) = 0{,}9 \times 0{,}9 = 0{,}81$ et $P(X = 0) = 0{,}1 \times 0{,}1 = 0{,}01$.
3. $P(X = 100) = 2 \times 0{,}9 \times 0{,}1 = 0{,}18$ : l'une ou l'autre peut faire défaut.
4. Contrôle : $0{,}81 + 0{,}18 + 0{,}01 = 1$.
:::

:::attention
$P(X \leq x)$ a un sens pour tout nombre $x$, même s'il n'est pas une valeur de $X$. Pour un dé, $P(X \leq 3{,}5) = \dfrac12$ : les faces $1$, $2$ et $3$ conviennent.
:::

:::point id=P1 type=nombre reponse="0.45" forme=probabilite
Le nombre $X$ de pannes d'une machine en une journée vaut $0$ avec une probabilité de $0{,}55$, $1$ avec $0{,}25$, $2$ avec $0{,}15$, et $3$ le reste du temps. Calcule $P(X \geq 1)$.
:::

## Le prix juste {#S2}

:::definition id=def-esperance titre="Espérance"
L'**espérance** de $X$ est la moyenne de ses valeurs, pondérées par leurs probabilités :
$$E(X) = x_1 p_1 + x_2 p_2 + \dots + x_n p_n.$$
C'est le gain moyen par partie si l'on joue un très grand nombre de fois. Un pari est **équitable** quand l'espérance de son gain net est nulle.
:::

:::exemple titre="Perdre souvent, gagner en moyenne"
Une opération rapporte $300$ € avec une probabilité de $0{,}45$ et fait perdre $200$ € sinon (exemple fictif). Quelle est son espérance ?

--- solution ---

1. $300 \times 0{,}45 = 135$ et $-200 \times 0{,}55 = -110$.
2. $E(X) = 135 - 110 = 25$ €.
3. Elle perd plus souvent qu'elle ne gagne, mais ses gains sont plus gros. Une opération seule ne rapporte jamais $25$ € : c'est une moyenne à la longue.
:::

:::exemple titre="Combien de fois faut-il avoir raison ?"
Un pari rapporte $400$ € avec une probabilité $p$, et fait perdre $100$ € sinon. Pour quelle valeur de $p$ est-il équitable ?

--- solution ---

1. $E = 400p - 100(1 - p) = 500p - 100$.
2. $500p - 100 = 0$ donne $p = \dfrac{100}{500} = 0{,}2$.
3. Quand on gagne quatre fois plus qu'on ne perd, il suffit d'avoir raison une fois sur cinq.
:::

:::exemple titre="Le prix d'une option, au plus simple"
Une **option** donne un droit pour plus tard, contre une prime payée aujourd'hui. Celle-ci rapportera $0$ € avec une probabilité de $0{,}5$, $10$ € avec $0{,}3$ ou $20$ € avec $0{,}2$ (exemple fictif). Quelle prime la rend équitable ?

--- solution ---

1. $E = 0 \times 0{,}5 + 10 \times 0{,}3 + 20 \times 0{,}2 = 7$ €.
2. Avec une prime de $7$ €, le gain net est nul en moyenne.
3. Les professionnels calculent aussi une espérance, mais avec des probabilités ajustées qui viennent des prix du marché. Tu les verras plus tard.
:::

:::finance faits="roulette_proba_rouge_pct,roulette_esperance_pct"
Une roulette à un zéro a 37 cases. Miser sur rouge gagne dans 48,65 % des cas, et l'espérance est de -2,70 % de la mise. Miser sur un seul numéro, payé 35 fois la mise, donne exactement la même espérance : $\dfrac{35 - 36}{37} = -\dfrac{1}{37}$. Le risque, lui, n'a rien à voir : pour $1$ € misé, l'écart-type est d'environ $1{,}00$ € sur rouge et de $5{,}84$ € sur un numéro. Un joueur seul peut rester gagnant pendant des centaines de tours ; le casino additionne des millions de mises, et son gain moyen devient presque certain. Un **teneur de marché** (*market maker*) vit de la même idée : il ne devine rien, il encaisse un petit écart à chaque échange.
:::

:::exemple titre="Acheter à 6,60 €, vendre à 7,40 €"
Un billet paie en euros le double du résultat d'un dé. Un teneur de marché l'achète $6{,}60$ € et le vend $7{,}40$ € à tout client. Combien gagne-t-il en moyenne avec $1\,000$ clients (exemple fictif) ?

--- solution ---

1. Valeur moyenne du billet : $2 \times 3{,}5 = 7$ €.
2. Il vend $0{,}40$ € au-dessus et achète $0{,}40$ € en dessous : chaque client lui laisse $0{,}40$ € en moyenne.
3. $1\,000 \times 0{,}40 = 400$ €. La distance entre ses deux prix s'appelle l'écart de prix (*spread*). Son danger : un client qui connaît déjà le résultat du dé.
:::

:::attention
Distingue le gain **brut**, ce que tu reçois, et le gain **net**, une fois la mise retirée. Et ne juge pas une stratégie sur son taux de réussite : gagner $10$ € neuf fois sur dix et perdre $120$ € la dixième donne $9 - 12 = -3$ € en moyenne.
:::

:::python
```python
def moyenne(valeurs, probas):
    total = 0
    for i in range(len(valeurs)):
        total = total + valeurs[i] * probas[i]
    return total

valeurs = [-20, 5, 30]
probas = [0.25, 0.25, 0.5]
m = moyenne(valeurs, probas)
carres = []
for x in valeurs:
    carres.append(x**2)
v = moyenne(carres, probas) - m**2
print(m, v, round(v**0.5, 2))
```

```sortie
11.25 429.6875 20.73
```
:::

:::point id=P2 type=nombre reponse="-1" unite="€"
Une tombola vend $200$ tickets à $3$ € l'un. Il y a un lot de $300$ € et quatre lots de $25$ €. Quelle est l'espérance du gain net pour un ticket, en euros ?
:::

## Additionner sans compter {#S3}

:::propriete id=prop-linearite titre="Linéarité de l'espérance"
Pour toutes variables aléatoires $X$ et $Y$ définies sur la même expérience, **liées ou non**, et tous nombres $a$ et $b$ :
$$E(X + Y) = E(X) + E(Y),$$
$$E(aX + b) = aE(X) + b.$$
:::

:::demonstration de=prop-linearite
**Idée.** Calculer l'espérance issue par issue, puis ranger les termes autrement.

1. L'expérience a $n$ issues, de probabilités $p_1, \dots, p_n$. À l'issue numéro $i$, $X$ vaut $x_i$ et $Y$ vaut $y_i$. En regroupant les issues qui donnent la même valeur, on voit que $E(X) = x_1 p_1 + \dots + x_n p_n$, et de même pour $Y$.
2. $E(X + Y) = (x_1 + y_1)p_1 + \dots + (x_n + y_n)p_n$.
3. On développe et on range : $(x_1 p_1 + \dots + x_n p_n) + (y_1 p_1 + \dots + y_n p_n) = E(X) + E(Y)$.
4. De même, $E(aX + b) = (ax_1 + b)p_1 + \dots + (ax_n + b)p_n = aE(X) + b(p_1 + \dots + p_n) = aE(X) + b$, car les probabilités totalisent $1$.
5. À aucun moment on n'a supposé que $X$ et $Y$ sont indépendantes.
:::

:::exemple titre="Compter des changements de sens"
Une action monte ou baisse chaque jour avec une chance sur deux, sans mémoire (exemple fictif). Sur $10$ séances, combien de fois son sens change-t-il d'un jour au suivant, en moyenne ?

--- solution ---

1. À chacun des $9$ couples de jours voisins, on attache un compteur qui vaut $1$ si le sens change et $0$ sinon.
2. L'espérance d'un compteur est la probabilité de l'événement : $\dfrac12$.
3. Le nombre de changements est la somme des compteurs : $9 \times \dfrac12 = 4{,}5$.
:::

:::exemple titre="Des défauts tirés sans remise"
Parmi $40$ obligations, $6$ feront défaut. On en achète $10$ au hasard (exemple fictif). Combien de défauts en moyenne ?

--- solution ---

1. Chaque obligation achetée fait défaut avec une probabilité de $\dfrac{6}{40} = 0{,}15$.
2. Dix compteurs, d'espérance $0{,}15$ chacun : $10 \times 0{,}15 = 1{,}5$.
3. Les compteurs sont liés, puisqu'on ne remet rien. La linéarité n'en a pas besoin.
:::

:::point id=P3 type=nombre reponse="4" unite="€"
Un jeu coûte $10$ € et paie, en euros, la somme de quatre dés équilibrés. Quelle est l'espérance du gain net, en euros ?
:::

## Mesurer le risque {#S4}

Deux placements peuvent avoir la même espérance et ne pas se ressembler du tout. La moyenne des écarts à l'espérance ne sert à rien : elle vaut toujours $0$, car les écarts à gauche annulent les écarts à droite. On élève donc les écarts au carré.

:::definition id=def-variance titre="Variance et écart-type"
Soit $m = E(X)$. La **variance** de $X$ est la moyenne des carrés des écarts à $m$, et l'**écart-type** sa racine carrée :
$$V(X) = E\big((X - m)^2\big),$$
$$\sigma(X) = \sqrt{V(X)}.$$
L'écart-type s'exprime dans la même unité que $X$ : c'est la distance typique entre un résultat et la moyenne.
:::

:::propriete id=prop-konig titre="Formule de König-Huygens"
$$V(X) = E(X^2) - E(X)^2.$$
La moyenne des carrés, moins le carré de la moyenne.
:::

:::demonstration de=prop-konig
**Idée.** Développer le carré, puis utiliser la linéarité.

1. Avec $m = E(X)$, un nombre fixe : $(X - m)^2 = X^2 - 2mX + m^2$.
2. Par linéarité : $V(X) = E(X^2) - 2mE(X) + m^2$.
3. Comme $E(X) = m$, le terme du milieu vaut $-2m^2$. Il reste $V(X) = E(X^2) - 2m^2 + m^2 = E(X^2) - m^2$.
:::

:::exemple titre="Le risque d'un placement"
Un placement rapporte $-10$ % avec une probabilité de $0{,}2$, $0$ % avec $0{,}5$ et $10$ % avec $0{,}3$ (exemple fictif). Calcule son écart-type.

--- solution ---

1. $E(X) = -10 \times 0{,}2 + 0 \times 0{,}5 + 10 \times 0{,}3 = 1$ %.
2. $E(X^2) = 100 \times 0{,}2 + 0 \times 0{,}5 + 100 \times 0{,}3 = 50$.
3. $V(X) = 50 - 1^2 = 49$, donc $\sigma(X) = 7$ points de pourcentage.
:::

:::propriete id=prop-echelle titre="Changer la taille, ajouter un montant fixe"
Pour tous nombres $a$ et $b$ : $V(aX + b) = a^2 V(X)$ et $\sigma(aX + b) = \lvert a \rvert\,\sigma(X)$.
:::

:::demonstration de=prop-echelle
**Idée.** Regarder ce que deviennent les écarts à la moyenne.

1. La moyenne de $aX + b$ est $am + b$. L'écart devient $(aX + b) - (am + b) = a(X - m)$ : le montant fixe disparaît.
2. Son carré est $a^2 (X - m)^2$, de moyenne $a^2 V(X)$.
3. L'écart-type est la racine carrée : $\sqrt{a^2 V(X)} = \lvert a \rvert\,\sigma(X)$.
:::

:::propriete id=prop-somme titre="Variance d'une somme de variables indépendantes" admis="bertsekas-tsitsiklis"
Si $X$ et $Y$ sont indépendantes, c'est-à-dire si connaître la valeur de l'une ne change rien aux probabilités de l'autre, alors
$$V(X + Y) = V(X) + V(Y).$$
Le résultat s'étend à une somme de $n$ variables indépendantes.
:::

:::exemple titre="Cent petites positions plutôt qu'une grosse"
Un gérant prend $100$ positions indépendantes, chacune d'espérance $5$ € et d'écart-type $80$ € (exemple fictif). Compare avec une seule position cent fois plus grosse.

--- solution ---

1. Espérance : $100 \times 5 = 500$ € dans les deux cas.
2. Cent positions : variance $100 \times 80^2$, écart-type $10 \times 80 = 800$ €.
3. Une grosse position : écart-type $100 \times 80 = 8\,000$ €.
4. Dix fois moins de risque pour la même espérance : c'est la diversification. Elle repose sur le mot « indépendantes ».
:::

:::attention
Les écarts-types ne s'additionnent pas : avec $5$ et $12$, on obtient $\sqrt{25 + 144} = 13$, pas $17$. Et si les variables sont liées, même la règle des variances tombe.
:::

:::point id=P4 type=nombre reponse="3"
Une variable $X$ vérifie $E(X) = 6$ et $E(X^2) = 45$. Calcule son écart-type.
:::

## Comme en entretien {#S5}

Ces questions se résolvent sans calculatrice. Trois réflexes suffisent : partir de la fin quand il y a un choix à faire, écrire une équation quand la situation se répète, découper en compteurs quand le total est trop gros.

:::exemple titre="Un dé et un droit de relancer"
Tu lances un dé et reçois le nombre obtenu en euros. Tu peux relancer une fois, mais tu gardes alors le second résultat. Combien ce jeu vaut-il ?

--- solution ---

1. **Comment y penser.** Pars de la fin : si tu relances, tu obtiens $3{,}50$ € en moyenne.
2. Garde donc le premier résultat seulement s'il dépasse $3{,}50$ : $4$, $5$ ou $6$.
3. $\dfrac{4 + 5 + 6}{6} + \dfrac12 \times 3{,}5 = 2{,}5 + 1{,}75 = 4{,}25$ €.
4. Le droit de relancer vaut $0{,}75$ €. Une option se calcule de cette façon, date après date, en partant de la dernière.
:::

:::exemple titre="Attendre le premier pile"
Combien de lancers d'une pièce équilibrée faut-il en moyenne pour obtenir le premier pile ?

--- solution ---

1. **Comment y penser.** On fait un lancer. Une fois sur deux, on est revenu au point de départ.
2. Si $m$ est la réponse, $m = 1 + \dfrac12 m$, donc $m = 2$.
3. De même, un événement de probabilité $p$ se fait attendre $\dfrac1p$ essais en moyenne.
:::

:::resume
- La loi donne chaque valeur avec sa probabilité ; le total vaut $1$.
- $E(X) = x_1 p_1 + \dots + x_n p_n$ : la moyenne à la longue, le prix juste. Un pari est équitable si l'espérance de son gain net est nulle.
- $E(X + Y) = E(X) + E(Y)$ toujours, même si les variables sont liées. $E(aX + b) = aE(X) + b$.
- $V(X) = E(X^2) - E(X)^2$ et $\sigma(X) = \sqrt{V(X)}$. $\sigma(aX + b) = \lvert a \rvert\,\sigma(X)$.
- Variables indépendantes : les variances s'additionnent, pas les écarts-types. Cent positions indépendantes ont un risque dix fois plus petit qu'une seule cent fois plus grosse.
- Quand il y a un choix, on calcule la valeur du jeu en partant de la fin.
:::

:::references
- [mit-6-041] couvre : les variables aléatoires discrètes, l'espérance, la variance et la linéarité ; en anglais.
- [bertsekas-tsitsiklis] couvre : les variables aléatoires discrètes, l'espérance et la variance, avec de nombreux exercices ; en anglais.
- [universalis-roulette] couvre : les cases de la roulette et la probabilité de gagner ; en français.
:::
