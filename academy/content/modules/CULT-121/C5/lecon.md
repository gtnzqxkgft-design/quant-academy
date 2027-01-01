## Un nombre à la télévision {#S1}

:::presentation
Une petite phrase, lancée à la télévision néo-zélandaise en 1988, est à l'origine d'un nombre qui guide aujourd'hui une bonne partie du monde : 2 % d'inflation. Ce chapitre explique à quoi sert ce nombre, comment une banque centrale essaie de l'atteindre, ce que cela coûte, et pourquoi on lui reproche à la fois d'être trop dure et trop molle. Les pays et les familles des exercices sont fictifs.
:::

:::objectifs
- Dire d'où vient la cible de 2 %, et pourquoi elle se discute.
- Suivre un taux, de la banque centrale jusqu'à un crédit.
- Compter ce que coûte un freinage.
- Juger un taux en le comparant à l'inflation.
:::

## Un nombre choisi {#S2}

:::definition id=def-cible titre="Cible d'inflation"
Le rythme de hausse des prix qu'une banque centrale **annonce vouloir atteindre**. Dans la zone euro, c'est 2 % à moyen terme depuis juillet 2021. Un écart au-dessus et un écart au-dessous sont jugés aussi gênants l'un que l'autre.
:::

:::exemple titre="Pourquoi pas zéro ?"
Si l'inflation est un mal, pourquoi en vouloir un peu ?

--- solution ---

Pour garder une marge. Près de zéro, un simple ralentissement fait baisser les prix. Chacun attend pour acheter, les entreprises vendent moins, et les dettes pèsent plus lourd. Et si les taux sont déjà très bas, la banque centrale n'a plus grand-chose à baisser. En 2010, des économistes du Fonds monétaire international ont demandé si 4 % ne donnerait pas une marge plus sûre. La question est restée ouverte, et la cible est restée à 2.
:::

:::attention
Revenir à 2 % ne fait pas redescendre les prix. Cela ralentit leur montée.
:::

:::point id=P1 type=nombre unite="€" reponse="12"
La cible est de 2 %, l'inflation de 8 %. Sur un panier de 200 €, combien paie-t-on de plus que si la cible avait été tenue ?
:::

## Du taux à ton emprunt {#S3}

:::definition id=def-directeur titre="Taux directeur"
Le taux que la banque centrale fixe pour ses opérations **avec les banques**. Quand il monte, les banques prêtent plus cher. Il n'agit sur les prix qu'après, par les achats que l'on renonce à faire.
:::

:::exemple titre="Vingt et un mois"
En France, le taux moyen des nouveaux crédits immobiliers était de 1,10 % en décembre 2021. En septembre 2023, il était de 3,38 %. Que change cela pour 200 000 € sur vingt ans ?

--- solution ---

Sans l'assurance, la mensualité passe d'environ 929 € à 1 148 €. Cela fait 219 € de plus par mois, pendant vingt ans, pour les mêmes murs. Certains couples achètent plus petit. D'autres attendent. Ceux qui vendaient des maisons, des cuisines et des rideaux le sentent à leur tour.
:::

:::python
```python
c = 200000
for t in [1.10, 3.38]:
    k = t / 1200
    m = c * k / (1 - (1 + k)**-240)
    print(t, "% :", round(m), "euros")
```
```sortie
1.1 % : 929 euros
3.38 % : 1148 euros
```
:::

:::attention
Un crédit à taux fixe déjà signé ne change pas. La hausse touche d'abord ceux qui empruntent maintenant.
:::

:::point id=P2 type=nombre unite="€" reponse="6000"
Un crédit de 150 000 € à 4 %. Combien d'intérêts la première année ?
:::

## Le prix du freinage {#S4}

:::definition id=def-delai titre="Délai de transmission"
Le temps qui passe entre une hausse du taux et son effet sur les prix. Il est long : souvent plus d'un an, parfois deux. Les études ne s'accordent pas sur la durée exacte. La banque centrale agit donc **avant de voir** le résultat.
:::

:::exemple titre="États-Unis, 1981"
La banque centrale américaine pousse son taux près de 20 %. A-t-elle réussi ?

--- solution ---

L'inflation revient vers 5 % en octobre 1982. Le chômage approche 11 % à la fin de la même année. L'industrie et la construction sont touchées les premières. Beaucoup jugent aujourd'hui que ce choix a remis le pays d'aplomb. D'autres rappellent que ceux qui ont payé n'étaient pas ceux qui décidaient. Les deux phrases sont exactes, et elles vont ensemble.
:::

