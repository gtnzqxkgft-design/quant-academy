## Pousse une table {#S1}

:::presentation
Ce chapitre regarde ce qui te fait bouger. Un muscle ne sait que tirer, et c'est pour cela qu'il en faut deux. Il est attaché si près de l'articulation qu'il paie chaque geste plusieurs fois. Les os, eux, se défont quand plus rien ne pèse. Et le dessin qui explique tout cela oublie presque tout.
:::

:::objectifs
- Expliquer comment on pousse avec des muscles qui tirent.
- Calculer la force d'un muscle à partir de deux distances.
- Calculer ce qu'un os perd en quelques mois sans poids.
- Dire ce qu'un modèle garde, et ce qu'il laisse dehors.
:::

## Tirer, jamais pousser {#S2}

:::definition id=def-paire titre="Des muscles par deux"
Un muscle **tire** quand il se raccourcit. Il ne peut pas pousser. Autour d'une articulation, un muscle **fait** le mouvement et un autre fait le **mouvement contraire** : devant la cuisse pour tendre le genou, derrière pour le plier.
:::

:::exemple titre="Comment pousse-t-on une porte ?"
Tu pousses une porte, et ton bras se tend. Rien, dans ton bras, ne sait pousser. Comment est-ce possible ?

--- solution ---

Le muscle de l'arrière du bras tire sur l'os de l'avant-bras, de l'autre côté du coude. L'avant-bras bascule, et la main avance. Pendant ce temps, le biceps se relâche. S'il tirait aussi, rien ne bougerait. Les doigts marchent de la même façon, avec de longs cordons tirés depuis l'avant-bras.
:::

:::attention
Ce cours explique un corps qui marche normalement. Il ne propose aucun exercice. Une douleur ou une question sur tes muscles et tes os se pose à un médecin.
:::

:::point id=P1 type=nombre unite="câbles" reponse="56"
Une main de robot fictive a 7 doigts, et 4 articulations par doigt. Chacune se plie et se déplie. Combien de câbles ?
:::

## Beaucoup de force, et un long chemin {#S3}

:::definition id=def-levier titre="Le bras comme un levier"
Le coude est le **point d'appui**. Le muscle tire à une petite distance $a$ du coude. La charge est à une grande distance $b$. Le muscle doit tirer $b \div a$ **fois** plus fort que la charge, et la main va $b \div a$ **fois** plus loin que l'attache.
:::

:::propriete id=prop-levier titre="Ce que l'on perd en force, on le gagne en chemin"
Si une charge de poids $m$ est tenue à la distance $b$, le muscle attaché à la distance $a$ tire avec la force $m \times b \div a$.
:::

:::demonstration de=prop-levier
Le bras ne tourne pas : les deux effets s'équilibrent autour du coude. L'effet d'une force est cette force, multipliée par sa distance à l'appui. Pour la charge, c'est $m \times b$. Pour le muscle qui tire avec la force $x$, c'est $x \times a$. L'égalité $x \times a = m \times b$ donne $x = m \times b \div a$. Et quand le bras tourne un peu, chaque point avance en proportion de sa distance au coude : la main avance donc $b \div a$ fois plus que l'attache.
:::

:::python
```python
charge = 64
fois = 7.38
biceps = charge * fois
print(round(biceps))
print(round(biceps - charge))
print(round(biceps / 9.8))
```
```sortie
472
408
48
```
:::

:::exemple titre="Lire la sortie"
Un manuel de physique étudie un bras plié à angle droit. L'objet et l'avant-bras pèsent environ 64 newtons. Que disent les trois lignes ?

--- solution ---

La première est la force du biceps, en newtons. La deuxième est ce que le coude encaisse, et le manuel trouve 407. La troisième traduit la première en kilos : le biceps tire comme s'il portait 48 kg, pour en tenir 6,5. Le corps n'a pas choisi la force. Il a choisi une main qui va vite et loin.
:::

:::attention
Le nombre 7,38 vaut pour ce bras, dans cette position. Change l'angle, et il change.
:::

:::point id=P2 type=nombre unite="kg" reponse="36"
Un muscle fictif s'attache à 5 cm du coude. Une charge de 6 kg est tenue à 30 cm. Il tire comme s'il portait combien de kilos ?
:::

## Un os se défait quand il ne porte plus {#S4}

:::definition id=def-os titre="Un os vivant"
Une matière que le corps **défait et refait** toute la vie. Son épaisseur s'ajuste à ce qu'on lui demande de **porter**. Quand il ne porte plus, on en défait plus que l'on n'en refait.
:::

