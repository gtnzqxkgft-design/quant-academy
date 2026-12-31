## Fin août, chez le glacier {#S1}

:::presentation
Commander, c'est parier sur le mois prochain. Ce chapitre compare trois méthodes simples à faire au tableur : la moyenne mobile, le lissage exponentiel et le même mois de l'an dernier. Il montre aussi comment prévoir plusieurs mois avec une tendance et une saison, puis comment choisir une méthode avec des mois gardés de côté. Tous les commerces cités sont inventés.
:::

:::objectifs
- Calculer une moyenne mobile et dire quand elle est en retard.
- Corriger une prévision avec un lissage exponentiel.
- Retirer une saison, prolonger une tendance, puis remettre la saison.
- Comparer trois méthodes au tableur sur six mois cachés.
:::

## La moyenne qui avance {#S2}

:::definition id=def-mobile titre="Moyenne mobile"
La moyenne des derniers mois connus, utilisée comme prévision du mois suivant. Le nombre de mois retenus s'appelle la fenêtre. Quand un mois arrive, le plus ancien sort.
:::

:::propriete id=prop-retard titre="Calme ou rapide"
Une fenêtre longue calme le hasard, mais suit lentement un vrai changement. Si les ventes montent de $h$ chaque mois, une moyenne sur trois mois est trop basse de $2h$.
:::

:::exemple titre="Au tableur"
Les ventes sont en colonne B, à partir de la ligne 2. Quelle formule prévoit le mois de la ligne 5 avec une fenêtre de trois mois ?

--- solution ---

`=MOYENNE(B2:B4)`, que l'on recopie vers le bas. Elle devient `=MOYENNE(B3:B5)` sur la ligne 6. La ligne prévue n'est pas dans la plage : le jour de la prévision, on ne la connaît pas.
:::

:::point id=P1 type=nombre reponse="87"
Ventes des trois derniers mois : 70, 100, puis 91. Que prévoit la moyenne mobile sur trois mois ?
:::

## Corriger une part de l'erreur {#S3}

:::definition id=def-lissage titre="Lissage exponentiel"
La nouvelle prévision est l'ancienne, plus une part $\alpha$ de l'écart. Avec $P$ la prévision et $V$ la vente : $P + \alpha (V - P)$. C'est aussi $\alpha V + (1 - \alpha) P$. Le nombre $\alpha$ est compris entre 0 et 1.
:::

:::exemple titre="Pourquoi « exponentiel » ?"
Avec $\alpha = 0{,}2$, combien pèsent les dernières ventes dans la prévision ?

--- solution ---

La dernière vente pèse 20 %. Celle d'avant pèse $0{,}8 \times 20 = 16$ %. Celle d'encore avant, $0{,}8 \times 16 = 12{,}8$ %. À chaque mois de plus, on multiplie par 0,8 : le passé s'efface peu à peu, sans disparaître d'un coup.
:::

:::methode titre="Le faire au tableur"
1. Mettre la valeur de $\alpha$ dans une cellule, et nommer cette cellule `alpha`.
2. Prendre la première vente comme première prévision.
3. Si la vente est en B5 et la prévision en C5, écrire en C6 : `=alpha*B5+(1-alpha)*C5`.
4. Recopier vers le bas, puis changer `alpha` pour voir la courbe bouger.
:::

:::attention
Ce lissage simple ne connaît ni la tendance ni la saison. Si les ventes montent longtemps, il reste en retard, comme la moyenne mobile. Il faut alors traiter la tendance et la saison à part : c'est l'objet de la partie suivante.
:::

:::point id=P2 type=nombre reponse="310"
Prévision : 300. Vente : 350. Avec $\alpha = 0{,}2$, quelle est la prochaine prévision ?
:::

## Retirer la saison, puis la remettre {#S4}

:::definition id=def-tendance titre="Tendance et saison"
La tendance est une direction qui dure : les ventes montent ou descendent sur de longs mois. La saison est un mouvement qui revient au même moment chaque année.
:::

:::definition id=def-coefficient titre="Coefficient saisonnier"
Les ventes d'un mois divisées par celles d'un mois moyen. À 1,5, le mois vend une fois et demie un mois moyen. À 0,7, il vend 30 % de moins.
:::

