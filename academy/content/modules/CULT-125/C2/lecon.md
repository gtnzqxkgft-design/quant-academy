## Deux lettres, puis plus rien {#S1}

:::presentation
Le premier message d'internet faisait deux lettres, parce que la machine est tombée en panne à la troisième. Aujourd'hui, ta photo traverse l'océan en moins d'une seconde, coupée en deux mille morceaux, par un câble de verre posé au fond de la mer. Ce chapitre suit ce voyage : les morceaux, la lumière, l'attente, et ce qui se passe quand un câble casse.
:::

:::objectifs
- Expliquer pourquoi un message part en paquets.
- Calculer le temps que met la lumière dans un câble.
- Distinguer le délai et le débit.
- Dire quand un deuxième chemin protège vraiment.
:::

## Couper en paquets {#S2}

:::definition id=def-paquet titre="Paquet"
Un **petit morceau de message**, avec une **adresse** et un **numéro**. Chaque machine du réseau lit l'adresse et le fait avancer. L'arrivée remet les morceaux dans l'ordre et réclame ceux qui manquent.
:::

:::exemple titre="Une photo"
Un paquet courant fait 1 500 octets, dont 40 d'adresse et de contrôle. Combien de paquets pour une photo de 3 000 000 d'octets ? Et que se passe-t-il si l'un d'eux se perd ?

--- solution ---

Il reste 1 460 octets de photo par paquet. 3 000 000 ÷ 1 460 = 2 054,8, donc 2 055 paquets. Si le numéro 812 manque, l'arrivée le voit, parce qu'elle a le 811 et le 813. Elle le réclame. On renvoie 1 500 octets, et non trois millions.
:::

:::attention
Un paquet n'a pas de chemin réservé. Il le partage avec les paquets de tout le monde. C'est pour cela qu'un message passe pendant qu'un film se télécharge.
:::

:::point id=P1 type=nombre unite="paquets" reponse="200"
Un fichier de 292 000 octets part en paquets de 1 500 octets, dont 40 d'adresse et de contrôle. Combien de paquets ?
:::

## La lumière sous la mer {#S3}

:::definition id=def-fibre titre="Fibre optique"
Un **fil de verre** très fin où passe de la **lumière**. Allumée ou éteinte, elle transporte des uns et des zéros, à environ **200 000 kilomètres par seconde**.
:::

:::propriete id=prop-delai titre="Le délai minimal"
Pour une ville à $d$ kilomètres par le câble, un aller et retour prend au moins $\frac{2d}{200}$ millisecondes.
:::

:::demonstration de=prop-delai
La question parcourt $d$ kilomètres, et la réponse aussi : $2d$ en tout. La lumière fait 200 000 kilomètres en une seconde, donc 200 kilomètres en une milliseconde. Il faut autant de millisecondes qu'il y a de fois 200 dans $2d$. Les machines en route ne peuvent qu'ajouter du temps.
:::

:::exemple titre="Du Brésil au Portugal"
Depuis 2021, un câble d'environ 6 000 kilomètres relie directement Fortaleza, au Brésil, à Sines, au Portugal. L'entreprise annonce un aller et retour en moins de 60 millisecondes. Est-ce loin de la limite ?

--- solution ---

Non. 12 000 kilomètres en 60 millisecondes font 200 000 kilomètres par seconde : c'est la vitesse de la lumière dans le verre, les deux tiers de sa vitesse dans le vide. L'entreprise donne aussi 70 millisecondes sur une autre page. Dans les deux cas, on est tout près de ce que permet la physique.
:::

:::python
```python
def delai(km):
    return 2 * km / 200

for km in [500, 6000, 17000]:
    print(km, delai(km))
```
```sortie
500 5.0
6000 60.0
17000 170.0
```
:::

:::attention
Environ 99 % des échanges entre continents passent par ces câbles. Les satellites sont précieux là où aucun câble n'arrive.
:::

:::point id=P2 type=nombre unite="ms" reponse="70"
Deux villes sont à 7 000 kilomètres par le câble. La lumière y fait 200 kilomètres par milliseconde. Quel est le délai minimal, aller et retour ?
:::

## Large ou rapide {#S4}

:::definition id=def-delai titre="Délai et débit"
Le **délai** est l'attente avant que la réponse commence à arriver, en millisecondes. Le **débit** est la quantité qui passe chaque seconde, en mégabits par seconde.
:::

