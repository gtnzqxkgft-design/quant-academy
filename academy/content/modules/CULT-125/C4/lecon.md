## Une copie très propre {#S1}

:::presentation
En 2013, un informaticien découvre que son photocopieur change les chiffres d'un plan : 21,11 devient 14,13. L'image est nette, et fausse. Pour comprendre comment c'est possible, il faut ouvrir une image : un tableau de nombres, trois petites lampes par point, et un choix de ce que l'on jette. À la fin, on regarde ce qui se passe quand ton doigt touche le verre.
:::

:::objectifs
- Calculer le nombre de points et le poids d'une image.
- Expliquer une couleur avec trois nombres.
- Dire ce qu'une compression garde et ce qu'elle jette.
- Expliquer comment un écran sent un doigt.
:::

## Un tableau de nombres {#S2}

:::definition id=def-pixel titre="Pixel"
Une **case** de l'image, décrite par **un ou plusieurs nombres**. Elle ne contient aucun détail plus petit qu'elle.
:::

:::exemple titre="Le premier visage"
En 1957, Russell Kirsch fait entrer dans un ordinateur une photo de son fils de trois mois : 176 points sur 176. Combien pèse-t-elle, à un bit par point ?

--- solution ---

176 × 176 = 30 976 points. Huit bits font un octet : 30 976 ÷ 8 = 3 872 octets. Une photo de téléphone compte aujourd'hui des millions de points, mais la règle est la même. Un visage qui couvre huit points reste un visage de huit points, même sur un très grand écran.
:::

:::attention
Un logiciel qui « améliore » une image ajoute des détails vraisemblables. Il ne retrouve pas ceux qui manquaient.
:::

:::point id=P1 type=nombre unite="octets" reponse="1200"
Une image en noir et blanc fait 120 points sur 80, à 1 bit par point. Combien d'octets ?
:::

## Trois petites lampes {#S3}

:::definition id=def-couleur titre="Couleur d'un point"
**Trois nombres de 0 à 255** : la quantité de **rouge**, de **vert** et de **bleu**. On additionne des lumières : les trois à fond donnent du blanc, les trois à zéro donnent du noir.
:::

:::propriete id=prop-cube titre="Le nombre de couleurs"
Si chaque lampe a $n$ réglages, on peut faire $n^3$ couleurs.
:::

:::demonstration de=prop-cube
Choisis le rouge : $n$ possibilités. Pour chacune, $n$ possibilités de vert : cela fait $n \times n$ mélanges. Pour chacun de ces mélanges, $n$ possibilités de bleu : $n \times n \times n = n^3$. Avec 256 réglages, $256^3 = 16\,777\,216$.
:::

:::exemple titre="Une image de film"
Un écran de 1 920 points sur 1 080. Combien pèse une image, sans compression ? Et une seconde de film ?

--- solution ---

2 073 600 points, à trois octets chacun : 6 220 800 octets, environ 6,2 mégaoctets. Un film montre vingt-quatre images par seconde, donc environ 149 mégaoctets à chaque seconde. Deux heures dépasseraient un téraoctet. Sans compression, il n'y aurait pas de film sur ton téléphone.
:::

:::python
```python
def poids(l, h):
    return l * h * 3

p = poids(1920, 1080)
print(p)
print(round(p / 1000000, 1))
print(256 ** 3)
```
```sortie
6220800
6.2
16777216
```
:::

:::attention
Passer une couleur en gris fait perdre la teinte. Un logiciel qui recolorie une vieille photo fait une supposition.
:::

:::point id=P2 type=nombre unite="octets" reponse="1440000"
Une image en couleurs fait 800 points sur 600, à 3 octets par point. Combien d'octets, sans compression ?
:::

## Ce que l'on jette {#S4}

:::definition id=def-perte titre="Compression avec perte"
Un fichier rendu **plus petit** en **arrondissant les détails** que l'œil voit le moins. Ce qui est arrondi **ne revient pas**.
:::

:::exemple titre="Comment une photo maigrit"
Le format JPEG, adopté en 1992, rend une photo bien plus légère. Que fait-il ?

--- solution ---