:::attention
Diviser par le mois moyen de l'année suppose un niveau à peu près stable et une année sans accident. Si les ventes montent pendant l'année, ce calcul gonfle les coefficients des derniers mois et réduit ceux des premiers. Divise alors chaque mois par le niveau de la tendance à ce moment-là. Dans tous les cas, fais la moyenne des coefficients de plusieurs années : une seule ne sépare pas la saison du hasard.
:::

:::exemple titre="Retour chez le glacier"
Cette année, août donne 500 bacs. L'an dernier : 480 en août, 200 en septembre. Que prévoir pour septembre ?

--- solution ---

Août a progressé : $500 \div 480 \approx 1{,}04$. On applique cette hausse au septembre de l'an dernier : $200 \times 1{,}04 \approx 208$ bacs. On suppose que septembre progressera comme août, ce qui reste à surveiller.
:::

:::methode titre="Prévoir avec une tendance et une saison"
1. Retirer la saison : diviser chaque mois par son coefficient. On obtient des niveaux.
2. Mesurer la hausse par mois : l'écart entre deux niveaux éloignés, divisé par le nombre de mois qui les séparent. Si les niveaux sautent, comparer plutôt les moyennes de deux périodes.
3. Prolonger : partir du dernier niveau de la tendance et ajouter la hausse, une fois par mois.
4. Remettre la saison : multiplier chaque niveau par le coefficient du mois visé.
5. Écrire l'hypothèse : la hausse continue au même rythme. Plus le mois est loin, plus elle est fragile.
:::

:::exemple titre="Douze mois d'avance"
Une boutique vend en moyenne 100 articles par mois la première année et 124 la deuxième. La hausse est régulière. Ses coefficients saisonniers, mesurés après retrait de la tendance : 1,2 en janvier, 0,6 en juillet, 1,4 en décembre. Comment prévoir la troisième année ?

--- solution ---

**La hausse.** Les milieux des deux années sont séparés de 12 mois : $(124 - 100) \div 12 = 2$ articles par mois.

**Le dernier niveau.** La moyenne de 124 décrit le milieu de la deuxième année, entre juin et juillet. Décembre est 5,5 mois plus loin : $124 + 5{,}5 \times 2 = 135$.

**Un coefficient, pour vérifier.** Ce décembre a donné 189 ventes : $189 \div 135 = 1{,}4$. On a divisé par le niveau de décembre, pas par le mois moyen de l'année.

**Les niveaux suivants.** Janvier : $135 + 2 = 137$. Juillet, sept mois après décembre : $135 + 7 \times 2 = 149$. Décembre : $135 + 12 \times 2 = 159$.

**La saison remise.** Janvier : $137 \times 1{,}2 \approx 164$. Juillet : $149 \times 0{,}6 \approx 89$. Décembre : $159 \times 1{,}4 \approx 223$.

**Au tableur.** Mets 135 en D2 et les douze coefficients de E3 à E14. Écris `=D2+2` en D3 et `=D3*E3` en F3, puis recopie les deux formules jusqu'à la ligne 14 : tu as les douze mois. Tout cela suppose que la hausse de 2 par mois continue.
:::

:::attention
Le calendrier peut déplacer une saison. Une fête qui passe de mars à avril fausse la comparaison d'un mois avec le même mois de l'an dernier.
:::

:::point id=P3 type=nombre reponse="200"
On attend un mois moyen de 250 ventes. Le mois à prévoir a un coefficient saisonnier de 0,8. Combien de ventes prévois-tu ?
:::

## Garder des mois de côté {#S5}

:::definition id=def-ecart titre="Écart moyen sans les signes"
On prend l'écart de chaque mois entre prévu et vendu, on enlève le signe, puis on fait la moyenne. Avec les signes, une erreur vers le haut cacherait une erreur vers le bas. Au tableur, `ABS` enlève le signe.
:::

:::methode titre="Choisir une méthode"
1. Cacher les six derniers mois. Pour un article saisonnier, en cacher douze si l'historique le permet.
2. Régler chaque méthode sur les mois d'avant.
3. Prévoir les mois cachés un par un, avec seulement ce que l'on savait à ce moment-là.
4. Comparer les écarts moyens, avec celui de la méthode naïve : recopier le dernier mois.
5. Garder la meilleure, puis la régler de nouveau sur tous les mois.
:::

