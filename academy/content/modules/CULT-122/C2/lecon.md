## Une roue qui parle la première {#S1}

:::presentation
On fait tourner une roue de loterie. Elle s'arrête sur un nombre. On te demande ensuite une chose que tu ne sais pas, et ta réponse penche vers la roue. Ce chapitre montre comment un premier nombre, un mot choisi ou un prix barré déplacent une décision, et comment garder la sienne.
:::

:::objectifs
- Reconnaître une ancre, et mesurer ce qu'elle déplace.
- Retourner une phrase pour voir l'autre moitié.
- Lire un prix barré.
- Arriver avec son propre nombre.
:::

## Le premier nombre {#S2}

:::definition id=def-ancrage titre="Ancrage"
Tendance d'une estimation à rester **près du premier nombre** rencontré, même quand ce nombre n'apprend rien.
:::

:::exemple titre="La roue et l'ONU"
Dans une expérience publiée en 1974, une roue truquée tombe sur 10 ou sur 65. On demande ensuite la part des pays africains parmi les membres de l'ONU. Les réponses moyennes sont 25 % et 45 %. Quelle part de l'écart de la roue est passée dans les réponses ?

--- solution ---

La roue : $65 - 10 = 55$. Les réponses : $45 - 25 = 20$. La part vaut $20 \div 55$, soit un peu plus de 36 %. Plus d'un tiers, pour un nombre qui n'apprenait rien.
:::

:::attention
Être expert ne suffit pas. En Allemagne, des juristes ont lu un dossier, puis lancé des dés truqués avant de proposer une peine. Le nombre tiré a pesé sur la peine, même chez les plus expérimentés. Le cas était écrit pour l'expérience.
:::

:::point id=P1 type=nombre unite="%" reponse="30"
Un groupe voit d'abord 10, et répond 22 en moyenne. L'autre voit d'abord 50, et répond 34. Quelle part de l'écart entre les deux premiers nombres retrouve-t-on dans les réponses ?
:::

## Les mots choisis {#S3}

:::definition id=def-cadrage titre="Cadrage"
Façon de présenter une donnée. Deux phrases peuvent porter **la même information** et pousser vers deux décisions différentes.
:::

:::exemple titre="Survivants, ou morts"
En 1982, des chercheurs demandent à des patients, à des étudiants et à des médecins de choisir entre deux traitements imaginaires. Aux uns, on parle de survivants. Aux autres, de morts. Les données sont les mêmes. Que se passe-t-il ?

--- solution ---

Le choix change, y compris chez les médecins. En 2021, d'autres chercheurs reprennent la question avec les mêmes données, mieux présentées : l'effet disparaît. Les deux résultats se complètent. Les mots poussent, surtout quand la question est mal écrite.
:::

:::python
```python
def affiche(total, bien):
    mal = total - bien
    print(bien * 100 / total, "% bien")
    print(mal * 100 / total, "% mal")
    print(mal, "personnes")

affiche(2000, 1940)
```
```sortie
97.0 % bien
3.0 % mal
60 personnes
```
:::

:::attention
« Deux fois plus » ne dit rien, tant que tu ne sais pas deux fois combien.
:::

:::point id=P2 type=nombre unite="trains" reponse="18"
« 97 % de nos trains arrivent à l'heure. » Il y en a 600 par semaine. Combien sont en retard ?
:::

## Le prix barré {#S4}

:::definition id=def-prix-barre titre="Prix de référence"
Le prix auquel on compare le prix affiché. En France, pour une **réduction**, ce doit être le prix le plus bas pratiqué par ce vendeur dans les **30 jours** précédents. Une comparaison avec d'autres vendeurs suit d'autres règles, et doit être annoncée comme telle.
:::

:::propriete id=prop-remises titre="Deux remises à la suite"
Une remise de $a$ %, puis une remise de $b$ % sur le nouveau prix, font une remise totale de $a + b - \frac{ab}{100}$ %.
:::

