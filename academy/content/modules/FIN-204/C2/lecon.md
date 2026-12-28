## Un chiffre que l'on peut prévoir {#S1}

:::presentation
Un mardi matin, l'inflation d'un pays tombe : $5{,}0$ %. Le mois suivant : $3{,}2$ %. Les prix ont-ils baissé ? Non, ils ont encore monté. Rien n'est truqué, et tu peux même donner le second chiffre un mois à l'avance. L'inflation et le chômage sont les deux nombres les plus commentés du monde, et les plus mal lus. Ce chapitre apprend à voir ce qu'il y a dedans.
:::

:::objectifs
- Calculer une inflation sur un an à partir d'indices, et prévoir la prochaine.
- Peser un panier, puis en retirer ce qui saute : l'inflation sous-jacente.
- Compter un placement en paniers : démontrer et utiliser le taux réel.
- Lire un taux de chômage sans se faire piéger par ceux qui ne cherchent plus.
- Expliquer la relation de Phillips, et pourquoi elle n'est pas stable.
:::

Brumel est un pays fictif. Son indice des prix vaut $123{,}9$ ce mois-ci. Il valait $118{,}0$ un an plus tôt, avant que l'énergie ne bondisse d'un coup.

:::definition id=def-glissement titre="Le glissement annuel"
L'**inflation sur un an**, ou glissement annuel, compare l'indice des prix d'un mois à celui du **même mois** de l'année passée : $\frac{\text{indice du mois}}{\text{indice un an plus tôt}} - 1$.
:::

Chaque mois, les deux bouts de la comparaison avancent d'un cran. Un mois entre dans le calcul, un autre en sort. Si celui qui sort était un mois de forte hausse, le chiffre baisse, même quand les prix continuent de monter. C'est l'**effet de base**.

:::exemple titre="Prévoir le prochain chiffre"
Exemple fictif. L'indice vaut $131{,}0$, contre $123{,}6$ un an plus tôt : $6{,}0$ % sur un an. Les prix montent de $0{,}4$ % par mois. L'an dernier, l'indice du mois suivant valait déjà $126{,}0$. Quel sera le prochain chiffre ?

--- solution ---

1. Le bout neuf : $131{,}0 \times 1{,}004 \approx 131{,}5$.
2. Le bout ancien : $126{,}0$, et non plus $123{,}6$.
3. $131{,}5 / 126{,}0 \approx 1{,}044$ : $4{,}4$ % sur un an.
:::

:::attention
Une hausse d'indice en **points** n'est pas une hausse en %. De $120$ à $126$, l'indice gagne $6$ points, soit $5$ %.
:::

On peut aussi comparer la **moyenne** des douze mois d'une année à la moyenne de l'année d'avant. Les deux mesures sont justes, et elles diffèrent. Celle de décembre dit où en sont les prix en fin d'année ; la moyenne annuelle dit ce qu'a coûté l'année entière.

:::finance faits="inflation_france_2022_pct,inflation_france_2023_pct,inflation_france_2024_pct,inflation_france_2025_pct,inflation_france_2022_2025_pct"
En France, les prix à la consommation ont monté de 5,2 % en 2022, 4,9 % en 2023, 2,0 % en 2024 et 0,9 % en 2025. Ce sont des moyennes annuelles, publiées par l'Insee. Entre la moyenne de 2021 et celle de 2025, la hausse cumulée est de 13,6 %. De 2022 à 2025, l'inflation a beaucoup ralenti, et les prix ont monté chaque année.
:::

:::point id=P1 type=nombre reponse="4.9" unite="%"
Exemple fictif. L'indice des prix vaut $128{,}4$. Il valait $120$ il y a un an, puis $123$ le mois suivant. Les prix montent de $0{,}5$ % par mois. Quelle sera l'inflation sur un an le mois prochain, en %, au dixième ?
:::

## Ce que cache la moyenne {#S2}

:::definition id=def-indice titre="L'indice des prix, un panier pesé"
L'indice des prix à la consommation suit un **panier** qui ressemble aux dépenses des ménages. Le **poids** d'un rayon est sa part de ces dépenses. Sa **contribution**, en points, est son poids multiplié par sa hausse. L'inflation est la somme des contributions.
:::