:::exemple titre="Trois gigaoctets"
Une ligne est vendue « 100 mégabits par seconde ». Combien de temps pour recevoir un fichier de 3 gigaoctets ?

--- solution ---

Un octet fait 8 bits. 3 gigaoctets font 3 000 mégaoctets, donc 24 000 mégabits. 24 000 ÷ 100 = 240 secondes, soit quatre minutes. Si l'on oublie le 8, on trouve trente secondes, et l'on croit que la ligne est en panne.
:::

:::attention
Un gros débit ne raccourcit pas l'attente. Pour un film, regarde le débit. Pour une conversation ou un jeu, regarde le délai.
:::

:::point id=P3 type=nombre unite="s" reponse="200"
Un fichier pèse 4 gigaoctets. La ligne fait 160 mégabits par seconde. Combien de secondes pour le recevoir ?
:::

## Un autre chemin {#S5}

:::definition id=def-redondance titre="Redondance"
Le fait de prévoir **un autre chemin**, ou une autre machine, **en cas de panne**. Elle protège seulement si les deux ne peuvent pas tomber ensemble.
:::

:::methode titre="Vérifier un chemin de secours"
1. Nomme ce qui peut couper le premier chemin.
2. Suis le second jusqu'au bout.
3. Cherche un endroit commun : un pont, un port, une prise.
4. S'il y en a un, tu n'as qu'un seul chemin à cet endroit.
:::

:::exemple titre="Quatre câbles, un seul endroit"
Le 14 mars 2024, quatre câbles cèdent au large de la Côte d'Ivoire. Treize pays d'Afrique sont touchés. N'avait-on pas prévu plusieurs chemins ?

--- solution ---

Si, mais ils passaient près les uns des autres. Trois de ces câbles ont été réparés en 30, 37 et 43 jours, soit 36,7 jours en moyenne. Aux Tonga, il n'y avait qu'un câble : après une éruption, l'archipel est resté 38 jours sans internet. On dit souvent que le réseau contourne les pannes. C'est vrai quand il reste un chemin.
:::

:::attention
Multiplier deux pannes n'a de sens que si elles sont indépendantes. Une ancre, un séisme ou une pelleteuse ne lit pas les probabilités.
:::

:::point id=P4 type=nombre unite="%" reponse="0.16"
Exemple fictif. Deux câbles indépendants sont chacun en panne 4 % du temps. Quelle part du temps le sont-ils ensemble, en pour cent ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Deux pots de yaourt"
Quand on était petits, ma sœur et moi, on avait un téléphone : deux pots de yaourt, et une ficelle dans le couloir. Il fallait la tendre, sinon on n'entendait rien. Elle est partie étudier à six cents kilomètres. En rangeant sa chambre, j'ai trouvé son pot, sous le lit. Il manquait la ficelle. Où était-elle ?

--- solution ---

Je lui ai envoyé une photo du pot, sans rien écrire. Six cents kilomètres : six millisecondes, aller et retour. Elle a mis plus longtemps que cela. Elle m'a renvoyé une photo de sa clé, celle de sa chambre là-bas. La ficelle était nouée dessus. « Il faut bien que quelqu'un tienne l'autre bout », disait le message. J'ai mis le pot sur mon bureau. Parfois, quand c'est difficile, je lui écris seulement : « Tends. » Et elle appelle.
:::

## Récapitulatif {#S7}

:::resume
Un message part en paquets, qui portent une adresse et un numéro. Entre les continents, ils passent par des fils de verre, sous la mer, à 200 000 kilomètres par seconde. Le délai est l'attente, le débit est la quantité. Un second chemin protège s'il ne croise pas le premier.
:::

:::references
- [kleinrock-1969] couvre : les deux premières lettres.
- [cloudflare-paquet] couvre : la taille d'un paquet courant.
- [ellalink-2021] couvre : le câble entre le Brésil et le Portugal.
- [bipm-constantes-si] couvre : la vitesse de la lumière dans le vide.
- [onu-cables] couvre : la part des câbles sous-marins.
- [isoc-afrique-2024] couvre : la coupure de mars 2024 et les réparations.
- [sbs-tonga] couvre : les 38 jours des Tonga.
:::
