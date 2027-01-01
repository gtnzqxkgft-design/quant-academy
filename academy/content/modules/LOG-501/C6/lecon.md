## Un exemplaire, ou cent millions {#S1}

:::presentation
Un téléphone se fabrique par centaines de millions. Une fusée, parfois, à l'unité. Les mêmes calculs servent aux deux, et ils donnent des réponses opposées. Ce chapitre compare la grosse fusée de la NASA et Falcon 9, puis il t'apprend à défendre un choix devant des gens qui savent. Les deux fusées ne font pas le même voyage : on le rappellera. Les prix des exercices sont fictifs.
:::

:::objectifs
- Utiliser une courbe d'apprentissage sans s'emballer.
- Dire ce que devient un coût quand la série est courte.
- Trouver le seuil où fabriquer devient intéressant.
- Défendre un choix, avec son point faible.
:::

## Apprendre en refaisant {#S2}

:::definition id=def-refaire titre="Courbe d'apprentissage"
Une règle observée dans la construction d'avions, publiée par Wright en 1936 : à chaque **doublement** du nombre d'exemplaires, le travail nécessaire est multiplié par la même part. Une courbe « à 80 % » garde 80 % du temps à chaque doublement. C'est une tendance moyenne, et non une loi de la nature.
:::

:::propriete id=prop-doublement titre="Après plusieurs doublements"
Si le premier exemplaire demande $a$ heures et que la courbe garde la part $b$, l'exemplaire numéro $2^k$ demande $a \times b^k$ heures.
:::

:::demonstration de=prop-doublement
On avance doublement par doublement. Au départ, $k = 0$ : l'exemplaire numéro $2^0 = 1$ demande $a = a \times b^0$ heures. Supposons que l'exemplaire numéro $2^k$ demande $a \times b^k$ heures. Le suivant dans la liste porte le numéro $2^{k+1} = 2 \times 2^k$ : c'est un doublement. Son temps est donc $b \times (a \times b^k) = a \times b^{k+1}$. La règle passe d'un rang au suivant, donc elle vaut pour tous.
:::

:::python
```python
def heures(a, b, k):
    return a * b ** k

for k in (0, 1, 3, 6, 10):
    h = heures(1000, 0.8, k)
    print(2 ** k, round(h))
```
```sortie
1 1000
2 800
8 512
64 262
1024 107
```
:::

:::exemple titre="Quatre moteurs par semaine"
En octobre 2014, SpaceX annonce son centième moteur Merlin 1D, et une cadence de quatre par semaine. Une fusée en emporte neuf sur son premier étage. Pourquoi est-ce malin, du point de vue de la courbe ?

--- solution ---

Parce que neuf petits moteurs pareils font neuf occasions d'apprendre par fusée, au lieu d'une. À la centième fusée, on en est à près de mille moteurs. Un seul gros moteur par fusée n'en serait qu'à cent. On ne dit pas que c'est la raison du choix : d'autres avantages comptent, comme pouvoir perdre un moteur en vol. Mais la courbe, elle, compte les pièces identiques, et elle se moque du reste.
:::

:::attention
Une courbe apprend avec des gens. Si l'équipe part, ou si la pièce s'arrête vingt ans, on remonte une grande partie de la pente.
:::

:::point id=P1 type=nombre unite="h" reponse="512"
Une première pièce demande 1 000 heures. La courbe est à 80 %. Combien d'heures pour la huitième ?
:::

## Les frais que l'on partage {#S3}

:::definition id=def-partage titre="Frais fixes et petite série"
Les **frais fixes** se paient chaque année, avec ou sans production : usine, bancs d'essai, équipes. Chaque exemplaire en porte une part. Plus la série est courte, plus la part est lourde. Coût d'une unité : les frais fixes divisés par le nombre, plus ce que l'unité coûte elle-même.
:::

:::exemple titre="Quatre milliards et un dixième"
En 2022, l'inspection générale de la NASA estime qu'un lancement de la fusée SLS, avec sa capsule Orion, coûte 4,1 milliards de dollars, pour les quatre premiers. Que faut-il dire avant de s'indigner, et après ?

--- solution ---

Avant : ces vols sont très rares, ils emportent une capsule habitée vers la Lune, et le prix comprend la fusée, la capsule et les installations au sol. Il ne comprend pas la mise au point. On ne peut pas poser ce nombre à côté du prix d'une fusée qui dépose des satellites près de la Terre. Après : l'inspection juge elle-même ce coût trop lourd pour durer, et elle a relu les promesses d'économies. Sur les moteurs, 30 % annoncés à partir du septième ne comprennent pas 2,3 milliards de frais. Rester juste n'empêche pas d'être sévère. Cela rend la sévérité utile.
:::

:::attention
Réduire la cadence pour économiser fait souvent monter le prix de chaque unité. Regarde la dépense totale **et** le coût unitaire.
:::

:::point id=P2 type=nombre unite="M€" reponse="115"
Une usine de fusées coûte 700 millions d'euros par an. Chaque fusée ajoute 45 millions. Elle en lance 10. Combien coûte une fusée, en millions d'euros ?
:::

## Faire soi-même, ou acheter {#S4}