Il découpe l'image en carrés de huit points sur huit. Dans chacun, il sépare les grandes variations et les petits détails, avec un calcul publié en 1974 par Nasir Ahmed et deux collègues. Puis il arrondit les petits détails. Un ciel uni se réduit à presque rien. Une foule résiste mieux.
:::

:::exemple titre="Le photocopieur"
David Kriesel retrouve le défaut sur d'autres documents : des 6 deviennent des 8. Est-ce la faute de la compression en général ?

--- solution ---

Non. La machine réutilisait des morceaux qui se ressemblaient, au réglage le plus économe. Le fabricant a répondu que le défaut n'existait qu'à ce réglage. Kriesel lui-même ne condamne pas la méthode, mais la façon de s'en servir. La leçon reste : une copie importante se compare à l'original.
:::

:::attention
Le flou avertit. Une erreur nette n'avertit pas.
:::

:::point id=P3 type=nombre unite="%" reponse="80"
Une photo brute de 30 mégaoctets devient un fichier de 6 mégaoctets. Quelle part a disparu ?
:::

## L'écran te sent {#S5}

:::definition id=def-tactile titre="Écran tactile capacitif"
Sous le verre, une **grille** de lignes et de colonnes porte une très faible charge. Ton doigt **conduit l'électricité** : il **dérange** la grille à l'endroit où il s'approche, et l'écran le repère.
:::

:::methode titre="Comprendre un écran qui n'obéit plus"
1. Demande ce que l'écran sent : un corps conducteur.
2. Cherche ce qui bloque : un gant, une peau très sèche.
3. Cherche ce qui imite un doigt : l'eau, du métal.
4. Sèche, essuie, essaie encore. La force ne change rien.
:::

:::exemple titre="Une idée plus vieille que ton téléphone"
Qui a inventé l'écran tactile ?

--- solution ---

Plusieurs personnes. Au Royaume-Uni, Eric Johnson en décrit un dès 1965. Au début des années 1970, Frank Beck et Bent Stumpe en mettent au point un, transparent, pour piloter une machine du CERN. Il faut ensuite des dizaines d'années pour qu'il arrive dans une poche. Une invention a rarement un seul jour de naissance.
:::

:::attention
Il existe d'autres écrans tactiles, qui réagissent à la pression ou à la lumière. Certains distributeurs de billets en ont un.
:::

:::point id=P4 type=nombre unite="points" reponse="576"
Sous un écran, 32 lignes croisent 18 colonnes. Combien de croisements ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La vitre"
Ma petite sœur est née trop tôt. Les premiers jours, elle était derrière une vitre, et l'on n'avait pas le droit de la toucher. Mon père venait le soir, après le travail. Il posait un doigt sur le verre, et il restait là. J'avais sept ans. J'ai demandé : « Elle le sent ? » Qu'a-t-il répondu ?

--- solution ---

« Non », a-t-il dit. « Mais moi, oui. » Il avait pris une photo, avec un petit appareil qui faisait de tout petits fichiers. On voit une tache rose, et le rond de son doigt sur la vitre. Douze points de large. On a essayé de l'agrandir, pour ses dix ans. Cela ne donne rien. Elle l'a mise sur l'écran de son téléphone quand même. Pour le déverrouiller, elle pose son doigt juste là, sur le rond. Elle a dit que c'était un hasard.
:::

## Récapitulatif {#S7}

:::resume
Une image est un tableau de cases, et chaque case contient des nombres : trois, pour une couleur. Agrandir n'ajoute aucun détail. Comprimer avec perte, c'est jeter ce que l'œil voit le moins, sans retour possible. Une copie nette peut être fausse. L'écran, lui, sent que ton corps conduit l'électricité.
:::

:::references
- [xerox-kriesel-2013] couvre : le photocopieur qui change les chiffres.
- [nist-kirsch-1957] couvre : la photo de 1957.
- [harvard-couleurs] couvre : les trois nombres d'une couleur.
- [ams-compression-images] couvre : les carrés de huit sur huit.
- [dct-1974] couvre : le calcul de 1974 et le format de 1992.
- [cern-tactile] couvre : les premiers écrans tactiles.
- [mit-tactile] couvre : le rôle du corps conducteur.
- [umich-tactile] couvre : la grille et ses croisements.
:::
