## Aussi bien que l'an dernier ? {#S1}

:::presentation
Un modèle de prévision coûte du temps et de l'argent. Fait-il mieux qu'une phrase comme « comme l'an dernier » ? Ce chapitre construit cette règle simple, mesure l'erreur de chacun, organise un test qui respecte le temps, puis décide s'il faut adopter le modèle. Les données sont fictives, sauf celles qui portent une source.
:::

:::objectifs
- Écrire la règle naïve qui convient à un produit.
- Mesurer la part d'erreur qu'un modèle enlève.
- Tester un modèle en avançant dans le temps.
- Refuser un modèle qui ne paie pas son coût.
:::

## La règle la plus simple {#S2}

:::definition id=def-naive titre="La prévision naïve"
Une règle **naïve** recopie une valeur passée. La dernière connue, pour un produit régulier. La même période un an plus tôt, pour un produit de saison : on dit alors **naïve saisonnière**.
:::

:::methode titre="Écrire sa règle naïve"
1. Le produit a-t-il une saison ? Si non, recopier la dernière semaine.
2. Si oui, chercher la semaine qui ressemble, un an plus tôt.
3. Déplacer les fêtes mobiles, et écarter une année anormale.
4. Ajuster d'un seul pourcentage si l'activité a changé.
:::

:::exemple titre="Trois produits"
Un magasin vend du sel, des parasols et des œufs de Pâques. Quelle règle naïve pour chacun ?

--- solution ---

Le sel : comme la semaine dernière. Les parasols : comme la même semaine, l'an dernier. Les œufs : comme la semaine de Pâques de l'an dernier, même si son numéro a changé. Trois règles, trois lignes.
:::

:::attention
« Naïve » ne veut pas dire « mauvaise ». C'est le point de départ de toute comparaison. Un projet qui ne la mesure pas ne peut pas savoir s'il a réussi.
:::

:::point id=P1 type=nombre unite="pièces" reponse="357"
L'an dernier, la même semaine, on a vendu 340 pièces. Depuis, l'activité a grandi de 5 %. Que prévoit la règle « comme l'an dernier, ajustée » ?
:::

## Se tromper moins que la règle {#S3}

:::definition id=def-score titre="L'erreur, puis la part enlevée"
L'**erreur absolue moyenne** est la moyenne des écarts entre le prévu et le réel, sans les signes. La **part d'erreur enlevée** compare le modèle à la règle : $1 - \frac{E_m}{E_n}$, où $E_m$ est l'erreur du modèle et $E_n$ celle de la règle naïve.
:::

:::propriete id=prop-signe titre="Les signes cachent des erreurs"
La moyenne des écarts avec leurs signes est, en valeur absolue, au plus égale à l'erreur absolue moyenne.
:::

:::demonstration de=prop-signe
Pour deux écarts $a$ et $b$, on a $|a+b| \leq |a| + |b|$ : s'ils sont de même signe, c'est une égalité ; sinon, ils se compensent en partie. En ajoutant les écarts un par un, on obtient $|e_1 + \ldots + e_n| \leq |e_1| + \ldots + |e_n|$. On divise par $n$. La moyenne avec signes peut donc valoir zéro alors que chaque semaine est fausse.
:::

:::python
```python
vrai = [100, 140, 90]
helios = [110, 125, 95]
regle = [120, 130, 105]

def erreur(vrai, prevu):
    t = 0
    for v, p in zip(vrai, prevu):
        t = t + abs(v - p)
    return t / len(vrai)

em = erreur(vrai, helios)
en = erreur(vrai, regle)
print(em, en)
print(round(100*(1 - em/en), 1))
```
```sortie
10.0 15.0
33.3
```
:::

:::exemple titre="Le total et les articles"
Un modèle prévoit 120 bleus et 80 rouges. On vend 80 bleus et 120 rouges. Quelle est l'erreur sur le total ? Et par article ?

--- solution ---

Sur le total : 200 prévus, 200 vendus, zéro erreur. Par article : 40 et 40, donc 40 en moyenne. On commande des bleus et des rouges, pas un total. C'est la seconde erreur qui remplit, ou qui vide, le rayon.
:::

:::attention
Une bonne moyenne peut cacher un mauvais résultat sur les articles qui comptent le plus. Calcule l'erreur à part pour les plus vendus.
:::

