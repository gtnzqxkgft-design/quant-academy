## Regarder, puis fabriquer {#S1}

:::presentation
Dans la mode, on décide souvent six à neuf mois avant la vente. Le groupe espagnol de Zara a construit sa réputation sur un délai bien plus court : une étude de cas donne quinze jours ouvrés, en moyenne, du dessin au magasin. Ce chapitre cherche ce que cette vitesse rapporte, ce qu'elle coûte, et ce qu'elle cache. Les sources n'ont pas toutes la même qualité : le texte le dit à chaque fois. Les ateliers et les prix des exercices sont fictifs.
:::

:::objectifs
- Relancer une série d'après ses premières ventes.
- Dire combien d'invendus paient un atelier proche.
- Calculer un prix moyen entre plein tarif et soldes.
- Juger la vitesse avec autre chose que l'argent.
:::

## Un petit lot, puis on regarde {#S2}

:::definition id=def-essai titre="Lancer, regarder, relancer"
Fabriquer un **premier lot petit**, observer les ventes, puis décider de relancer ou d'arrêter. Chaque série sert à deux choses : vendre, et apprendre. Cela n'a d'intérêt que si la relance arrive avant la fin de la saison.
:::

:::exemple titre="Un essai dans de vrais magasins"
Felipe Caro et Jérémie Gallien ont aidé Zara à répartir ses vêtements entre ses magasins. Ils ont testé leur méthode sur le terrain. Ils annoncent 3 à 4 % de ventes en plus, soit environ 275 millions de dollars pour 2007. Est-ce beaucoup ?

--- solution ---

En pourcentage, c'est modeste. En argent, c'est énorme, parce que le groupe est grand. Et surtout, c'est **mesuré** : l'essai était contrôlé, avec une comparaison. Beaucoup de récits sur Zara donnent des nombres plus spectaculaires, sans dire comment on les a obtenus. Trois pour cent bien mesurés valent mieux que trente pour cent racontés. Ce gain venait de la répartition, et non du dessin des robes.
:::

:::attention
Le rythme de la première semaine ne tient pas toujours. Relance par petites quantités si l'atelier est assez proche pour recommencer.
:::

:::point id=P1 type=nombre unite="robes" reponse="140"
Premier lot : 400 robes. On en vend 90 par semaine, et la saison dure 6 semaines en tout. Combien faut-il en relancer ?
:::

## Le prix de la proximité {#S3}

:::definition id=def-proche titre="Payer pour décider tard"
Un atelier proche coûte plus cher par pièce. En échange, il laisse voir les premières ventes avant de s'engager. On paie donc un **surcoût certain** pour éviter des **invendus probables**.
:::

:::propriete id=prop-seuil titre="Le nombre d'invendus à éviter"
L'atelier proche coûte $s$ de plus par pièce, sur $v$ pièces. Une invendue fait perdre $l$, avec $l > 0$. L'atelier proche est le meilleur choix dès qu'il évite plus de $\frac{s \times v}{l}$ invendues, même sans compter les ventes gagnées.
:::

:::demonstration de=prop-seuil
Le surcoût total vaut $s \times v$. Si l'on évite $u$ invendues, on économise $u \times l$. Le bilan est $u \times l - s \times v$. Il est positif exactement quand $u \times l > s \times v$. On divise par $l$, qui est positif : le sens de l'inégalité ne change pas, et l'on obtient $u > \frac{s \times v}{l}$. Si en plus on vend des pièces que l'usine lointaine n'aurait pas pu livrer à temps, le bilan est encore meilleur.
:::

:::python
```python
def seuil(s, v, l):
    return s * v / l

for l in (5, 10, 15, 30):
    print(l, seuil(3, 1000, l))
```
```sortie
5 600.0
10 300.0
15 200.0
30 100.0
```
:::

:::exemple titre="Près pour la mode, loin pour le reste"
On lit souvent que Zara coud tout près de chez elle. En 2024, son groupe travaillait avec 6 615 usines, dans cinquante pays, et presque 60 % étaient en Asie. L'histoire est-elle fausse ?

--- solution ---

Elle est incomplète. Le groupe dit s'appuyer sur des fournisseurs proches, en Espagne, au Portugal, au Maroc et en Turquie, pour ce qui doit arriver vite. Le reste vient de plus loin. C'est logique : on paie la proximité pour ce que l'on ne sait pas prévoir. Mais un nombre d'usines ne dit pas quelle part des vêtements vient d'où. Cette part, nous ne l'avons pas trouvée dans les sources lues.
:::

:::attention
Pour un produit facile à prévoir, la proximité ne rapporte presque rien. Elle coûte pourtant le même prix.
:::

:::point id=P2 type=nombre unite="robes" reponse="200"
L'atelier proche coûte 3 € de plus par robe, sur 800 robes. Une robe invendue fait perdre 12 €. Combien d'invendues faut-il éviter pour que cela vaille la peine ?
:::