:::exemple titre="Six mois sans peser"
Dans l'espace, sans précaution, la densité de certains os baisse de 1 à 1,5 % par mois. Que perd-on en six mois, et que fait-on ?

--- solution ---

De 6 à 9 %, en comptant à partir du départ. Les équipages font en moyenne deux heures d'exercice par jour, avec des machines et des sangles, pour que quelque chose leur pèse de nouveau. Cela limite la perte. Les chercheurs travaillent encore à la réduire. Une poutre, rangée six mois dans un grenier, ressort pareille. Un os, non.
:::

:::attention
Ces nombres viennent de quelques dizaines de personnes, très entraînées, dans un lieu très particulier. Ils montrent comment un os se comporte. Ils ne disent rien du tien.
:::

:::point id=P3 type=nombre unite="unités" reponse="940"
Un os fictif de 1 000 unités perd 1,5 % de sa densité de départ chaque mois, pendant 4 mois. Combien d'unités reste-t-il ?
:::

## Deux barres et une ficelle {#S5}

:::definition id=def-modele titre="Un modèle"
Une **image simple** d'une chose compliquée. Elle garde ce qui sert à la question, et elle **oublie exprès** le reste. Un modèle n'est ni vrai ni faux : il est utile pour certaines questions, et trompeur pour d'autres.
:::

:::methode titre="Se servir d'un modèle sans se faire avoir"
1. Écris la question, avec un point d'interrogation.
2. Garde le moins de choses possible pour y répondre.
3. Calcule.
4. Compare avec une mesure.
5. Écris à côté du nombre : dans quel cas il vaut, et ce que tu as laissé dehors.
:::

:::exemple titre="Ce que le dessin du bras a laissé dehors"
Dans le livre, le bras est fait de deux barres et d'une ficelle. Que faudrait-il ajouter pour décrire un vrai geste ?

--- solution ---

Les autres muscles, qui partagent l'effort. L'angle, qui change tout au long du mouvement. La vitesse. Les cordons, qui s'étirent un peu. Et la personne, qui change d'avis. Si l'on ajoutait tout, on ne pourrait plus calculer à la main. Le dessin est donc un choix. Il répond bien à une question : pourquoi est-ce si fatigant de tenir un sac ?
:::

:::attention
Un nombre avec deux chiffres après la virgule a l'air très sûr de lui. Il n'est pas plus vrai que le dessin dont il sort.
:::

:::point id=P4 type=nombre unite="N" reponse="270"
Pour tenir une charge, il faut 450 newtons en tout. Le biceps fictif en fait 60 %. Combien de newtons pour lui ?
:::

## Comme face à un proche {#S6}

:::exemple titre="L'épaule de mon père"
Mon père était facteur. Il avait une épaule plus basse que l'autre, du côté du sac. Sur les photos, il se redressait, et il en faisait trop, alors il penchait de l'autre côté. Quand il est mort, il restait son manteau, un beau manteau bleu marine. Nous l'avons essayé chacun notre tour, devant l'armoire à glace. Que faire, d'un manteau qui ne va à personne ?

--- solution ---

Il tombait de travers sur tout le monde. Sur moi, sur mon cousin, et sur le voisin, qui passait par là. La doublure avait pris son pli à lui. Ma mère tirait sur le col, et cela repartait. Et puis mon frère est entré, avec sa fille sur le bras. Il l'a posée, il a enfilé les manches, sans y croire. Ma mère a reculé d'un pas. Il tombait droit. Mon frère s'est regardé de face, puis de profil. Il ne comprenait pas. C'est ma mère qui a vu. Sa fille a trois ans. Elle tendait déjà les mains pour remonter, et il s'est penché pour la prendre, comme chaque jour, toujours du même côté.
:::

## Récapitulatif {#S7}

:::resume
Un muscle tire et ne pousse pas : il en faut un pour chaque sens. Attaché près du coude, il paie plusieurs fois la charge, et la main gagne de la vitesse et du chemin. Un os se défait quand il ne porte plus. Un modèle oublie exprès : dis pour quelle position il vaut.
:::

:::references
- [openstax-muscles-paires] couvre : les muscles qui agissent par deux.
- [openstax-leviers-muscles] couvre : la force du biceps et celle sur le coude.
- [nasa-os-espace] couvre : la perte de densité des os en mission.
- [nasa-exercice] couvre : les deux heures d'exercice par jour.
:::