:::point id=P2 type=nombre unite="%" reponse="15"
La règle naïve se trompe de 40 pièces en moyenne. Le modèle se trompe de 34 pièces. Quelle part de l'erreur enlève-t-il, en pour cent ?
:::

## Un test qui respecte le temps {#S4}

:::definition id=def-temps titre="Le test dans le temps"
On construit le modèle sur les semaines anciennes. On prévoit les suivantes sans les regarder. On compare, on ajoute ces semaines, et l'on recommence. La **distance** de prévision est le nombre de semaines entre le jour où l'on prévoit et le jour prévu.
:::

:::exemple titre="La bonne distance"
Un fournisseur livre en six semaines. Un modèle se trompe de 5 % pour demain et de 22 % à six semaines. La règle « comme l'an dernier » se trompe de 18 % à toute distance. Lequel choisir ?

--- solution ---

À six semaines, la règle : 18 contre 22. C'est le jour de la commande qu'il faut savoir. Le 5 % est vrai, et il arrive trop tard. On peut garder le modèle pour répartir le stock entre les magasins, la veille.
:::

:::attention
Ne mélange pas les semaines au hasard : le modèle verrait des jours venus après. Et garde une dernière période que personne n'a regardée, surtout si tu as essayé beaucoup de réglages.
:::

:::point id=P3 type=nombre unite="tests" reponse="6"
On a 120 semaines de ventes. On construit sur les 90 premières, puis on prévoit 5 semaines à chaque test, et l'on avance d'autant. Combien de tests fait-on ?
:::

## Adopter, ou garder la règle {#S5}

:::definition id=def-adopter titre="La règle de décision"
On adopte un modèle s'il fait mieux que la règle naïve, sur des semaines cachées, à la bonne distance, et si ce gain vaut plus que son coût : calcul, entretien et surveillance.
:::

:::exemple titre="Un très grand concours"
Un concours de prévision a porté sur de vraies ventes de Walmart, avec 5 507 équipes. Qu'a-t-il appris sur les méthodes simples ?

--- solution ---

Un lissage exponentiel, méthode classique, a fait mieux que 92,5 % des équipes. L'équipe gagnante a pourtant fait 22,4 % de mieux que ce lissage. On peut donc battre une méthode simple, mais il faut le prouver : la plupart des équipes ne l'ont pas fait.
:::

:::attention
Une étude sur plus de 60 000 prévisions dans quatre entreprises montre que les petites corrections à la main dégradent souvent le résultat, et que les corrections vers le haut réussissent moins. On corrige quand on sait quelque chose, et l'on écrit quoi.
:::

:::point id=P4 type=nombre unite="€" reponse="15000"
Un modèle enlève 8 points d'erreur. Chaque point vaut 7 000 € par an. Le modèle coûte 41 000 € par an. Quel est le gain net ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le carnet des hirondelles"
Mon voisin notait le jour où les hirondelles arrivaient, chaque printemps, depuis 1971. Il disait : « Ce sera le 9 avril. » Il se trompait de deux jours, à peine. L'année où il est tombé malade, il m'a donné le carnet. Qu'ai-je écrit ?

--- solution ---

Le 9 avril, rien. Le 10, rien. Le 11 au matin, j'en ai vu une, sur le fil. J'ai couru à l'hôpital avec le carnet. Il dormait. J'ai écrit la date, et j'ai laissé la page ouverte. Le soir, il y avait une ligne de plus, toute tremblée : « À peu près à l'heure. »
:::

## Récapitulatif {#S7}

:::resume
Écris d'abord la règle naïve : la semaine dernière, ou la même semaine l'an dernier. Mesure les erreurs sans leurs signes, et la part que le modèle enlève. Teste en avançant dans le temps, à la distance du fournisseur. Adopte le modèle si son gain dépasse son coût. Sinon, garde la règle.
:::

:::references
- [hyndman-prevision] couvre : les méthodes simples de prévision, dont la règle naïve saisonnière.
- [occam-m5-2021] couvre : la place d'une méthode simple dans le concours sur les ventes de Walmart.
- [m5-preprint] couvre : l'organisation de ce concours.
- [fildes-ajustements-2009] couvre : l'effet des corrections à la main.
:::