En France, l'Insee publie l'**IPC**, l'indice des prix à la consommation. La Banque centrale européenne suit l'**IPCH**, harmonisé : les mêmes règles dans tous les pays de l'Union. L'IPCH compte la santé une fois les remboursements retirés : elle y pèse moins, et le reste, dont l'énergie, un peu plus.

:::exemple titre="Le ticket de caisse de Brumel"
Exemple fictif. Poids et hausses : alimentation $20$ % et $+6$ %, énergie $10$ % et $+15$ %, services $45$ % et $+3$ %, biens manufacturés $25$ % et $+1$ %. Quelle est l'inflation ?

--- solution ---

1. Contributions, en points : $1{,}2$, puis $1{,}5$, puis $1{,}35$, puis $0{,}25$.
2. Somme : $4{,}3$ %. La moyenne simple des quatre hausses, $6{,}25$ %, aurait compté l'énergie comme un quart du budget.
:::

Le poids moyen n'est pas ton poids. Une étudiante qui roule beaucoup peut subir plus de $6$ % quand le pays en annonce $4$ : mêmes prix, autre panier.

:::definition id=def-sous-jacente titre="L'inflation sous-jacente"
La hausse moyenne du panier **sans** les rayons qui sautent, en général l'énergie et l'alimentation. La liste exacte varie d'un institut à l'autre. En anglais : *core inflation*. Elle se calcule en divisant la somme des contributions gardées par la somme des **poids gardés**.
:::

À Brumel, services et biens manufacturés ajoutent $1{,}6$ point, avec $70$ % du panier. La sous-jacente est de $1{,}6 / 0{,}70 \approx 2{,}3$ %.

:::attention
La sous-jacente n'est pas « la vraie inflation ». Les ménages se chauffent et mangent. Elle répond à une autre question : cette hausse est-elle partie pour durer ?
:::

:::point id=P2 type=nombre reponse="2.8" unite="%"
Exemple fictif. Un pays dépense $40$ % en services, $25$ % en alimentation, $15$ % en énergie et $20$ % en biens manufacturés. En un an, les services montent de $2$ %, l'alimentation de $8$ %, les biens manufacturés de $3$ %, et l'énergie **baisse** de $4$ %. Quelle est l'inflation, en % ?
:::

## Ce que gagne vraiment l'épargnant {#S3}

:::definition id=def-taux-reel titre="Taux nominal, taux réel"
Le taux **nominal** $i$ est celui du contrat : il compte en euros. Le taux **réel** $r$ compte en paniers : de combien ce que l'on peut acheter a-t-il augmenté ? Dans le module d'introduction, $r$ désignait un rendement quelconque ; dans ce module, c'est le taux réel.
:::

:::propriete id=prop-fisher titre="La relation de Fisher"
Avec un taux nominal $i$ et une inflation $\pi$ sur la même période : $1+i = (1+r)(1+\pi)$.
:::

:::demonstration de=prop-fisher
**Idée.** Compter en paniers, au début et à la fin.

1. Aujourd'hui, un panier coûte $1$ €. Avec $100$ €, on achète $100$ paniers.
2. On place les $100$ €. Un an après, on a $100\,(1+i)$ €, et un panier coûte $1+\pi$ €.
3. On peut donc acheter $100\,\frac{1+i}{1+\pi}$ paniers.
4. Gagner au taux $r$ en paniers, c'est en avoir $100\,(1+r)$. D'où $1+r = \frac{1+i}{1+\pi}$, puis l'égalité annoncée.
5. En développant : $i = r + \pi + r\pi$. Le raccourci $r \approx i - \pi$ oublie le produit $r\pi$, minuscule quand les deux taux sont petits.
:::

:::exemple titre="Quand le raccourci casse"
Exemple fictif. Un compte rapporte $40$ % par an, dans un pays où les prix montent de $60$ %. Quel est le taux réel ?

--- solution ---

1. $1{,}40 / 1{,}60 = 0{,}875$ : on repart avec $87{,}5$ paniers au lieu de $100$.
2. Le taux réel est de $-12{,}5$ %. La soustraction annonçait $-20$ %.
:::

:::python
```python
taux = 3
for prix in [5, 2, 3]:
    r = (100 + taux) / (100 + prix) - 1
    print(prix, round(100 * r, 2))
```

```sortie
5 -1.9
2 0.98
3 0.0
```
:::

