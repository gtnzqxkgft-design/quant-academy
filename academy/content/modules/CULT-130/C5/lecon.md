## Il n'y a pas de fil {#S1}

:::presentation
Ce chapitre lit le courrier du corps. Une hormone est une lettre que le sang transporte, et que seules certaines cellules ouvrent. Le sucre sert d'exemple : très peu dans le sang, beaucoup en réserve, et deux messagers qui se corrigent. À la fin, on retrouve le sucre à un goûter d'anniversaire, accusé à tort.
:::

:::objectifs
- Expliquer comment une même lettre agit ici, et pas là.
- Comparer le sucre du sang et celui des réserves.
- Calculer un écart qui se corrige, minute après minute.
- Dire pourquoi il faut cacher les étiquettes dans une expérience.
:::

## Des lettres dans le sang {#S2}

:::definition id=def-hormone titre="Une hormone"
Un **messager chimique**, versé dans le **sang** par un organe. Il passe devant toutes les cellules. Seules celles qui ont le bon **récepteur**, une sorte de serrure, le lisent et réagissent.
:::

:::exemple titre="Toronto, janvier 1922"
Le 11 janvier, Leonard Thompson, 14 ans, reçoit un extrait de pancréas. Cela ne marche pas. Le 23, après un meilleur nettoyage de l'extrait, cela marche. C'est l'insuline. Qui faut-il remercier ?

--- solution ---

Au moins quatre personnes. Le prix Nobel de 1923 nomme Banting et Macleod. Chacun partage l'argent avec un collaborateur oublié : Best, et Collip, qui avait purifié l'extrait. Le brevet est cédé à l'université pour un dollar symbolique. Et il faut aussi se souvenir du garçon. Le mot « hormone », lui, avait dix-sept ans : Starling l'avait choisi en 1905, à partir d'un verbe grec qui veut dire éveiller.
:::

:::attention
Ce cours explique un corps qui marche normalement. Il ne donne aucun nombre à surveiller dans ton sang. Une question sur ta santé se pose à un médecin.
:::

:::point id=P1 type=nombre unite="cellules" reponse="900"
Un messager fictif croise 7 500 cellules. 12 % ont la bonne serrure. Combien le lisent ?
:::

## Quatre grammes, et cinq cents en réserve {#S3}

:::definition id=def-reserve titre="Transporter, et ranger"
Tout le sang contient environ **4 grammes** de sucre. Le corps en garde environ **100 grammes dans le foie** et **400 dans les muscles**. Le foie en rend au sang quand il le faut. Les muscles gardent le leur pour eux.
:::

:::python
```python
sang = 4
foie = 100
muscles = 400
reserve = foie + muscles
print(reserve / sang)
print(reserve * 4)
print(sang * 4)
```
```sortie
125.0
2000
16
```
:::

:::exemple titre="Lire la sortie"
Le programme compare la réserve et le sang, puis traduit chacun en kilocalories, à 4 par gramme. Que disent les deux dernières lignes ?

--- solution ---

La réserve contient environ 2 000 kilocalories, et le sucre du sang 16. Avec lui seul, une marche s'arrêterait au bout de quelques minutes. Le sang n'est donc pas une réserve, c'est un couloir. Peu de choses y restent, et beaucoup y passent. Ces nombres valent pour une personne de 70 kilos, et ce sont des ordres de grandeur.
:::

:::attention
« Il y en a peu » ne veut pas dire « il en faut peu ». Regarde toujours ce qui passe, et pas seulement ce qui est là.
:::

:::point id=P2 type=nombre unite="fois" reponse="80"
Un animal fictif a 5 g de sucre dans le sang, 110 g dans le foie et 290 g dans les muscles. La réserve vaut combien de fois le sang ?
:::

## Deux messagers, et une boucle {#S4}

:::definition id=def-boucle titre="Une boucle qui se corrige"
Le **résultat arrête sa propre cause**. Quand le sucre du sang monte, l'**insuline** le fait baisser. Quand il descend, le **glucagon** le fait remonter. Chaque messager efface la raison de son envoi.
:::

:::propriete id=prop-ecart titre="L'écart fond sans changer de sens"
Si l'on efface à chaque minute une même part $p$ de l'écart qui reste, l'écart après $n$ minutes est $h \times (1 - p)^n$. Il devient aussi petit que l'on veut, et il ne change pas de signe quand $p$ est entre 0 et 1.
:::

:::demonstration de=prop-ecart
Au départ, l'écart est $h$. Après une minute, on retire $p \times h$ : il reste $h \times (1 - p)$. La minute suivante, on retire la part $p$ de ce reste : il reste $h \times (1 - p) \times (1 - p)$. Chaque minute multiplie donc par $1 - p$. Comme $1 - p$ est entre 0 et 1, ce produit diminue sans arrêt et reste du même côté de zéro. On freine en arrivant.
:::

