## Sept millions de trop {#S1}

:::presentation
En 2022, une étude donne 17 millions d'habitants à la Papouasie-Nouvelle-Guinée. Deux ans plus tard, des agents vont voir sur place et en comptent un peu plus de 10 millions. Comment compte-t-on un pays ? Et que vaut un nombre quand personne n'est allé voir ? Ce chapitre apprend à demander d'où vient un nombre d'habitants, et à en estimer un soi-même.
:::

:::objectifs
- Distinguer un nombre compté, un nombre estimé et un nombre prolongé vers l'avenir.
- Estimer une population à partir de toits et d'une enquête.
- Traduire un taux de croissance en années, avec la règle de 70.
- Lire une date symbole pour ce qu'elle est.
:::

## Compter porte à porte {#S2}

:::definition id=def-recensement titre="Le recensement"
**Compter chaque habitant**, à une **même date**, en allant voir ou en demandant à chacun. Un sondage, lui, n'interroge qu'une petite partie des gens.
:::

:::exemple titre="Quarante ans sans compter"
Le dernier recensement de tout le Congo, la République démocratique, date de 1984 : environ 30 millions de personnes. L'estimation d'aujourd'hui est proche de 112,8 millions. D'où vient ce second nombre ?

--- solution ---

D'un calcul. On part de 1984, puis on ajoute des naissances, on retire des décès, on corrige avec des enquêtes. Le pays aurait donc presque quatre fois plus d'habitants qu'au dernier compte. Aucun agent n'a fait le tour entre les deux. Un nouveau recensement se prépare.
:::

:::attention
Un recensement oublie aussi des gens : ceux qui n'ont pas d'adresse, ceux que l'on n'ose pas déclarer. Le vrai nombre, personne ne le possède.
:::

:::point id=P1 type=nombre unite="jours" reponse="15"
Une ville fictive a 3 000 logements. 10 agents visitent chacun 20 logements par jour. Combien de jours pour tout visiter ?
:::

## Estimer sans frapper {#S3}

:::definition id=def-estimation titre="L'estimation"
Un nombre **calculé à partir d'indices**, avec une **méthode que l'on peut expliquer**. Une bonne estimation donne aussi **sa marge**.
:::

:::exemple titre="Dix-sept millions, ou dix"
Avant le recensement, on avait pour la Papouasie-Nouvelle-Guinée 9,4 millions, 11,7 millions et 17 millions, selon la méthode. Le recensement en trouve 10 185 363. Les satellites se trompent-ils ?

--- solution ---

Un satellite voit des toits, et il ne voit pas qui dort dessous. L'estimation la plus haute dépasse le compte des deux tiers, sans que l'on sache bien pourquoi. Le recensement a pu, lui aussi, manquer des villages éloignés. On retient les deux nombres, leur méthode, et l'on préfère celui qui est allé voir.
:::

:::attention
Dans une estimation, le grand nombre est souvent le plus sûr. C'est le petit, le nombre de personnes par toit, qui fait tout bouger.
:::

:::point id=P2 type=nombre unite="habitants" reponse="840"
Une image fictive montre 300 toits. 70 % sont habités, par 4 personnes chacun. Combien d'habitants estimes-tu ?
:::

## La règle de 70 {#S4}

:::propriete id=prop-70 titre="La règle de 70"
Une population qui grandit de $p$ % par an **double en environ $70 \div p$ années**, si le taux reste le même et s'il est petit.
:::

:::demonstration de=prop-70
Chaque année, on multiplie par $1 + p \div 100$. On cherche le nombre d'années $t$ tel que $(1 + p \div 100)^t = 2$. Le logarithme donne $t = \ln(2) \div \ln(1 + p \div 100)$. Pour un petit taux, $\ln(1 + p \div 100)$ est presque égal à $p \div 100$. Et $\ln(2)$ vaut environ 0,693. Donc $t$ est proche de $69{,}3 \div p$. On arrondit à 70, qui se divise mieux de tête.
:::