:::exemple titre="Trois méthodes à l'examen"
Voici trente mois de ventes de crème solaire (nombres inventés). Recopie-les en colonne B, de la ligne 2 à la ligne 31.

- Année 1, de janvier à décembre : 20, 24, 40, 60, 90, 130, 160, 150, 80, 40, 24, 20.
- Année 2, de janvier à décembre : 22, 26, 42, 66, 96, 140, 170, 162, 84, 42, 26, 22.
- Année 3, de janvier à juin : 24, 26, 49, 69, 104, 153.

Les six derniers mois, lignes 26 à 31, servent d'examen. Les réglages sont fixés d'avance : une fenêtre de trois mois et $\alpha = 0{,}5$. Quelle méthode garder ?

--- solution ---

**Les prévisions.** Écris ces formules, puis recopie-les jusqu'à la ligne 31.

- Moyenne mobile, en C26 : `=MOYENNE(B23:B25)`.
- Lissage, en D2 : `=B2`. Puis en D3 : `=alpha*B2+(1-alpha)*D2`.
- Même mois de l'an dernier, douze lignes plus haut, en E26 : `=B14`.
- Méthode naïve, en F26 : `=B25`.

**Les écarts.** En G26, `=ABS(C26-B26)` donne l'écart de la moyenne mobile. Recopie jusqu'à la ligne 31, puis calcule `=MOYENNE(G26:G31)`. Fais de même pour D, E et F.

**Les résultats, de janvier à juin.**

- Moyenne mobile : écarts 6, 2, 25, 36, 56, 79. Moyenne : $204 \div 6 = 34$.
- Lissage : écarts arrondis 13, 5, 21, 30, 50, 74. Moyenne : environ 32,2.
- Même mois de l'an dernier : écarts 2, 0, 7, 3, 8, 13. Moyenne : $33 \div 6 = 5{,}5$.
- Méthode naïve : écarts 2, 2, 23, 20, 35, 49. Moyenne : $131 \div 6 \approx 21{,}8$.

Le même mois de l'an dernier l'emporte. Les deux autres font moins bien que la méthode naïve : elles traînent derrière la montée vers l'été.

**Ce que le test ne dit pas.** Il ne couvre que janvier à juin. On refait donc le calcul sur les six mois d'avant, de juillet à décembre de l'année 2, lignes 20 à 25. Écarts moyens : environ 60,8 pour la moyenne mobile, 52,1 pour le lissage, 5,3 pour le même mois de l'an dernier et 29,7 pour la méthode naïve. Ici, le classement tient sur les douze mois. Il aurait pu changer.
:::

:::attention
Pour un article saisonnier, six mois cachés ne jugent qu'une partie de l'année. Teste sur douze mois, ou sur plusieurs périodes, quand l'historique le permet. Le classement vaut aussi pour cet article seulement : un article sans saison peut en donner un autre.
:::

:::attention
Plus on essaie de réglages sur les mêmes mois cachés, plus le meilleur résultat doit à la chance. Son écart sur les mois à venir sera souvent plus grand.
:::

:::point id=P4 type=nombre reponse="12"
Sur trois mois cachés, prévu moins vendu vaut +10, −18 et +8. Quel est l'écart moyen, sans les signes ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment prévoyez-vous les ventes du mois prochain ? »"
On regarde l'allure des ventes, on teste, puis on annonce un nombre et sa marge.

--- solution ---

« Je regarde d'abord s'il y a une tendance ou une saison, puis je compare deux ou trois méthodes simples sur des mois que j'ai cachés : six, ou douze si l'article est saisonnier. Je retiens celle qui se trompe le moins, à condition qu'elle batte la recopie du dernier mois, et je donne sa prévision avec son écart moyen. »
:::

## Récapitulatif {#S7}

:::resume
- La moyenne mobile calme le hasard et traîne derrière une tendance.
- Le lissage corrige une part $\alpha$ de la dernière erreur.
- Tendance et saison : retirer, prolonger, remettre.
- Un coefficient saisonnier se mesure sur plusieurs années.
- On choisit sur des mois cachés, les plus récents.
- Une prévision se donne avec son écart moyen et ses hypothèses.
:::

:::references
- [hyndman-prevision] couvre : la prévision, dans un manuel libre dont les exemples sont en R. En anglais.
- [mit-esd-260j] couvre : la prévision et les stocks vus par un responsable. En anglais.
:::