:::methode titre="Démonter une boucle"
1. Qu'est-ce qui est **mesuré** ?
2. **Qui** mesure ?
3. Qui **agit**, et dans quel sens ?
4. Que se passe-t-il si la mesure **ment**, ou si elle arrive en **retard** ?
:::

:::exemple titre="La chasse d'eau"
L'eau monte, le flotteur monte, et il ferme le robinet. Applique les quatre questions.

--- solution ---

On mesure la hauteur de l'eau. Le flotteur mesure. Le robinet agit, et il ne sait que remplir. Si le flotteur est coincé, il ment, et la salle de bains aussi se remplit. Pour le sucre, c'est presque pareil, avec une différence : deux messagers tirent en sens contraires. L'image du thermostat est donc commode, et un peu trop simple.
:::

:::attention
Ici, nous avons choisi un écart qui fond d'une même part chaque minute. C'est un modèle. Dans un vrai corps, la vitesse change, et d'autres messagers s'en mêlent.
:::

:::point id=P3 type=nombre unite="unités" reponse="160"
Un niveau fictif est 250 unités trop haut. Chaque minute, 20 % de l'écart qui reste est effacé. Quel écart après deux minutes ?
:::

## Ce que l'on voit parce qu'on l'attend {#S5}

:::definition id=def-aveugle titre="Cacher l'étiquette"
Dans une bonne expérience, **ni la personne, ni celle qui observe** ne savent qui a reçu quoi. Sinon, on risque de mesurer **ce que l'on attendait**.
:::

:::exemple titre="Le sucre et les enfants"
En 1995, des chercheurs réunissent 23 études : ils ne voient pas d'effet du sucre sur la conduite des enfants. Un an plus tôt, une autre équipe avait donné à 35 garçons une boisson sans sucre. À une partie des mères, on avait dit le contraire. Qu'ont-elles vu ?

--- solution ---

Un fils nettement plus agité. Elles le surveillaient aussi de plus près. Elles étaient sincères : on leur avait dit quoi chercher. L'étude portait sur des mères qui croyaient déjà leur fils sensible au sucre, et elle est petite. Quant aux 23 études, elles n'excluent pas un petit effet, ou un effet chez quelques enfants. « On ne l'a pas vu » est une phrase honnête. « Cela n'existe pas » en est une autre.
:::

:::attention
Cela ne veut pas dire que le sucre est bon ou mauvais pour autre chose. Une étude répond à sa question, et à aucune autre.
:::

:::point id=P4 type=nombre unite="points" reponse="3"
Deux groupes fictifs boivent la même chose. Le premier totalise 135 points pour 18 enfants, le second 90 points pour 20 enfants. Quel écart entre les moyennes ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La serviette jaune"
Ma grand-mère et sa voisine n'avaient pas le téléphone. Elles avaient deux balcons, et du linge. Une serviette jaune sur le fil, du côté de la rue, voulait dire : « Le café est prêt, descends. » Cela a duré trente-deux ans. Et puis la voisine est morte. Que fait-on, avec une serviette jaune ?

--- solution ---

Elle a continué à l'étendre. Elle disait que c'était pour la faire sécher, et elle était déjà sèche. Je l'ai vue, un matin, la remettre droite avec deux pinces. Elle posait une tasse, aussi. Mon grand-père ne disait rien. Un mardi, l'hiver dernier, on a sonné. C'était une jeune femme avec les cheveux mouillés et des chaussons. Elle venait d'emménager au-dessus, dans l'appartement de sa grand-mère. Elle avait l'air un peu gênée. « Je ne sais pas si c'est encore vrai, a-t-elle dit. Elle m'a toujours expliqué que, quand c'est jaune, il faut descendre. »
:::

## Récapitulatif {#S7}

:::resume
Une hormone est un messager transporté par le sang, lu par les cellules qui ont la bonne serrure. Le sang contient environ 4 g de sucre, les réserves 500. Insuline et glucagon se corrigent en boucle. Et pour juger un effet, on cache l'étiquette : sinon, on voit ce que l'on attend.
:::

:::references
- [insuline-toronto] couvre : les deux essais de janvier 1922.
- [nobel-insuline-1923] couvre : le prix partagé et le brevet.
- [starling-hormone] couvre : le mot « hormone ».
- [quatre-grammes-glucose] couvre : le sucre du sang et les réserves.
- [medlineplus-glucagon] couvre : les deux messagers contraires.
- [sucre-enfants-1995] couvre : les 23 études sur le sucre et les enfants.
- [hoover-milich-1994] couvre : ce que voient des mères prévenues.
:::