:::definition id=def-ex-ante titre="Avant coup, après coup"
Le taux réel ***ex ante*** se calcule avec l'inflation **attendue**, le jour de la signature. Le taux réel ***ex post*** se calcule avec l'inflation **constatée**, à la fin.
:::

Si l'inflation dépasse ce que l'on attendait, un emprunteur à taux fixe rembourse en paniers moins nombreux que prévu : il y gagne, et celui qui a prêté y perd. Si elle est plus basse, c'est l'inverse.

:::finance faits="inflation_france_2022_2025_pct"
Un salarié (cas fictif) a vu son salaire monter de 15 % entre 2021 et 2025. Les prix français ont monté de 13,6 % entre ces deux années. Son pouvoir d'achat a donc progressé d'un peu plus de 1 % : le coefficient 1,15 divisé par 1,136 donne environ 1,012. Quatre ans d'augmentations, et presque tout est parti à suivre les prix.
:::

:::point id=P3 type=nombre reponse="4.35" unite="%"
Exemple fictif. Un prêt d'un an est signé à $8$ %. À l'échéance, on constate que les prix ont monté de $3{,}5$ %. Quel est le taux réel ex post, en %, au centième ?
:::

## D'où vient la hausse, et qui travaille {#S4}

Un seul prix qui monte n'est pas de l'inflation. Si les tomates doublent puis se calment, l'indice monte d'une marche et le glissement annuel l'oublie au bout d'un an. L'inflation, c'est la hausse **générale** des prix, et elle ne dure qu'avec un moteur.

:::definition id=def-causes titre="Trois moteurs"
- La **demande** : on veut acheter plus que le pays ne peut produire.
- Les **coûts** : produire devient plus cher, à cause du gaz, des salaires ou d'une mauvaise récolte.
- Les **anticipations** : chacun relève ses prix ou son salaire parce qu'il s'attend à la hausse des autres.
:::

Pour distinguer les deux premiers, regarde la **production**. Une demande trop forte pousse les prix et la production. Un choc de coûts pousse les prix et freine la production.

:::definition id=def-chomage titre="Le taux de chômage"
Un **chômeur**, au sens de la statistique internationale, est sans emploi, disponible pour travailler, et en cherche un. La **population active** réunit les personnes en emploi et les chômeurs. Taux de chômage $= \frac{\text{chômeurs}}{\text{population active}}$. Le **taux d'activité** est la part de la population en âge de travailler qui est active.
:::

:::exemple titre="Le taux baisse, personne n'est embauché"
Brumel (exemple fictif) : $4\,650$ milliers de personnes en emploi, $350$ milliers de chômeurs. Puis $60$ milliers de chômeurs, découragés, cessent de chercher. Que devient le taux ?

--- solution ---

1. Avant : $350 / 5\,000 = 7{,}0$ %.
2. Après : $290 / 4\,940 \approx 5{,}9$ %. Le numérateur et le dénominateur ont perdu les mêmes personnes.
3. Le nombre d'emplois n'a pas bougé. Il faut toujours lire les deux chiffres ensemble.
:::

:::attention
Diviser les chômeurs par toute la population est l'erreur la plus courante. Un enfant n'est pas au chômage, et il n'est pas en emploi non plus.
:::

:::point id=P4 type=nombre reponse="6" unite="%"
Exemple fictif. Un pays compte $9$ millions d'habitants. $3\,760$ milliers ont un emploi, $240$ milliers n'en ont pas et en cherchent un. Quel est le taux de chômage, en % ?
:::

## La courbe qui bouge {#S5}

Quand il reste peu de chômeurs, les entreprises se disputent les candidats. Les salaires accélèrent, les coûts suivent, puis les prix.

:::definition id=def-phillips titre="La relation de Phillips"
À court terme, l'inflation est plus forte quand le chômage est bas : $\pi = \pi^a - b\,(u - u^*)$. Ici, $\pi^a$ est l'inflation **attendue**, $u$ le taux de chômage, $u^*$ le chômage qui laisse les prix suivre les attentes, et $b$ dit combien de points d'inflation retire un point de chômage.
:::

Pour Brumel (exemple fictif) : $\pi = \pi^a - 0{,}5\,(u - 7)$. On attend $2$ % et le chômage est de $9$ % : l'inflation est de $1$ %.

