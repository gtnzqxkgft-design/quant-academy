## Soixante essais contre un {#S1}

:::presentation
Une méthode gagne dans un tableau. Est-elle meilleure, ou a-t-elle reçu plus d'attention que sa rivale ? Tu apprends à compter les essais de chacune, à calculer l'avantage que ce nombre donne, et à refaire la comparaison avec le même budget.
:::

:::objectifs
- Repérer un réglage inégal entre deux méthodes.
- Calculer ce que rapporte le nombre d'essais, sans aucun progrès.
- Refaire la comparaison à budget égal, en essais ou en heures.
- Juger le choix de la rivale et des jeux de test.
:::

## Compter les essais {#S2}

:::definition id=def-budget titre="Budget de réglage"
Un hyperparamètre est un réglage choisi avant l'entraînement. Le budget de réglage d'une méthode est ce que l'on dépense pour choisir ses hyperparamètres : un nombre d'essais, ou des heures de calcul.
:::

:::propriete id=prop-symetrie titre="L'avantage du nombre"
A et B sont la même méthode. On fait $n$ essais indépendants pour A et $m$ pour B, et tous les scores sont différents. Le meilleur score vient de A avec une chance de $\frac{n}{n + m}$.
:::

:::demonstration de=prop-symetrie
Il y a $n + m$ scores, tirés de la même façon. Rien ne distingue un essai d'un autre : chacun est le meilleur avec une chance de $\frac{1}{n + m}$. Deux essais ne peuvent pas être premiers ensemble, donc les chances s'ajoutent. A possède $n$ essais : sa chance vaut $\frac{n}{n + m}$.
:::

:::point id=P1 type=nombre reponse="0.7" forme=probabilite
A et B sont la même méthode. A a 21 essais, B en a 9. Quelle est la chance que le meilleur score vienne de A ?
:::

:::attention
Cette règle décrit deux méthodes identiques. Elle ne dit pas laquelle est la meilleure dans un vrai tableau. Elle dit ce que le nombre d'essais produit à lui seul.
:::

## Le meilleur de n essais {#S3}

:::propriete id=prop-meilleur titre="Ce que rapportent les essais"
Si un réglage est bon avec une chance $p$, alors $n$ essais indépendants en trouvent au moins un bon avec une chance de $1 - (1 - p)^n$. Si les scores tombent entre 0 et 1, toutes les valeurs à égalité, le meilleur de $n$ essais vaut en moyenne $\frac{n}{n + 1}$.
:::

:::demonstration de=prop-meilleur
Rater un essai a une chance de $1 - p$. Les rater tous a une chance de $(1 - p)^n$, car ils sont indépendants. Le contraire est « au moins un bon ».

Pour la moyenne, appelle $M$ le meilleur des $n$ essais et ajoute un essai. Il est le meilleur des $n + 1$ avec une chance de $\frac{1}{n + 1}$. Mais si l'on connaît $M$, il le dépasse avec une chance de $1 - M$. La moyenne de $1 - M$ vaut donc $\frac{1}{n + 1}$, et celle de $M$ vaut $\frac{n}{n + 1}$.
:::

:::attention
La formule demande des essais indépendants. Une grille de 3 valeurs sur 3 fait neuf essais. Si un seul des deux boutons compte, elle n'essaie que trois valeurs utiles. Avec $p = 0{,}2$, la chance de réussir est de 49 %, et non de 87 %.
:::

:::point id=P2 type=nombre reponse="0.64" forme=probabilite
Un réglage est bon avec une chance de 0,4. On fait deux essais indépendants. Quelle est la chance d'en trouver au moins un bon ?
:::

## Refaire à budget égal {#S4}

:::methode titre="Comparer à budget égal"
1. Choisir l'unité du budget : des essais, ou des heures. L'écrire.
2. Donner le même budget à chaque méthode, réglages d'origine compris.
3. Choisir le réglage sur la validation.
4. Calculer le meilleur score attendu pour plusieurs budgets.
5. Mesurer une seule fois sur le test le réglage choisi.
:::