:::methode titre="Lire une décision de taux"
1. Quelle est l'inflation, et la cible ?
2. Le taux est-il au-dessus ou au-dessous de l'inflation ?
3. Qui va payer, et quand ?
4. Que risque-t-on à ne rien faire ?
:::

:::attention
« L'inflation est tombée, donc c'était la bonne dose » oublie deux choses : ce que cela a coûté, et ce qui serait arrivé sans cela.
:::

:::point id=P3 type=nombre unite="millions" reponse="0.9"
30 millions de personnes veulent travailler. Le chômage passe de 5 % à 8 %. Combien de millions de chômeurs de plus ?
:::

## Trop dur, ou trop mou {#S5}

:::definition id=def-reel titre="Taux réel"
À peu près, le taux affiché **moins l'inflation**. S'il est négatif, emprunter est avantageux et le taux ne freine pas, même s'il paraît élevé.
:::

:::propriete id=prop-reel titre="Pourquoi soustraire suffit presque"
Avec un taux $t$ et une inflation $f$, le vrai rapport est $\frac{1 + t}{1 + f}$. Pour de petits taux, il est proche de $1 + t - f$.
:::

:::demonstration de=prop-reel
L'écart entre les deux vaut $\frac{1+t}{1+f} - (1 + t - f) = \frac{(1 + t) - (1 + t - f)(1 + f)}{1 + f}$. Développons : $(1 + t - f)(1 + f) = 1 + t + tf - f^2$. Il reste $\frac{f^2 - tf}{1 + f} = \frac{f(f - t)}{1 + f}$. Avec $t = 0{,}05$ et $f = 0{,}08$, cela fait environ 0,002, soit deux dixièmes de point. Avec des taux de 50 %, l'approximation ne vaudrait plus rien.
:::

:::exemple titre="Deux reproches opposés"
« Trop dur » et « trop mou » : peut-on reprocher les deux à la même institution ?

--- solution ---

Oui, à des moments différents. En 1982, le reproche est le chômage. Pour les années 2000, l'économiste John Taylor soutient que les taux américains sont restés trop bas et ont nourri la hausse du logement. Une étude de la banque centrale, en 2009, répond que cet effet était modeste. Dans les deux cas, les faits sont solides et la cause est discutée. Une banque centrale qui ne reçoit qu'un seul des deux reproches devrait peut-être s'inquiéter.
:::

:::attention
Ce cours ne dit pas quel taux est le bon. Il montre ce qu'il faut mettre des deux côtés de la balance.
:::

:::point id=P4 type=nombre unite="points" reponse="4"
Le taux est de 7 %, l'inflation de 3 %. Quel est, à peu près, le taux réel ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Vingt-deux heures trente"
À quinze ans, je devais rentrer à vingt-deux heures trente. Je trouvais cela injuste. Je demandais pourquoi trente. Ma mère répondait : « Parce que. » Trente ans plus tard, j'ai fixé la même heure à ma fille. Elle m'a demandé pourquoi trente. Qu'ai-je répondu ?

--- solution ---

J'ai appelé ma mère. Elle a ri. « Le dernier bus passait à vingt-deux heures vingt. Je te voyais descendre, de la fenêtre. Tu mettais dix minutes, parce que tu traînais. » Elle était donc debout, derrière le rideau, tous les samedis. « Tu regardais ? » « Je comptais. » Il n'y a pas de bus, chez nous. J'ai dit à ma fille : « Rentre quand le film est fini. Et traîne un peu. » Puis j'ai éteint la lumière du salon, et je me suis mise à la fenêtre.
:::

## Récapitulatif {#S7}

:::resume
La cible de 2 % est un choix, fait à tâtons et copié, qui garde une marge avant la baisse des prix. Le taux directeur agit par le crédit et les achats, un an ou deux plus tard. Il coûte des emplois. Il ne freine que s'il dépasse l'inflation. Demande qui paie, dans chaque cas.
:::

:::references
- [brash-remarque-1988] couvre : l'origine du nombre.
- [bce-strategie-2pct] couvre : la cible de la zone euro.
- [bdf-habitat-2023] couvre : les taux des crédits en France.
- [boe-transmission-2024] couvre : le chemin et le délai.
- [fedhistory-1981] couvre : les États-Unis de 1981 et 1982.
- [blanchard-2010] couvre : la question des 4 %.
- [taylor-2007] couvre : le reproche « trop mou ».
:::