:::exemple titre="Le record de 1963"
La population mondiale grandissait de 2,3 % par an en 1963, et de 0,9 % en 2023. Que devient le temps de doublement ?

--- solution ---

70 ÷ 2,3 : environ 30 ans. 70 ÷ 0,9 : environ 78 ans. La population grandit donc moins vite, et elle grandit encore. Comme le taux continue de baisser, on ne s'attend pas à un nouveau doublement.
:::

:::python
```python
def annees(p):
    x = 100
    n = 0
    while x < 200:
        x = x * (1 + p / 100)
        n = n + 1
    return n

print(annees(2), 70 / 2)
print(annees(5), 70 / 5)
print(annees(50), 70 / 50)
```
```sortie
36 35.0
15 14.0
2 1.4
```
:::

:::attention
Un taux qui baisse ne veut pas dire une population qui baisse. Il faudrait que le taux passe sous zéro.
:::

:::point id=P3 type=nombre unite="ans" reponse="20"
Une ville fictive grandit de 3,5 % par an. En combien d'années double-t-elle, d'après la règle de 70 ?
:::

## Une date calculée {#S5}

:::definition id=def-datesymbole titre="La date symbole"
Un **jour choisi d'après un calcul**, pour faire parler d'un nombre. Ce n'est **pas un comptage** : le vrai moment peut être plus tôt, ou plus tard.
:::

:::exemple titre="La huit milliardième"
Le 15 novembre 2022, à 1 h 29, Vinice naît à Manille. On la présente comme la huit milliardième personne du monde. Qui l'a décidé ?

--- solution ---

L'ONU avait calculé le jour. La commission de la population des Philippines a choisi un bébé. Aucun calcul ne désignait Vinice. Il avait fallu environ douze ans pour gagner un milliard, et l'on prévoit environ quinze ans pour le suivant, vers 2037.
:::

:::attention
Ajoute « environ » devant une date symbole. Le mot est court, et il remet le brouillard à sa place.
:::

:::point id=P4 type=nombre unite="ans" reponse="12"
Un pays fictif a 30 millions d'habitants, et il en gagne 2 millions par an. Dans combien d'années en aura-t-il 54 millions ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La case du nombre"
Ma mère a été agente recenseuse, un hiver, dans un village de montagne. Au bout d'un chemin, il y avait une maison avec un seul homme dedans. Il avait mis une nappe. Elle a demandé : « Combien de personnes vivent ici ? » Il a répondu : « Deux. » Que devait-elle écrire ?

--- solution ---

Il y avait deux bols sur l'égouttoir, et un seul manteau à la patère. Elle a compris. Elle a demandé, très doucement : « Et le premier janvier dernier, vous étiez combien ? » Il a réfléchi. « Le premier, elle était encore là », a-t-il dit. Ma mère a regardé la règle, sur sa feuille : c'était bien cette date-là qui comptait. Elle a écrit « deux », et elle a demandé le prénom. Il l'a épelé, lettre par lettre, et il a vérifié qu'elle écrivait bien. Elle dit que de tout l'hiver, c'est le nombre dont elle est la plus sûre.
:::

## Récapitulatif {#S7}

:::resume
Un nombre d'habitants est compté, estimé ou prolongé. Demande qui l'a trouvé, quand, et à combien près. Pour estimer, compte les toits, puis méfie-toi du nombre de gens dessous. La règle de 70 traduit un taux en années. La population mondiale grandit encore, de moins en moins vite, depuis 1963.
:::

:::references
- [png-recensement] couvre : la Papouasie-Nouvelle-Guinée, avant et après le compte.
- [rdc-recensement] couvre : le recensement de 1984 et l'estimation actuelle.
- [owid-croissance] couvre : les taux de 1963 et de 2023.
- [onu-huit-milliards] couvre : la date calculée, les douze et les quinze ans.
- [manille-vinice] couvre : la petite fille choisie à Manille.
:::
