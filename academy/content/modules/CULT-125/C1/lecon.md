## Une table de cuisine {#S1}

:::presentation
Vers 1937, George Stibitz construit sur sa table de cuisine une machine qui sait ajouter un et un. Ta tablette fait la même chose, des milliards de fois plus vite, avec 28 milliards d'interrupteurs. Ce chapitre va de l'une à l'autre : comment un interrupteur calcule, pourquoi deux chiffres suffisent, et pourquoi la puce la plus fine du monde se fait presque en un seul endroit, alors qu'elle vient du sable.
:::

:::objectifs
- Expliquer comment des interrupteurs peuvent calculer.
- Lire et additionner de petits nombres binaires.
- Compter ce que donne un doublement répété.
- Distinguer un nom de vente, une mesure et un savoir-faire.
:::

## Un interrupteur en commande un autre {#S2}

:::definition id=def-transistor titre="Transistor"
Un **interrupteur sans pièce qui bouge**. Une petite tension sur une entrée, la grille, laisse passer le courant. Sans elle, le courant ne passe pas.
:::

:::propriete id=prop-reglages titre="Le nombre de réglages"
Avec $n$ interrupteurs, chacun ouvert ou fermé, il existe $2^n$ réglages différents.
:::

:::demonstration de=prop-reglages
Avec un interrupteur, il y a deux réglages. Ajoutes-en un : chaque ancien réglage en donne deux, l'un avec le nouveau fermé, l'autre avec le nouveau ouvert. Le nombre double. Après $n$ interrupteurs, on a doublé $n$ fois, en partant de un : $2^n$.
:::

:::exemple titre="Et, ou"
Deux boutons et une lampe. Comment la faire s'allumer seulement si les deux sont appuyés ? Et si un seul suffit ?

--- solution ---

L'un derrière l'autre, sur le même fil : il faut les deux. C'est « et ». Côte à côte, chacun sur son fil : un seul suffit. C'est « ou ». Avec ces deux montages, et un troisième qui inverse, on fabrique toutes les opérations d'un ordinateur. Chaque sortie commande l'entrée suivante.
:::

:::attention
Un interrupteur ne sait rien. Le calcul est dans la façon de les relier.
:::

:::point id=P1 type=nombre unite="réglages" reponse="1024"
Une machine a 10 interrupteurs, chacun ouvert ou fermé. Combien de réglages différents ?
:::

## Compter avec deux chiffres {#S3}

:::definition id=def-binaire titre="Écriture binaire"
Une écriture des nombres avec **deux chiffres, 0 et 1**. Chaque case vaut **le double** de la case à sa droite : un, deux, quatre, huit, seize.
:::

:::exemple titre="La plus petite addition"
La machine de Stibitz ajoute deux chiffres binaires. Quels résultats peut-elle donner ?

--- solution ---

0 + 0 = 0, 0 + 1 = 1, 1 + 0 = 1, et 1 + 1 = 10, qui se lit « un, zéro » et vaut deux. Il faut donc deux ampoules pour montrer la réponse : une pour le chiffre, une pour la retenue. Une telle machine pour chaque colonne, et l'on additionne des nombres aussi longs que l'on veut.
:::

:::python
```python
def binaire(n):
    t = ""
    while n > 0:
        t = str(n % 2) + t
        n = n // 2
    return t

print(binaire(5))
print(binaire(19))
print(binaire(1000))
```
```sortie
101
10011
1111101000
```
:::

:::attention
« 10 » ne se lit pas dix, en binaire. Il vaut deux. Un nombre et son écriture sont deux choses.
:::

:::point id=P2 type=nombre reponse="27"
Combien vaut le nombre binaire 11011, en écriture ordinaire ?
:::

## Doubler, encore et encore {#S4}

:::definition id=def-doublement titre="Croissance par doublement"
Une quantité qui est **multipliée par deux à chaque période**. Chaque période ajoute autant que tout ce qui existait avant elle.
:::

:::exemple titre="De 2 300 à 28 milliards"
En 1971, la puce 4004, conçue pour une calculatrice japonaise, compte 2 300 transistors. En 2024, une puce de tablette en compte 28 milliards. Combien de temps faut-il, en moyenne, pour doubler ?

--- solution ---

