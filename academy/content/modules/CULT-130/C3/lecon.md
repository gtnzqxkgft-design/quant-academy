## Un fil, et un trou {#S1}

:::presentation
Ce chapitre suit un repas. Il commence par une expérience célèbre, faite sur un homme qui n'avait guère le choix. Il montre pourquoi le corps découpe, combien de temps dure le voyage, ce qu'une étiquette calcule, et ce que le corps prend vraiment. Il finit par une légende : l'intestin grand comme un court de tennis.
:::

:::objectifs
- Calculer comment la surface grandit quand on découpe.
- Estimer la durée du voyage d'un repas.
- Calculer l'énergie d'un aliment, et dire ce que ce nombre ne sait pas.
- Comparer une légende et une mesure.
:::

## Découper, pour que cela passe {#S2}

:::definition id=def-digestion titre="Digérer"
**Réduire les aliments** en morceaux assez petits pour qu'ils **traversent la paroi** de l'intestin et passent dans le sang. Les protéines deviennent des acides aminés, les graisses des acides gras, et une bonne partie des glucides des sucres simples.
:::

:::propriete id=prop-cube titre="Couper multiplie la surface"
Un cube de côté $a$, coupé en cubes de côté 1, garde son volume, et sa surface devient $a$ fois plus grande.
:::

:::demonstration de=prop-cube
Avant, le cube a six faces de $a \times a$, soit $6 a^2$. Après, il y a $a^3$ petits cubes, et chacun a six faces de surface 1, soit $6 a^3$. Le rapport est $6 a^3 \div 6 a^2 = a$. Le volume, lui, n'a pas changé : $a^3$ petits cubes de volume 1 font bien $a^3$.
:::

:::exemple titre="Deux hommes, 1822 à 1833"
Le 6 juin 1822, Alexis St. Martin, blessé par balle, survit avec une ouverture dans l'estomac. Le médecin William Beaumont y descend des aliments au bout d'un fil, et il note ce qui reste. Cela dure jusqu'en 1833. Comment raconter cette histoire ?

--- solution ---

Avec les deux hommes. Ces expériences ont beaucoup appris sur l'estomac. Mais St. Martin était pauvre, il dépendait du médecin, et il ne savait sans doute pas lire le contrat qu'il a signé. Il a fini par partir, et il a refusé de revenir. La bibliothèque de l'université qui garde ces papiers parle d'expériences importantes et contraires à l'éthique. Les deux mots sont dans la même phrase.
:::

:::attention
Ce cours explique un corps qui marche normalement. Il ne donne aucun conseil pour manger, ni aucun objectif. Une question sur ta santé ou ton alimentation se pose à un médecin.
:::

:::point id=P1 type=nombre unite="cm²" reponse="48"
Un cube de 2 cm de côté est coupé en cubes de 1 cm. Quelle surface totale ?
:::

## Deux jours de voyage {#S3}

:::definition id=def-transit titre="Le voyage d'un repas"
Environ **6 heures** pour l'estomac et l'intestin grêle, puis **36 à 48 heures** dans le gros intestin. Ce sont des ordres de grandeur : ils changent beaucoup d'une personne et d'un repas à l'autre.
:::

:::methode titre="Suivre un repas à l'horloge"
1. Note l'heure du repas.
2. Ajoute la durée de chaque étape.
3. Retire 24 heures autant de fois que possible : tu as le jour et l'heure.
4. Écris « environ », car il ne prévient pas.
:::

:::exemple titre="Le repas de lundi midi"
Un repas fictif met 6 heures, puis 40 heures. Quand finit-il ?

--- solution ---

$12 + 46 = 58$ heures après lundi minuit. On retire deux jours, soit 48 heures : il reste 10. C'est mercredi, à dix heures. Pendant ce temps, cinq ou six repas voyagent ensemble. Ils avancent parce que des muscles serrent derrière eux. C'est pourquoi l'on peut manger couché, ou dans une station spatiale.
:::

:::attention
Ce qui se remarque le plus n'est pas ce qui dure le plus. L'estomac fait du bruit pendant quelques heures. Le gros intestin travaille presque deux jours, et il n'en parle pas.
:::

:::point id=P2 type=nombre unite="jours" reponse="2.5"
Un repas fictif passe 6 heures avant le gros intestin, puis 54 heures dedans. Combien de jours en tout ?
:::

## L'étiquette, et ce que tu prends {#S4}

:::definition id=def-etiquette titre="Les kilocalories d'une étiquette"
Un **calcul**, avec des moyennes établies à la fin du dix-neuvième siècle : **4 kcal** par gramme de glucides ou de protéines, **9 kcal** par gramme de graisse. L'étiquette décrit l'aliment. Elle ne mesure pas ce que **ton corps** en prend.
:::