:::definition id=def-maison titre="Intégration verticale"
Fabriquer soi-même ce que l'on pourrait acheter. On y gagne la vitesse, le secret et la liberté de modifier. On y perd de la souplesse : l'atelier se paie même quand les commandes s'arrêtent. Le **seuil** est le nombre de pièces où les deux choix coûtent pareil.
:::

:::exemple titre="Il fabrique aussi son client"
Falcon 9 a volé 165 fois en 2025. Sur ces vols, 123 ont lancé des satellites de SpaceX lui-même. Plusieurs sources disent que l'entreprise fabrique la plus grande partie de ses fusées : 70 %, 80 %, ou de 80 à 90 %, sans préciser comment elles comptent. Que retenir, pour quelqu'un qui voudrait l'imiter ?

--- solution ---

Que les usines ne sont que la moitié de l'histoire. Trois vols sur quatre viennent d'un besoin interne. Ce sont eux qui font tourner les ateliers, et qui partagent les frais. Une entreprise qui copierait les ateliers, sans avoir de quoi remplir ses fusées, aurait les dépenses et pas la série. Quant à la part exacte de fabrication maison, on écrit « une grande part », et l'on cite l'écart entre les sources.
:::

:::attention
Le nombre de pièces prévu décide de tout. Demande d'où il vient, et refais le calcul avec la moitié.
:::

:::point id=P3 type=nombre unite="pièces" reponse="16"
Un atelier coûte 560 milliers d'euros. Une pièce achetée coûte 50, une pièce maison 15. À partir de combien de pièces les deux choix coûtent-ils pareil ?
:::

## Défendre son choix {#S5}

:::definition id=def-choix titre="Une recommandation qui tient debout"
Une réponse en une phrase, le calcul qui la porte, l'hypothèse la plus fragile, la meilleure objection, et la phrase : **« je changerais d'avis si… »**. La dernière est la plus utile six mois plus tard.
:::

:::methode titre="Cinq minutes devant un jury"
1. Ma réponse est…
2. Elle vient de ce calcul.
3. Son point faible est…
4. La meilleure objection est… et voici ma réponse.
5. Je changerais d'avis si…
6. Je vous demande de décider ceci.
:::

:::exemple titre="Deux réponses opposées, et toutes deux bonnes"
« Faut-il fabriquer ses moteurs soi-même ? » Pour une entreprise qui vise trois vols en tout. Puis pour une autre, qui en vise cent par an. Que réponds-tu ?

--- solution ---

À la première : non. Achetez les moteurs, et gardez ce qui vous rend différents. Je changerais d'avis si aucun fournisseur ne pouvait livrer, ou si le moteur était justement votre invention. À la seconde : oui, sans doute. À neuf cents moteurs par an, l'atelier se rembourse, et vous pourrez le modifier chaque semaine. Je changerais d'avis si la moitié de ces vols n'avait pas encore de client. La question était la même. Le nombre ne l'était pas. Voilà pourquoi une fusée n'est pas un téléphone, et pourquoi, parfois, elle commence à lui ressembler.
:::

:::attention
« Comme SpaceX », « comme Apple », « comme Toyota » ne sont pas des arguments. Ce sont des questions : avec combien d'unités, quel délai, et quel client ?
:::

:::point id=P4 type=nombre unite="vols" reponse="16"
Les frais fixes sont de 800 millions par an. Chaque vol ajoute 35 millions. On veut un coût de 85 millions par vol. Combien de vols par an faut-il ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La cabane"
Mon père a construit une cabane dans le cerisier, l'été de mes sept ans. Le magasin en vendait, en kit, avec un toboggan. Ma mère avait fait le calcul : la sienne coûtait deux fois plus cher. Avait-elle tort ?

--- solution ---

Son calcul était juste. Il a fallu onze week-ends. La porte ne fermait pas. Il y avait une marche trop haute, et il me prenait sous les bras pour que je passe. J'ai tenu les clous. J'ai eu le droit de planter le dernier, et il est de travers. L'année dernière, on a coupé le cerisier, qui était malade. Mon père a démonté la cabane planche par planche, sans rien casser. Il m'a tendu celle avec le clou. Ma mère a regardé la planche, puis lui. Elle a dit : « J'avais oublié une ligne. »
:::

## Récapitulatif {#S7}

:::resume
On apprend à chaque doublement, donc surtout au début. Peu d'unités portent de lourds frais fixes. Fabriquer soi-même se rembourse avec le nombre, et le nombre vient du client. Une bonne recommandation montre son point faible, et dit ce qui la ferait changer. « Combien ? » vient avant « comment ? ».
:::

:::references
- [wright-courbe] couvre : l'article de 1936 et la courbe à 80 %.
- [asher-1956] couvre : la courbe dans la construction d'avions.
- [merlin-2014] couvre : quatre moteurs par semaine en 2014.
- [sls-oig-2022] couvre : le coût d'un lancement de SLS.
- [sls-moteurs-2023] couvre : les moteurs, et les économies annoncées.
- [sls-audition-2022] couvre : le jugement de l'inspecteur général.
- [falcon-165] couvre : les vols de 2025.
- [falcon-134] couvre : les vols de 2024.
- [aviation-integration] couvre : pourquoi tout fabriquer soi-même.
- [camry-espace-2019] couvre : une estimation de la part maison.
:::