Les essais déjà faits permettent d'estimer un budget **plus petit ou égal**, jamais plus grand. Le programme suivant tire $k$ scores dans la liste, en remettant chaque score après l'avoir tiré, et calcule la moyenne exacte du meilleur. Les scores sont inventés.

:::python
```python
def attendu(scores, k):
    s = sorted(scores)
    n = len(s)
    m, av = 0, 0
    for i in range(n):
        p = ((i + 1) / n) ** k      # les k tirages sont au plus au rang i
        m += s[i] * (p - av)
        av = p
    return m

A = [78, 78, 79, 80, 80]            # stable
B = [60, 65, 70, 80, 90]            # très variable
for k in (1, 2, 5):
    print(k, f'{attendu(A, k):.1f}', f'{attendu(B, k):.1f}')
```
:::

Avec un essai, A mène : 79,0 contre 73,0. Avec deux essais, A garde un peu d'avance : 79,5 contre 79,0. Avec cinq, B passe nettement devant : 85,9 contre 79,9. Les deux méthodes n'ont pas changé. Seul le budget a changé.

:::point id=P3 type=nombre reponse="20"
Chaque méthode reçoit 90 heures. Un essai de A dure 9 heures, un essai de B en dure 3. Combien d'essais B fait-elle de plus que A ?
:::

## Choisir l'adversaire et le terrain {#S5}

:::methode titre="Quatre questions sur la rivale"
1. Les auteurs l'ont-ils relancée, ou ont-ils recopié son score ?
2. Avec quel programme, quels réglages et combien d'essais ?
3. Une méthode simple, bien réglée, figure-t-elle dans le tableau ?
4. Qui a choisi les jeux de test, et que donnent les autres ?
:::

La première question n'est pas un détail. Un même algorithme, avec les mêmes réglages, peut donner des résultats très différents selon le programme utilisé. Henderson et ses collègues l'ont constaté, et Colas le rappelle.

:::attention
Un jeu de test qui sert à choisir le réglage ne mesure plus honnêtement le résultat. Faire la même faute pour les deux méthodes ne la corrige pas : elle peut profiter davantage à l'une des deux, selon le bruit de ses mesures.
:::

:::point id=P4 type=nombre reponse="35" unite="%"
Un article montre 8 jeux de test, dont 7 gagnés. Il en cache 12 autres, tous perdus. Quelle part de tous les jeux gagne-t-il, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Quatre points de mieux que la référence »"
Un article inventé annonce 88 contre 84. La nouvelle méthode a reçu 50 essais. La référence garde ses réglages d'origine. Faut-il l'adopter ?

--- solution ---

« Pas encore. À cinquante essais contre un, l'avance mélange la méthode et le réglage. Je relance la référence dans le même programme, avec cinquante essais, et je choisis sur la validation. Supposons qu'elle monte à 87 : le réglage expliquait trois points sur quatre, soit 75 % de l'avance. Il reste un point, que je compare à la variation entre graines. Je trace aussi les deux courbes selon le budget, car si la nouvelle atteint 87 en cinq essais, elle reste intéressante pour une équipe qui a peu de machines. »

En deux phrases : « Je ne compare pas deux scores, je compare deux recherches de même taille. Et je donne la conclusion avec son budget. »
:::

## Récapitulatif {#S7}

:::resume
- Un score dépend aussi du nombre d'essais.
- Méthodes identiques : A gagne avec une chance de $n / (n + m)$.
- Le meilleur monte de moins en moins vite.
- Budget égal : en essais ou en heures.
- « La meilleure » dépend du budget.
- La validation choisit, le test mesure.
:::

:::references
- [colas-2018] couvre : l'effet du choix du programme sur les résultats d'un même algorithme, et le nombre de graines. En anglais.
- [henderson-2017] couvre : la variabilité des résultats à réglages identiques. En anglais.
:::
