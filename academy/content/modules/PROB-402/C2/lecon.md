## Des portes à sens unique {#S1}

:::presentation
Avant de calculer, on regarde le dessin. Peut-on revenir ? Peut-on rester coincé ? Existe-t-il un rythme ? Ce chapitre répond à ces questions avec des flèches, et ces réponses décident de tout le comportement à long terme.
:::

:::objectifs
- Dire quels états sont accessibles depuis un autre.
- Regrouper les états en classes.
- Reconnaître un état transitoire, récurrent ou absorbant.
- Calculer une période.
:::

## Où peut-on aller ? {#S2}

:::definition id=def-acces titre="Accessible, communiquer"
$j$ est **accessible** depuis $i$ s'il existe un chemin de flèches de $i$ vers $j$, en autant de pas que l'on veut. $i$ et $j$ **communiquent** si chacun est accessible depuis l'autre.
:::

:::exemple titre="Lire une matrice comme un dessin"
Lignes : $(0{,}5 \,; 0{,}5 \,; 0)$, $(0 \,; 0 \,; 1)$, $(0 \,; 0 \,; 1)$. L'état 3 est-il accessible depuis 1 ?

--- solution ---

La case $(1, 3)$ est nulle, mais $1 \to 2$ puis $2 \to 3$ : oui, en deux pas.
:::

:::point id=P1 type=nombre reponse="3"
Flèches : $1 \to 2$, $2 \to 3$, $3 \to 4$, $4 \to 4$. Combien d'états sont accessibles depuis 2, lui compris ?
:::

## Les groupes {#S3}

:::definition id=def-classe titre="Classe, chaîne irréductible"
Une **classe** réunit tous les états qui communiquent entre eux. Chaque état appartient à une seule classe.
- Une classe est **fermée** si aucune flèche n'en sort.
- Une chaîne est **irréductible** si elle n'a qu'une classe.
:::

:::point id=P2 type=nombre reponse="2"
Flèches : $1 \to 2$, $2 \to 3$, $3 \to 1$, $3 \to 4$, $4 \to 4$. Combien de classes ?
:::

## Revenir, ou pas {#S4}

:::definition id=def-nature titre="Transitoire, récurrent, absorbant"
- **Récurrent** : parti de l'état, on y revient avec probabilité 1.
- **Transitoire** : on risque de ne jamais y revenir.
- **Absorbant** : on ne le quitte plus. C'est un état récurrent particulier.
:::

:::propriete id=prop-fini titre="Dans une chaîne finie"
Un état est récurrent si, et seulement si, sa classe est fermée. Il existe toujours au moins un état récurrent.
:::

:::demonstration de=prop-fini
Si une flèche sort de la classe, on peut la prendre un jour, et rien ne ramène : l'état est transitoire. Si la classe est fermée, on y reste pour toujours. Un état de la classe est visité une infinité de fois, car ils sont en nombre fini. Depuis cet état, chacun des autres a une chance fixe d'être atteint à chaque passage : il le sera donc sans fin.
:::

:::propriete id=prop-visites titre="Nombre moyen de visites"
Si la probabilité de revenir vaut $f < 1$, le nombre moyen de visites, la première comprise, vaut $\dfrac{1}{1 - f}$.
:::

:::point id=P3 type=nombre reponse="2,5"
On revient dans un état avec probabilité 0,6 après chaque départ. Quel est le nombre moyen de visites, la première comprise ?
:::

## Le rythme d'une chaîne {#S5}

:::definition id=def-periode titre="Période"
La **période** d'un état est le plus grand diviseur commun de toutes les durées de retour possibles. Si elle vaut 1, l'état est **apériodique**. Tous les états d'une même classe ont la même période.
:::

:::methode titre="Trouver la période"
1. Lister quelques durées de retour possibles.
2. Chercher leur plus grand diviseur commun.
3. Une flèche d'un état vers lui-même donne tout de suite 1.
:::

:::point id=P4 type=nombre reponse="2"
Un état peut être retrouvé en 6 pas ou en 10 pas. Quelle est sa période ?
:::

## Comme un quant {#S6}

:::exemple titre="Un modèle qui finit toujours mal"
Notes A et B, plus un défaut définitif, accessible depuis A et B. Que dire de A et B ?

--- solution ---

Le défaut est accessible et sans retour : A et B sont transitoires. À l'infini, le modèle ne contient que des défauts. On l'utilise donc sur quelques années, pas sur un siècle.
:::

:::attention
Avant de parler du « long terme » d'une chaîne, compte ses classes fermées et vérifie sa période.
:::

## Récapitulatif {#S7}

:::resume
- Accessible : il existe un chemin de flèches.
- Classe : aller et retour possibles.
- Transitoire : on peut partir pour toujours.
- Récurrent : on revient toujours.
- Période : plus grand diviseur commun des durées de retour.
:::

:::references
- [mit-6-041] couvre : états récurrents et transitoires, classes, périodicité d'une chaîne finie.
- [bertsekas-tsitsiklis] couvre : la classification des états ; ouvrage non ouvert.
:::