:::demonstration de=prop-remises
Partons d'un prix de 100. Après la première remise, il reste $100 - a$. La seconde en retire $b$ %, soit $\frac{b(100 - a)}{100} = b - \frac{ab}{100}$. On a donc retiré en tout $a + b - \frac{ab}{100}$. Le terme en moins est la part de la seconde remise qui portait sur un argent déjà parti.
:::

:::exemple titre="Trente, et vingt de plus"
« −30 %, et encore −20 % à la caisse. » Fait-on vraiment moitié prix ?

--- solution ---

$30 + 20 - \frac{30 \times 20}{100} = 50 - 6 = 44$ %. Un manteau à 200 € est vendu 112 €, et non 100. Ce n'est pas une tromperie, puisque tout est écrit. C'est une addition que l'on te laisse faire.
:::

:::attention
Le calcul d'une remise peut être juste, et son point de départ ne rien valoir.
:::

:::point id=P3 type=nombre unite="%" reponse="30"
Prix barré : 120 €. Prix affiché : 84 €. Quelle est la remise annoncée ?
:::

## Donner son nombre d'abord {#S5}

:::methode titre="Garder sa décision"
1. Écris ton propre nombre avant de voir celui de l'autre.
2. Cherche deux ou trois points de comparaison que le vendeur n'a pas choisis.
3. Retourne la phrase : dis l'autre moitié.
4. Ramène les « fois plus » à un nombre de personnes ou d'euros.
5. Si l'on te presse, attends demain.
:::

:::exemple titre="Le prix du canapé"
Tu veux mettre 450 € dans un canapé. C'est écrit sur ton papier. Le vendeur montre d'abord un modèle à 1 900 €, puis un autre à 890 €, « bien plus raisonnable ». (Cas fictif.) Que fais-tu ?

--- solution ---

Tu relis ton papier. À côté de 1 900, 890 paraît sage. À côté de 450, c'est presque le double. Le canapé est le même dans les deux phrases. Tu as le droit de changer d'avis, si le canapé le mérite. Mais ce sera ta décision, et non celle du premier modèle.
:::

:::attention
Ces effets existent, et ils ne décident pas de tout. Une vraie connaissance du sujet, une question claire et du temps les réduisent.
:::

:::point id=P4 type=nombre unite="€" reponse="180"
Trois annonces : 300 €, 340 € et 320 €. Un vendeur demande 500 € pour le même objet. De combien dépasse-t-il la moyenne des trois ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La toise de la cuisine"
Chez mes grands-parents, il y avait des traits au crayon sur le montant de la porte. Mon cousin avait un an de moins que moi, et quatre centimètres de plus. Chaque été, je regardais son trait, et jamais le mien. L'année de mes onze ans, je n'ai pas voulu me mettre contre la porte. Qu'a fait mon grand-père ?

--- solution ---

Il n'a rien dit. Il a pris le crayon, et il s'est mis lui-même contre la porte. « Mesure-moi. » J'ai dû monter sur une chaise. Il y avait un autre trait, tout en haut, presque effacé, avec une date d'avant ma naissance. Il avait perdu trois centimètres. Il a regardé les deux traits un moment. « Tu vois, a-t-il dit, ça dépend toujours de celui qu'on regarde. » Puis il m'a tourné doucement par les épaules, et il a cherché le mien, celui de l'été d'avant. Il était loin en dessous. Je ne l'avais jamais vu.
:::

## Récapitulatif {#S7}

:::resume
Le premier nombre attire les suivants, même absurde, même chez les experts. Une même donnée change d'effet selon les mots : retourne la phrase. Une remise ne vaut que ce que vaut le prix barré. La meilleure défense est un nombre à soi, écrit avant, et comparé à des repères que l'autre n'a pas choisis.
:::

:::references
- [ancre-roue] couvre : l'expérience de la roue et ses deux moyennes.
- [englich-des-2006] couvre : les juristes et les dés.
- [mcneil-1982] couvre : le choix entre deux traitements selon les mots.
- [macchi-2021] couvre : la reprise de 2021, mieux présentée.
- [dgccrf-prix-barre] couvre : la règle des trente jours.
:::