## Plein tarif, ou soldé {#S4}

:::definition id=def-plein titre="Le prix moyen"
Chaque prix, multiplié par sa **part** des ventes, puis additionné. C'est ce que la caisse reçoit vraiment par pièce. Le prix affiché n'en est que le début.
:::

:::exemple titre="Quatre-vingt-cinq contre soixante"
Un résumé de cours mis en ligne affirme que Zara vend 85 % de ses vêtements au prix fort, contre 60 % en moyenne dans le métier. Un autre site donne 60 à 70 % pour les autres. Que peut-on en faire ?

--- solution ---

On peut s'en servir pour s'exercer, et pas pour conclure. Ces nombres se recopient d'un site à l'autre, et nous n'avons pas trouvé le document d'origine. Le sens est crédible : avec moins d'invendus, on solde moins. La taille de l'écart, elle, reste à vérifier. Dans un rapport, on écrirait : « selon une source secondaire, non datée ».
:::

:::attention
Une remise de 50 % ne divise pas le gain par deux. Elle peut l'effacer presque entièrement, parce que le coût ne bouge pas.
:::

:::point id=P3 type=nombre unite="€" reponse="41"
70 % des robes sont vendues 50 €. Les autres sont soldées à 20 €. Quel est le prix moyen d'une robe ?
:::

## L'envers de la vitesse {#S5}

:::definition id=def-envers titre="L'envers d'un modèle rapide"
Ce que le bilan de l'entreprise ne montre pas : la quantité totale fabriquée, la durée d'usage, l'eau, le tissu, les conditions de travail. Moins d'invendus et plus de vêtements peuvent arriver **en même temps**.
:::

:::methode titre="Poser la question jusqu'au bout"
1. De combien d'invendus parle-t-on ?
2. Combien de pièces sont vendues, en tout ?
3. Combien de fois sont-elles portées ?
4. Qui les a faites, et à quelles conditions ?
5. Que ne sait-on pas ?
:::

:::exemple titre="Soixante pour cent de plus"
Le World Resources Institute rapporte qu'en 2014, on achetait 60 % de vêtements de plus qu'en 2000, et qu'on les gardait deux fois moins longtemps. Une marque rapide en est-elle responsable ?

--- solution ---

Pas seule, et pas sans part. Toute la mode a accéléré, et les clients ont suivi avec plaisir. Une marque qui se trompe moins jette moins de robes neuves : c'est un vrai progrès. Une marque qui renouvelle sa vitrine chaque semaine donne aussi envie de revenir. Les deux sont vrais. Une étude de cas de l'université Columbia porte d'ailleurs ce titre : le dilemme de Zara. Un dilemme n'est pas une accusation. C'est un endroit où il faut choisir.
:::

:::attention
« Peu d'invendus » parle des pièces que personne n'achète. Cela ne dit rien de celles que l'on porte trois fois.
:::

:::point id=P4 type=nombre unite="€" reponse="1.8"
Une chemise à 24 € est portée 8 fois. Une autre, à 60 €, est portée 50 fois. Quelle est la différence de coût, chaque fois qu'on les porte ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le pull trop vite fait"
Ma tante tricote. Pour ma naissance, elle avait juré de finir un pull avant que je sorte de la maternité. Elle a réussi. Il avait une manche plus longue que l'autre. Qu'est-il devenu ?

--- solution ---

On me l'a mis quand même, et l'on a roulé la manche. Puis mon frère l'a eu, puis ma cousine, puis le petit voisin, dont les parents venaient d'arriver et n'avaient rien. Il est revenu un jour dans un sac, lavé, avec un mot. Ma tante l'a repris pour corriger la manche. Ma mère l'a arrêtée. « Ne touche à rien. » Il a habillé quatre enfants. Il est dans une boîte, et l'on roule encore la manche, sur la photo, quand on la regarde.
:::

## Récapitulatif {#S7}

:::resume
Un petit lot apprend ce qu'une réunion devine. Un atelier proche coûte plus, et il se paie avec les invendus évités. Le prix moyen compte plus que l'étiquette. Une source recopiée reste une seule source. Et la vitesse se juge aussi au nombre de fois où l'on porte ce qu'elle a produit.
:::

:::references
- [zara-columbia] couvre : les quinze jours ouvrés, et le dilemme.
- [zara-hbr-2004] couvre : l'étude la plus citée sur ce modèle.
- [zara-harvard-d3] couvre : les commandes deux fois par semaine.
- [caro-gallien-2010] couvre : l'essai dans de vrais magasins.
- [zara-usines-2024] couvre : les usines du groupe en 2024.
- [zara-plein-prix] couvre : la part au prix fort, source secondaire.
- [wri-mode] couvre : les vêtements achetés et gardés.
:::
