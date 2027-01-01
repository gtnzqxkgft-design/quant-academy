## Le modèle vieillit {#S1}

:::presentation
Un modèle est bon le jour où on l'installe. Puis les clients changent, une colonne change de sens, un concurrent ouvre. Le modèle, lui, ne change pas, et il ne prévient pas. Ce chapitre apprend à suivre son erreur, à comprendre pourquoi elle monte, à écrire une règle d'alerte que l'on écoute, et à réparer, ou à revenir au simple. Les données sont fictives, sauf celles qui portent une source.
:::

:::objectifs
- Suivre l'erreur d'un modèle mois après mois.
- Reconnaître une dérive, et en chercher la cause.
- Écrire une règle d'alerte.
- Décider de réparer, ou de revenir à une règle simple.
:::

## Suivre l'erreur {#S2}

:::definition id=def-suivi titre="Le suivi"
Comparer, chaque mois, les ventes à la prévision **que l'on avait au moment de décider**. On le fait par famille de produits, et l'on suit à côté l'erreur de la règle naïve.
:::

:::methode titre="Un suivi qui tient sur une page"
1. Garder chaque prévision avec sa date. Ne jamais l'écraser par une plus récente.
2. Calculer l'erreur du mois, pour chaque famille.
3. Calculer celle de la règle naïve, sur les mêmes lignes.
4. Comparer des périodes de plusieurs mois, et non deux mois choisis.
:::

:::exemple titre="Le mois, ou le modèle ?"
L'erreur d'un modèle passe de 14 à 21 pièces. Celle de la règle naïve passe de 22 à 33. Le modèle faiblit-il ?

--- solution ---

Les deux ont augmenté de 50 %. Avant, le modèle faisait $14 \div 22 = 64\,\%$ de l'erreur naïve. Après, $21 \div 33 = 64\,\%$. Son avance n'a pas changé : c'est la période qui est plus difficile.
:::

:::attention
Un total peut rester calme pendant qu'une famille s'effondre. Lis les lignes qui bougent, et non la dernière ligne du tableau.
:::

:::point id=P1 type=nombre unite="%" reponse="25"
À la mise en route, l'erreur était de 12 pièces. Ce mois-ci, elle est de 15. De combien de pour cent a-t-elle augmenté ?
:::

## Pourquoi un modèle vieillit {#S3}

:::definition id=def-derive titre="La dérive"
Un modèle **dérive** quand le monde ne ressemble plus aux données qui l'ont formé. Trois causes fréquentes : les clients changent, une donnée change de sens, ou le modèle modifie lui-même ce qu'il mesure.
:::

:::propriete id=prop-signe titre="Le même côté, plusieurs fois de suite"
Si un modèle n'a pas de préférence, chaque erreur a une chance sur deux d'être positive, sans dépendre des autres. La chance que $n$ erreurs de suite soient toutes du même côté vaut $\frac{1}{2^{n-1}}$.
:::

:::demonstration de=prop-signe
La première erreur tombe d'un côté ou de l'autre : peu importe lequel. Chacune des $n - 1$ suivantes doit tomber du même côté, avec une chance de $\frac{1}{2}$. Les erreurs sont supposées indépendantes, donc on multiplie : $\left(\frac{1}{2}\right)^{n-1}$. Pour six erreurs, cela fait $\frac{1}{32}$, environ 3 %. Ce n'est pas impossible. C'est assez rare pour aller voir.
:::

:::exemple titre="La grippe et le moteur de recherche"
Un outil estimait la grippe d'après les recherches faites sur Internet. Selon une étude de 2014, il a visé trop haut 100 semaines sur 108 à partir d'août 2011. Il disposait pourtant d'énormément de données. Pourquoi ?

--- solution ---

Les auteurs mettent en cause, entre autres, le moteur de recherche lui-même : il change sans cesse, et il influence ce que les gens cherchent. L'outil mesurait à la fois la grippe et le moteur. Une grande quantité de données ne répare pas une mesure dont le sens bouge.
:::

:::attention
Quand un modèle décide de ce qui est en rayon, il peut avoir raison sans le mériter : pas de stock, donc pas de ventes, donc une prévision de zéro « juste ».
:::

:::point id=P2 type=nombre unite="pièces" reponse="9"
Ventes moins prévision, sur quatre semaines : +16, –4, +14, +10. Quel est l'écart moyen, avec les signes ?
:::

