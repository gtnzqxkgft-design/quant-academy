## La voûte qui tient sans colle {#S1}

:::presentation
Une voûte de pierre est un poids qui a trouvé comment ne pas tomber. Sans colle, sans clou, parfois sans acier. Pour lire un bâtiment, on commence par là : suivre le poids, du toit jusqu'au sol, et regarder qui pousse qui en chemin.
:::

:::objectifs
- Dire si une pièce est comprimée ou tirée.
- Trouver la forme d'un arc avec une chaîne, et connaître la limite de cette image.
- Calculer la poussée d'un arc simple.
- Expliquer quand on peut se passer d'acier.
:::

## Des pierres qui se poussent {#S2}

:::definition id=def-compression titre="Comprimé, ou tiré"
Une pièce **comprimée** est **écrasée** par ses deux bouts. Une pièce **tirée** est **étirée**. La pierre, la brique et le béton supportent bien d'être **écrasés**, et mal d'être **tirés**. Dans un **arc**, chaque pierre **pousse** ses voisines, et les **pieds** ne doivent pas reculer.
:::

:::exemple titre="La dernière pierre"
Un arc de vingt pierres est posé sur un moule de bois, le cintre. Peut-on retirer le bois avant la vingtième ?

--- solution ---

Non. Chaque moitié s'appuie sur l'autre. Tant que la pierre du haut manque, aucune des deux n'a d'appui, et tout tombe. Le cintre reste donc jusqu'à la fin, puis on le retire pour l'arc suivant.
:::

:::attention
Une fente n'annonce pas forcément une chute. Un pied qui bouge peut ouvrir une fente, et l'arc trouver un nouvel équilibre. On mesure, on date, on revient. Si elle grandit, on appelle quelqu'un du métier.
:::

:::point id=P1 type=nombre reponse="250" unite="kg"
Un arc symétrique compte 10 blocs de 50 kg. Combien de kilos porte chacun de ses deux pieds ?
:::

## La chaîne retournée {#S3}

:::definition id=def-chaine titre="La règle de Hooke"
Une **chaîne** qui pend est **tirée** partout. Retourne sa **forme** : tu obtiens un **arc** où tout **pousse**. Robert **Hooke** publie cette règle en **1675**, en lettres mélangées. Une **maquette** donne la forme à n'importe quelle taille.
:::

:::exemple titre="Ce que l'image oublie"
Un chercheur conteste la comparaison. Que lui reproche-t-il ?

--- solution ---

Les maillons tournent librement : une chaîne n'a besoin que d'un équilibre des forces. Une pierre peut basculer : un arc doit aussi ne pas tourner. L'image sert à chercher une forme. Pour la valider, il faut un calcul complet, avec l'épaisseur des pierres.
:::

:::point id=P2 type=nombre reponse="6" unite="m"
Une chaîne pend de 12 cm dans une maquette où 1 cm représente 0,5 m. Quelle hauteur aura l'arc ?
:::

## Ce qui pousse les murs {#S4}

:::definition id=def-poussee titre="La poussée"
Un arc appuie vers le **bas**, et il pousse aussi **vers l'extérieur**. Pour un arc bien dessiné, sous une charge régulière : **poussée = charge par mètre × largeur² ÷ (8 × hauteur)**. Un arc **plat** pousse **plus**. Il faut le **retenir** : mur épais, arc-boutant, sol ferme ou barre.
:::

:::exemple titre="D'où vient la formule ?"
Coupe l'arc en deux au sommet. Qu'est-ce qui empêche la moitié gauche de tourner autour de son pied ?

--- solution ---

La charge de cette moitié veut la faire tourner vers l'intérieur : charge × demi-largeur, appliquée au quart de la largeur, donc $w L^2 \div 8$. Au sommet, l'autre moitié la repousse avec la force $H$, à la hauteur $h$ : elle fait $H \times h$. À l'équilibre, $H = w L^2 \div (8 h)$.
:::

:::point id=P3 type=nombre reponse="25" unite="kN"
Un arc porte 6 kN par mètre, franchit 10 m et monte de 3 m. Quelle est sa poussée ?
:::

## Bâtir sans acier {#S5}

:::definition id=def-mince titre="La voûte mince"
On colle de **minces carreaux** en plusieurs **couches**, avec un **plâtre rapide**. Presque pas de support en bois. Si la forme fait **pousser** partout, il n'y a **rien à tirer**, et l'**acier** est inutile. Limite : un **séisme** secoue **de côté**.
:::

:::exemple titre="Mapungubwe"
En Afrique du Sud, dix voûtes couvrent un centre de visite, sans acier. La plus grande franchit 14,5 m, selon la page de son prix d'architecture. Pourquoi ce choix ?

--- solution ---

Environ 200 000 carreaux de terre et de ciment ont été pressés sur place, par une douzaine de personnes, pendant un an. Le matériau vient du sol, et l'argent va aux salaires du lieu. La technique a environ six cents ans, et la forme a été trouvée avec des calculs récents.
:::

:::point id=P4 type=nombre reponse="60"
Exemple fictif : 10 personnes pressent 120 000 carreaux en 200 jours. Combien de carreaux par jour et par personne ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Que voyez-vous, en levant les yeux ? »"
Ne commence pas par le siècle. Commence par le poids.

--- solution ---

« Je vois un poids qui descend. Chaque pierre pousse ses voisines, et rien n'est tiré. La forme est proche de celle d'une chaîne retournée. En bas, la voûte pousse les murs vers l'extérieur : je cherche ce qui les retient, et je trouve ces piles épaisses, dehors. Si l'on aplatissait l'arc, il faudrait les épaissir. Après seulement, je vous dirais de quel siècle elle est. »
:::

## Récapitulatif {#S7}

:::resume
- La pierre aime être écrasée, pas tirée.
- Chaque pierre d'un arc pousse ses voisines.
- La forme d'une chaîne, retournée, donne un arc.
- Une pierre peut basculer : il faut vérifier.
- Un arc plat pousse plus fort les murs.
- L'acier sert là où ça tire.
- Un séisme secoue de côté.
:::

:::references
- [block-chaine-2006] couvre : la chaîne retournée et l'équilibre des arcs.
- [alexakis-hooke] couvre : la critique de cette image.
- [wikipedia-catenary] couvre : l'anagramme de 1675 et la solution de 1705.
- [bshm-anagramme] couvre : les découvertes publiées en lettres mélangées.
- [barcelonaurbana-gaudi] couvre : la maquette de ficelles et de plomb.
- [ocw-maconnerie] couvre : ce que la pierre supporte, et les fentes.
- [boothby-coronelli-2024] couvre : les limites de ces suppositions.
- [libretexts-arcs] couvre : la poussée d'un arc.
- [wikipedia-arc-boutant] couvre : le rôle de l'arc-boutant.
- [mapungubwe-prix] couvre : les dix voûtes et leur portée.
- [mapungubwe-chantier] couvre : les carreaux pressés sur place.
- [mit-mapungubwe] couvre : une maçonnerie sans renfort.
- [structuremag-guastavino] couvre : le plâtre rapide et le peu de support.
- [fema-maconnerie] couvre : la fragilité face aux séismes.
:::