:::python
```python
def energie(g, p, l):
    return 4 * (g + p) + 9 * l

print(energie(30, 5, 8))
print(round(129 * 1.32))
```
```sortie
212
170
```
:::

:::exemple titre="Lire la sortie, avec des amandes"
La première ligne est une tartine fictive. La seconde part des 129 kcal que dix-huit volontaires ont réellement tirées de 28 g d'amandes, et y ajoute 32 %. Que dit cette seconde ligne ?

--- solution ---

Le nombre de l'étiquette : environ 170. Il est trop grand d'un tiers, sans doute parce qu'une partie de la graisse reste enfermée dans des morceaux mal broyés. Attention, l'étude est payée en partie par des producteurs d'amandes. Ce n'est pas une raison pour la jeter. C'est une raison pour le dire, et pour chercher d'autres mesures.
:::

:::attention
Ce calcul sert à comparer des aliments, à préparer une expédition. Il ne juge personne. Un repas est aussi un goût, une table, et des gens autour.
:::

:::point id=P3 type=nombre unite="kcal" reponse="276"
Un plat fictif contient 50 g de glucides, 10 g de protéines et 4 g de graisse. Combien de kilocalories, avec 4, 4 et 9 par gramme ?
:::

## Des plis pour gagner de la place {#S5}

:::definition id=def-plis titre="Une surface pliée"
Une paroi **plissée**, dont les plis portent des plis plus petits. Elle offre **beaucoup de contact dans peu de place**. L'intestin mesure environ 5 mètres, et sa surface intérieure environ 32 m².
:::

:::exemple titre="Le court de tennis"
Des livres répètent que l'intestin déplié couvrirait un court de tennis, environ 260 m². En 2014, deux chercheurs reprennent les mesures. Que trouvent-ils ?

--- solution ---

Environ 32 m² pour tout l'intérieur du tube digestif, dont à peu près 2 pour le gros intestin. C'est huit fois moins. Ils proposent une autre image : la moitié d'un terrain de badminton. C'est encore un peu généreux, puisque 32 m² font 39 % des 82 m² du terrain. Mais le lecteur peut le vérifier, et c'est un progrès.
:::

:::attention
Une image aide à retenir, et elle peut retenir à ta place une erreur. Avant de la répéter, cherche qui a mesuré, et comment.
:::

:::point id=P4 type=nombre unite="m²" reponse="18"
Un tapis fictif mesure 3 m sur 40 cm. Ses plis multiplient sa surface par 15. Combien de mètres carrés en tout ?
:::

## Comme face à un proche {#S6}

:::exemple titre="« Soupe, mars »"
Ma grand-mère est morte en avril. En juin, nous avons ouvert le congélateur. Il y avait une boîte. Elle avait écrit dessus « Soupe, mars », de son écriture penchée. Personne n'avait la recette. Mon frère voulait la manger. Ma mère voulait qu'on n'y touche jamais. Que fait-on ?

--- solution ---

Nous l'avons mangée à sept, dans des tasses à café, pour que cela dure. Au début, personne n'a parlé. Puis mon frère a dit : « Poireau. » Ma mère a fermé les yeux. « Cerfeuil. » Mon cousin a senti la pomme de terre, et mon père, qui ne cuisine pas, a dit « un peu de lait », et il avait raison. Nous avons tout écrit au dos d'une enveloppe. La première fois, c'était une catastrophe. La deuxième, une soupe. La troisième, c'était presque ça. Il manquait quelque chose, et nous avons cherché longtemps, avec nos tasses. Ma fille a cinq ans. Elle a dit : « Il faut la mettre au congélateur. »
:::

## Récapitulatif {#S7}

:::resume
Digérer, c'est découper jusqu'à ce que les morceaux traversent la paroi. Couper augmente la surface sans changer la quantité. Un repas voyage environ deux jours. Une étiquette calcule avec des moyennes et ne sait pas ce que le corps prend. L'intestin plissé offre environ 32 m², et non un court de tennis.
:::

:::references
- [beaumont-st-martin] couvre : les expériences sur Alexis St. Martin et leur critique.
- [niddk-digestion] couvre : ce que digérer veut dire.
- [mayo-digestion] couvre : les durées du voyage.
- [fao-energie-2003] couvre : les facteurs de 4 et 9 kcal par gramme.
- [amandes-2012] couvre : la mesure sur les amandes.
- [helander-fandriks-2014] couvre : la surface et la longueur du tube digestif.
:::