## La règle d'alerte {#S4}

:::definition id=def-alerte titre="Une règle d'alerte"
Une phrase écrite d'avance, qui dit **à partir de quand** quelqu'un doit regarder, **qui** regarde, et **quoi** faire ensuite. Exemple : « Deux mois de suite au-delà de la normale plus deux écarts types. »
:::

:::python
```python
normale = [12, 9, 14, 10, 11, 10]
m = sum(normale) / 6
var = sum((x - m) ** 2
          for x in normale) / 5
seuil = m + 2 * var ** 0.5
print(m, round(seuil, 1))

suite = 0
mois = [13, 16, 12, 15, 17]
for n, e in enumerate(mois, 1):
    suite = suite + 1 if e > seuil else 0
    if suite == 2:
        print('alerte au mois', n)
```
```sortie
11.0 14.6
alerte au mois 5
```
:::

:::attention
Deux erreurs sont possibles : sonner pour rien, ou sonner trop tard. Un seuil plus haut réduit la première et augmente la seconde. Choisis selon ce que coûte chacune.
:::

:::point id=P3 type=nombre unite="pièces" reponse="25"
L'erreur normale est de 18 pièces, avec un écart type de 3,5. La règle sonne à deux écarts types au-dessus. Quel est le seuil ?
:::

## Réparer, ou revenir au simple {#S5}

:::definition id=def-secours titre="Le plan de secours"
Une règle simple, déjà prête, que quelqu'un sait lancer le matin même. Souvent, c'est la règle naïve, retouchée par une personne qui connaît le magasin.
:::

:::methode titre="Quand l'erreur monte"
1. Vérifier les données : arrivent-elles, et veulent-elles dire la même chose ?
2. Trouver la famille et la date où l'erreur commence.
3. Parler aux gens du terrain.
4. Mettre à part les mois exceptionnels.
5. Refaire apprendre, avec plusieurs longueurs de passé, et garder celle qui gagne sur des semaines cachées.
6. Si rien ne bat la règle naïve, revenir à elle.
:::

:::exemple titre="Le printemps 2020"
En avril 2020, le premier mot cherché sur un grand site de vente était « papier toilette », en anglais. Des systèmes de stock entraînés sur des années normales se sont trompés. Fallait-il les faire réapprendre sur ce mois-là ?

--- solution ---

Pas seulement sur lui. Un mois de stocks de précaution ne dit pas ce que les gens achèteront en octobre. Les entreprises qui suivaient leurs systèmes de près ont pu les corriger à la main. On étiquette la période, on reprend la main, puis on refait apprendre quand les habitudes se posent.
:::

:::point id=P4 type=nombre unite="mois" reponse="4"
Refaire un modèle coûte 2 400 € et enlève 5 points d'erreur. Chaque point vaut 120 € par mois. En combien de mois est-ce remboursé ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Les pantoufles de taille 38"
Ma tante tricotait des pantoufles à toute la famille. Elle avait noté les tailles dans un carnet, en 1998. Mon cousin faisait alors du 38. Il a maintenant trente-six ans, et des pieds de déménageur. Chaque hiver, il recevait du 38. Que faisait-il ?

--- solution ---

Il les mettait pour la photo. Le talon dehors. Il marchait comme un canard jusqu'au fauteuil, et il disait qu'elles étaient chaudes. L'hiver dernier, elle n'y voyait plus assez pour tricoter. Il a pris le carnet. Il a barré 38, il a écrit 45. Puis il s'est assis à côté d'elle, et il lui a demandé de lui apprendre. La première pantoufle fait à peu près du 41.
:::

## Récapitulatif {#S7}

:::resume
Un modèle vieillit sans prévenir. Garde chaque prévision avec sa date, et compare son erreur à celle de la règle naïve, famille par famille. Des erreurs du même côté annoncent une dérive. Écris une alerte que l'on écoute, et vérifie d'abord les données. Mets à part les mois exceptionnels. Garde une règle simple, prête à servir.
:::

:::references
- [lazer-google-flu-2014] couvre : un outil nourri de recherches en ligne, et pourquoi il a dérivé.
- [heaven-pandemie-2020] couvre : des modèles surpris par le printemps 2020.
- [hyndman-prevision] couvre : l'analyse des erreurs d'une prévision.
:::