Le rapport est d'environ 12,2 millions. Or $2^{23}$ vaut 8,4 millions, et $2^{24}$ en vaut 16,8. Il a donc fallu entre 23 et 24 doublements. En 53 ans, cela fait un doublement tous les deux ans et trois mois environ. En 1965, Gordon Moore avait remarqué ce rythme. Il l'a corrigé en 1975 : tous les deux ans, plutôt que tous les ans.
:::

:::attention
Ce rythme n'est pas une loi de la nature. Des gens l'ont tenu. Une pièce ne peut pas devenir plus petite que les atomes qui la composent.
:::

:::point id=P3 type=nombre unite="millions" reponse="80"
Une puce a 5 millions de transistors. Ce nombre double tous les 2 ans. Combien de millions dans 8 ans ?
:::

## Le sable et la main {#S5}

:::definition id=def-puce titre="Puce"
Une petite plaquette de **silicium** très pur, sur laquelle on a gravé, avec de la lumière, des milliards de transistors **déjà reliés** entre eux.
:::

:::methode titre="Lire une annonce technique"
1. Cherche ce que l'on peut compter.
2. Demande comment cela a été mesuré.
3. Sépare le nom de vente et la mesure.
4. Demande qui sait le fabriquer, et où.
:::

:::exemple titre="Trois nanomètres"
Une puce est vendue comme « 3 nanomètres ». Que mesure ce nombre ?

--- solution ---

Aucune pièce de la puce. L'écart entre deux grilles est d'environ 45 à 48 nanomètres, au moins quinze fois plus. C'est le nom d'une génération. Le vrai tour de force est ailleurs : selon un document officiel néerlandais de 2022, 92 % de la capacité mondiale des puces les plus fines est à Taïwan. Et une seule entreprise, aux Pays-Bas, fabrique les machines qui les gravent.
:::

:::attention
La part du silicium dans la croûte terrestre est donnée entre 26 et 30 %, selon les sources. La part de Taïwan date de 2022 au plus tard, et elle peut avoir changé.
:::

:::point id=P4 type=nombre unite="fois" reponse="9"
Exemple fictif. Une puce s'appelle « 6 nanomètres ». L'écart mesuré entre ses grilles est de 54 nanomètres. Combien de fois plus grand que le nom ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Un bocal sur l'étagère"
Ma grand-mère tient son téléphone à deux mains, comme un oiseau. « Et là-dedans, il y a quoi ? » Je dis : « Du sable. Du sable très propre, avec un dessin dessus. » Elle me regarde pour voir si je me moque. Puis elle se lève. Pourquoi ?

--- solution ---

Elle est revenue avec le bocal de l'étagère. Je l'ai toujours vu là. C'est le sable de la plage où mon grand-père l'a demandée en mariage, en 1962. Il en avait plein les chaussures, elle les avait vidées dans un pot de confiture. « Alors c'est pareil », a-t-elle dit. J'allais expliquer le silicium. Elle a posé le téléphone à côté du bocal, bien droit. « Le tien, tu as mis ta voix dedans. Le mien aussi, il y a quelqu'un. » Depuis, elle le range là tous les soirs. Quand je l'appelle, il sonne contre le verre.
:::

## Récapitulatif {#S7}

:::resume
Un ordinateur est fait d'interrupteurs qui en commandent d'autres. Deux états suffisent pour compter : chaque case vaut le double de sa voisine. En doublant vingt-quatre fois environ, on est passé de 2 300 à 28 milliards de transistors. La matière vient du sable. Ce qui est rare, c'est le savoir-faire. Un nom de vente n'est pas une mesure.
:::

:::references
- [chm-modele-k] couvre : la machine de la table de cuisine.
- [intel-transistor] couvre : l'interrupteur sans pièce mobile.
- [intel-4004] couvre : la puce de 1971.
- [apple-m4] couvre : le nombre de transistors de 2024.
- [moore-1965] couvre : le rythme du doublement.
- [silicium-sable] couvre : le silicium et le quartz.
- [trois-nm] couvre : le nom « 3 nanomètres ».
- [rvo-puces] couvre : la part de Taïwan.
- [oec-puces] couvre : le fabricant des machines de gravure.
- [ily-signe] couvre : le geste de la main à trois doigts.
:::