:::exemple titre="Le marché du ministre"
À Brumel (exemple fictif), un ministre veut garder le chômage à $4$ %. La première année, on attend $2$ % d'inflation. Ensuite, chacun attend l'inflation de l'année passée. Que se passe-t-il ?

--- solution ---

1. Année 1 : $2 + 1{,}5 = 3{,}5$ %. Le marché semble bon.
2. Année 2 : on attend $3{,}5$, on obtient $5$ %. Année 3 : on attend $5$, on obtient $6{,}5$ %.
3. L'inflation prend un point et demi par an, tant que le chômage reste à $4$ %.
:::

La droite n'est donc pas un menu. Elle monte dès que l'inflation attendue monte. Un choc de coûts la déplace aussi, pour une autre raison. Deux points pris à des années différentes ne sont pas sur la même droite : les relier ne prouve rien.

C'est pourquoi une banque centrale surveille autant ce que les gens **attendent** que ce qu'ils paient. Ramener l'inflation à $2$ % coûte peu de chômage si l'on attend déjà $2$ %. Si l'on attend $5$ %, la même droite réclame six points de chômage de plus.

:::point id=P5 type=nombre reponse="1.5" unite="%"
Exemple fictif. Dans un pays, l'inflation suit $\pi = \pi^a - 0{,}5\,(u - 7)$, tout en %. On attend $3$ % d'inflation et le chômage est de $10$ %. Quelle est l'inflation, en % ?
:::

## Comme en entretien {#S6}

Devant une inflation, trois réflexes : sur quelle période, avec ou sans l'énergie, et par rapport à quoi l'attendait-on ?

:::exemple titre="Une inflation revenue à 2 %"
Exemple fictif. L'inflation d'un pays tombe à $2{,}0$ %. La sous-jacente, sur $70$ % du panier, est à $3{,}5$ %. Que s'est-il passé, et qu'en dis-tu à un porteur d'obligations ?

--- solution ---

1. **Comment y penser.** Le total mélange deux paniers. Les $70$ % ajoutent $0{,}70 \times 3{,}5 = 2{,}45$ points.
2. Le reste, $30$ % du panier, doit donc retirer $0{,}45$ point : ses prix ont baissé de $1{,}5$ %.
3. **À voix haute.** « Les deux pour cent tiennent à l'énergie et à l'alimentation, qui baissent. Le reste monte encore de trois et demi. Je ne dirais pas que c'est gagné. »
:::

:::exemple titre="Le chômage baisse et la bourse recule"
Exemple fictif. Le taux de chômage sort à $4{,}1$ %, contre $4{,}5$ attendus. Une minute après, les actions perdent $1{,}5$ %. Pourquoi ?

--- solution ---

1. **Comment y penser.** Pars de la surprise. Moins de chômage que prévu, donc des salaires et des prix que l'on attend plus rapides, donc des taux plus élevés. Les bénéfices futurs, actualisés à ces taux, valent moins.
2. **À voix haute.** « Bonne nouvelle pour l'emploi, mauvaise pour les taux. Je vérifierais que les taux des obligations ont monté à la même minute. S'ils ont baissé, mon explication ne tient pas. »
:::

:::resume
- Sur un an, on compare un mois au même mois : les deux bouts avancent. Un mois qui sort compte autant qu'un mois qui entre.
- Contribution $=$ poids $\times$ hausse. L'inflation est leur somme.
- Sous-jacente : on retire ce qui saute, puis on divise par les poids gardés.
- Taux réel : $1+r = \frac{1+i}{1+\pi}$. On compte en paniers.
- Chômeur : sans emploi et qui cherche. Le taux baisse aussi quand on renonce.
- Phillips : le chômage bas pousse l'inflation, autour de ce que les gens attendent. Si l'attente bouge, la droite bouge.
:::

:::references
- [cfa-programme] couvre : l'inflation, le chômage et les cycles, dans le thème Economics du niveau I ; vue d'ensemble, en anglais.
- [bkm-investments] couvre : les taux nominaux et réels, et l'effet des nouvelles économiques sur les marchés, en anglais.
- [insee-prix-consommation-2025] couvre : la hausse moyenne des prix en France en 2024 et en 2025.
- [insee-prix-consommation-2023] couvre : la hausse moyenne des prix en France en 2022 et en 2023.
:::
