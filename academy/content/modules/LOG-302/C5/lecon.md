## Le monde change après la signature {#S1}

:::presentation
Une usine se construit pour quinze ans. La demande, les prix et les routes changent bien avant. Dans ce chapitre, tu apprends à tester un réseau contre plusieurs avenirs : combien coûte-t-il en moyenne, de combien peut-il se tromper, et que vaut une option qui permet de changer d'avis ? Tous les réseaux et tous les coûts sont fictifs, en millions d'euros par an.
:::

:::objectifs
- Calculer le coût moyen d'un réseau sur plusieurs futurs.
- Calculer le regret, et choisir le plus petit.
- Dire à partir de quelle probabilité une option vaut son prix.
- Expliquer pourquoi une ronde d'usines suffit presque.
:::

## Un réseau, plusieurs futurs {#S2}

:::definition id=def-scenario titre="Scénario"
Un **scénario** est un avenir possible, décrit par quelques nombres : la demande, un prix, une route fermée. On ne dit pas qu'il arrivera. On calcule ce que coûterait le réseau **s'il arrivait**.
:::

:::exemple titre="La question à l'envers"
Le réseau A coûte 100 au calme et 160 en crise. Le réseau B coûte 115 dans les deux cas. Personne ne connaît la probabilité de crise. Que fais-tu ?

--- solution ---

Tu cherches celle qui les met à égalité : $100 + 60p = 115$, donc $p = 25$ %. La question devient : « La crise est-elle plus probable qu'une fois sur quatre ? » On y répond bien plus facilement qu'à « quelle est la probabilité exacte ? ».
:::

:::point id=P1 type=nombre reponse="120" unite="millions"
Un réseau coûte 100 si tout est calme et 140 en cas de crise. Les deux futurs ont une chance sur deux. Quel est son coût moyen ?
:::

## Le regret {#S3}

:::definition id=def-regret titre="Regret"
Dans un futur donné, le **regret** d'un réseau est son coût **moins** celui du **meilleur** réseau possible ce jour-là. Le **regret maximal** est le plus grand de ses regrets, tous futurs confondus.
:::

:::exemple titre="Celui qui n'est jamais premier"
Coûts au calme, puis en crise. A : 80 et 170. B : 100 et 130. C : 125 et 120. Lequel a le plus petit regret maximal ?

--- solution ---

Meilleurs coûts : 80 au calme, 120 en crise. Regrets de A : 0 et 50. De B : 20 et 10. De C : 45 et 0. B gagne, avec 20. Il n'est le meilleur dans aucun futur, et il n'est jamais loin du meilleur. Les chercheurs Snyder et Daskin ont étudié des réseaux que l'on choisit en limitant ainsi leur regret dans chaque futur.
:::

:::python
```python
def regret_max(couts):
    n = len(couts[0])
    m = [min(c[j] for c in couts) for j in range(n)]
    return [max(c[j] - m[j] for j in range(n)) for c in couts]

print(regret_max([[80, 170], [100, 130], [125, 120]]))
```
```sortie
[50, 20, 45]
```
:::

:::point id=P2 type=nombre reponse="20" unite="millions"
En crise, ton réseau coûte 130. Le meilleur réseau possible, ce jour-là, coûte 110. Quel est ton regret ?
:::

## Payer la souplesse {#S4}

:::propriete id=prop-souple titre="Quand une option vaut son prix"
Une option coûte $c$ quoi qu'il arrive et évite une perte $g$ si la crise arrive. En moyenne, elle est rentable dès que la probabilité de crise dépasse $\dfrac{c}{g}$. Sans incertitude, elle ne vaut **rien**.
:::

:::exemple titre="Trente, ou soixante pour cent ?"
Une option coûte 80 et évite 320. Un expert annonce 30 % de chances de crise, un autre 60 %. Faut-il les départager ?

--- solution ---

Non. Le seuil est à $80 \div 320 = 25$ %. Les deux experts sont au-dessus : on signe dans les deux cas. Avant de chercher un meilleur nombre, demande-toi si un autre nombre changerait la décision.
:::

:::point id=P3 type=nombre reponse="30" unite="millions"
Une option évite une perte de 100, avec une chance de 30 %. Combien rapporte-t-elle en moyenne, avant de payer son prix ?
:::

## Un peu de souplesse, bien placée {#S5}

:::propriete id=prop-chaine titre="La ronde"
Si chaque usine sait faire **deux** produits, et que les liens forment **une seule ronde** passant par toutes les usines, on obtient **presque tout** le bénéfice d'une souplesse totale. Résultat de William Jordan et Stephen Graves, publié en 1995.
:::

:::exemple titre="Trente à passer au voisin"
Quatre usines de capacité 100. Les clients demandent 130, 70, 110 et 90. Que change la ronde ?

--- solution ---

Sans elle, on vend 100 + 70 + 100 + 90 = 360. Avec elle, la première usine confie 30 à la deuxième, qui avait de la place, et la troisième confie 10 à la quatrième. On vend 400. Si les quatre produits débordaient en même temps, la ronde ne changerait rien.
:::

:::point id=P4 type=nombre reponse="12" unite="liens"
Six usines et six produits. Chaque usine sait faire deux produits, en ronde. Combien de liens faut-il payer ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Et si vous vous trompez ? »"
Le jury a trouvé ton réseau « joli ». Il attaque la prévision. Que réponds-tu ?

--- solution ---

« Je me trompe sûrement. Au pire, ce réseau coûte vingt de plus que le meilleur, contre cinquante pour le moins cher. J'ai ajouté une ronde de deux produits par usine. Et si les ventes de l'Est dépassent quatre mille par semaine pendant deux mois, on rouvre le dossier. » Une erreur bornée, une souplesse, un signal.
:::

## Récapitulatif {#S7}

:::resume
- Teste le réseau sur trois ou quatre futurs.
- Regret : ton coût moins le meilleur.
- Une option vaut son prix dès la chance $c/g$.
- Deux produits par usine, en ronde.
- Écris le signal qui fera changer de plan.
:::

:::references
- [jordan-graves-1995] couvre : la ronde d'usines et son bénéfice.
- [snyder-daskin-robuste] couvre : choisir des sites en limitant le regret dans chaque futur.
:::
