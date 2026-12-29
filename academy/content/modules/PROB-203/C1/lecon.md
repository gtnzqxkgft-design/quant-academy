## Une prime pour deux ventes de plus {#S1}

:::presentation
Un écart entre deux moyennes peut être réel, ou n'être qu'un tour du hasard. Ce chapitre donne les trois tests les plus utilisés pour trancher : deux groupes différents, les mêmes personnes avant et après, et une proportion. Il apprend surtout à choisir le bon, et à écrire une conclusion honnête.
:::

:::objectifs
- Calculer l'erreur-type d'un écart, et la statistique du test.
- Reconnaître des mesures appariées, et les traiter comme telles.
- Tester une proportion annoncée.
- Choisir le test avant de voir les données, puis conclure sans exagérer.
:::

Tous les exemples de ce chapitre sont fictifs.

## Deux groupes différents {#S2}

:::propriete id=prop-ecart titre="Erreur-type d'une différence"
Si deux moyennes sont indépendantes, d'erreurs-types $e_1$ et $e_2$, leur différence a pour erreur-type $\sqrt{e_1^2 + e_2^2}$. La statistique du test est l'écart observé, divisé par ce nombre.
:::

:::demonstration de=prop-ecart
Pour deux variables indépendantes, $\mathrm{Var}(X - Y) = \mathrm{Var}(X) + \mathrm{Var}(Y)$ : le signe moins disparaît, car il est mis au carré. L'erreur-type est la racine de cette variance.
:::

Avec de grands groupes, on compare la statistique à $1{,}96$, pour un seuil de 5 % dans les deux sens. Avec de petits groupes, on lit un nombre un peu plus grand dans la table de Student ; un logiciel choisit la bonne ligne, sans supposer que les deux écarts-types sont égaux.

:::point id=P1 type=nombre reponse="5"
Deux moyennes indépendantes ont pour erreurs-types 3 et 4. Quelle est l'erreur-type de leur différence ?
:::

## Les mêmes, avant et après {#S3}

:::propriete id=prop-apparie titre="Test apparié"
Quand chaque mesure d'un groupe a une partenaire précise dans l'autre, on calcule les $n$ différences. Leur moyenne $\bar{D}$, leur écart-type $S$ : la statistique est $\frac{\bar{D}}{S/\sqrt{n}}$, à comparer au nombre de Student à $n - 1$ degrés de liberté.
:::

Ce que les deux mesures ont en commun disparaît dans la différence. Le hasard qui reste est plus petit, et un petit effet devient visible.

:::point id=P2 type=nombre reponse="2"
Dans un test apparié, la différence moyenne vaut 4, et son erreur-type 2. Que vaut la statistique ?
:::

## Oui ou non {#S4}

:::propriete id=prop-proportion titre="Test sur une proportion"
Pour tester $p = p_0$ avec $n$ réponses indépendantes, l'erreur-type est $\sqrt{\frac{p_0(1 - p_0)}{n}}$. La statistique est l'écart entre la proportion observée et $p_0$, divisé par ce nombre. Il faut assez de réponses : au moins une dizaine de oui et de non attendus.
:::

On utilise $p_0$, et non la proportion observée, car le test décrit un monde où l'annonce est vraie.

:::point id=P3 type=nombre reponse="2"
On annonce 50 %. Sur 100 réponses, on observe 60 %. Que vaut la statistique ?
:::

## Choisir avant de regarder {#S5}

| Situation | Test |
|---|---|
| Deux groupes sans lien | deux moyennes indépendantes |
| Les mêmes, ou des paires | test apparié |
| Des réponses oui ou non | proportion |

:::propriete id=prop-sens titre="Un sens ou deux"
Au seuil de 5 %, un test dans les deux sens surveille 2,5 % de chaque côté : seuil $1{,}96$. Un test dans un seul sens met les 5 % du même côté : seuil $1{,}64$. Ce choix se fait avant de voir les données.
:::

:::attention
Tous ces tests supposent des mesures **indépendantes** entre elles. Vingt mesures de la même personne ne valent pas vingt personnes.
:::

:::point id=P4 type=nombre reponse="12"
On mesure 12 patients avant et après un traitement. Sur combien de nombres porte le test apparié ?
:::

## Conclure honnêtement {#S6}

:::propriete id=prop-conclure titre="Une bonne conclusion"
Elle donne la décision, la taille de l'effet et une fourchette : l'écart observé, plus ou moins environ deux erreurs-types. « Non significatif » veut dire que le hasard reste une explication possible, et non que l'effet est nul.
:::

:::point id=P5 type=nombre reponse="2"
Écart observé : 5. Erreur-type : 1,5. Avec une marge de deux erreurs-types, quelle est la plus petite valeur plausible de l'écart ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Un fonds a battu son indice de 0,3 % par mois pendant trois ans. Le gérant est-il doué ? » (exemple fictif)

--- solution ---

1. **Le bon test.** Le fonds et l'indice vivent les mêmes mois : je travaille sur les différences mensuelles.
2. **Le hasard.** Il me manque l'écart-type de ces différences. S'il vaut 1,8 %, l'erreur-type sur 36 mois est de 0,3 %.
3. **La statistique.** 0,3 ÷ 0,3 = 1 : le hasard suffit à l'expliquer.
4. **La suite.** Pour atteindre 2, il faudrait 144 mois, soit douze ans.
5. **Le doute de plus.** Combien d'autres fonds a-t-on regardés avant de choisir celui-ci ?
:::

**Ton tour.** Trouve dans l'actualité une phrase du type « A fait mieux que B ». Quelle erreur-type faudrait-il connaître pour y croire ?

## Récapitulatif {#S8}

:::resume
- Un écart se compte en erreurs-types.
- Deux groupes : on additionne les carrés, puis la racine.
- Avant et après : une différence par personne.
- Proportion : l'erreur-type vient de la valeur annoncée.
- Le test se choisit avant de voir les données.
- Non significatif n'est pas « égal ».
:::

:::references
- [mit-18-05] couvre : les tests sur une et deux moyennes, et les erreurs classiques ; en anglais.
- [cfa-programme] couvre : les tests d'hypothèses appliqués aux rendements ; en anglais.
:::
