## La question du 5 juillet {#S1}

:::presentation
Le 5 juillet 1852, Frederick Douglass, né esclave, parle au lendemain de la fête nationale américaine. Il dit tout haut ce que la salle évite. Ce chapitre apprend à discuter avec quelqu'un qui n'est pas d'accord : dire son objection avant lui, redire son idée, corriger une erreur, accorder ce qui est vrai. Et répondre ensuite.
:::

:::objectifs
- Trouver l'objection que la salle pense tout bas, et y répondre.
- Redire l'idée d'un adversaire jusqu'à ce qu'il soit d'accord.
- Corriger une erreur sans humilier.
- Distinguer accorder, préciser et répondre.
:::

## Dire l'objection soi-même {#S2}

:::definition id=def-objection titre="L'objection"
**La raison que quelqu'un a de te dire non.** Souvent, il ne la dit pas. Tant qu'elle reste sans réponse, il n'écoute plus qu'elle.
:::

:::exemple titre="Le 4 juillet de l'esclave"
Devant cinq à six cents personnes, Douglass demande ce que le 4 juillet représente pour l'esclave. Ceux qui l'ont invité combattent l'esclavage. Pourquoi leur poser la question, à eux ?

--- solution ---

Parce qu'ils ont fêté la veille, eux aussi. Il ne les accuse pas de mentir. Il leur montre ce que la fête laisse dehors. Ce n'est pas une question qui attend une réponse : elle retourne la fête vers la salle. Ceux qui l'écoutent ne peuvent plus ne pas y penser.
:::

:::attention
Citer une objection sans y répondre ne convainc pas plus que de se taire. Et en publicité, la différence entre les trois façons de faire est moins nette.
:::

:::point id=P1 type=nombre unite="personnes" reponse="18"
Une salle fictive de 120 personnes. 60 % ont la même objection. Ta réponse en rassure 25 %. Combien de personnes as-tu rassurées ?
:::

## Redire l'idée de l'autre {#S3}

:::definition id=def-rapoport titre="La règle de Rapoport"
Avant de critiquer, **redis l'idée de l'autre** si bien qu'il te remercie. Dis ensuite **vos accords**, puis **ce qu'il t'a appris**. Alors seulement, réponds.
:::

:::exemple titre="Un pantin de paille"
Camille propose de fermer la rue aux voitures le mercredi après-midi. Son voisin répond : « Tu veux interdire les voitures. » Que vient-il de faire ?

--- solution ---

Il a remplacé l'idée de Camille par une autre, plus facile à battre. On appelle cela un homme de paille. Il va gagner, et contre personne. Une phrase fidèle serait : « Tu veux que les enfants puissent jouer dans la rue le mercredi. » Camille dirait oui.
:::

:::python
```python
def oublis(d, r):
    return [x for x in d if x not in r]

dit = ["jeux", "bruit", "air"]
redit = ["bruit"]
print(oublis(dit, redit))
print(round(0.59 / 0.07, 1))
```
```sortie
['jeux', 'air']
8.4
```
:::

:::attention
C'est un conseil de philosophe, pas un résultat mesuré. Et redire une idée que tu trouves cruelle ne t'oblige pas à la partager.
:::

:::point id=P2 type=nombre unite="%" reponse="75"
Ton adversaire a donné 12 raisons. Tu en redis 9 correctement. Quelle part as-tu redite ?
:::

## Corriger sans écraser {#S4}

:::definition id=def-correction titre="Une bonne correction"
Elle commence par **ce qui est vrai**. Elle cite l'erreur **une fois**. Elle dit **pourquoi** c'est faux, et **d'où on le sait**.
:::

:::exemple titre="Vingt-huit essais, quatre pays"
En 2021, deux chercheurs publient 28 expériences menées en Argentine, au Nigeria, en Afrique du Sud et au Royaume-Uni. Sur une échelle de 5 points, que font une fausse nouvelle et sa correction ?

--- solution ---

La fausse nouvelle fait monter l'erreur de moins de 0,07 point. La correction la fait baisser de 0,59, au moins huit fois plus. L'idée que corriger renforce l'erreur n'apparaît pas dans ces pays. Ce sont des moyennes : elles ne disent pas ce que fera ton oncle.
:::

:::attention
Une correction devant tout le monde pousse l'autre à défendre sa place, et plus seulement son idée. Choisis un moment à deux.
:::

:::point id=P3 type=nombre unite="%" reponse="30"
Sur une échelle fictive, une croyance passe de 90 à 63 après une correction. De combien de pour cent baisse-t-elle ?
:::

## Accorder, puis répondre {#S5}

:::definition id=def-conceder titre="Trois gestes"
**Accorder** : « Sur ce point, tu as raison. » **Distinguer** : « Ici, on parle de tel cas. » **Répondre** : « Dans ce cas, voici ce qui se passe. »
:::

:::propriete id=prop-part titre="Une part d'une part"
Dans une salle de $n$ personnes, si une part $a$ a une objection et si tu rassures une part $p$ de celles-là, tu rassures $n \times a \times p$ personnes.
:::

:::demonstration de=prop-part
Ceux qui ont l'objection sont $n \times a$. Tu en rassures une part $p$ : cela fait $(n \times a) \times p$. Comme on peut changer l'ordre d'une multiplication, doubler $a$ ou doubler $p$ donne le même gain. Répondre à l'objection la plus répandue vaut donc autant que mieux répondre à une objection rare.
:::

:::exemple titre="Le bus coûte cher"
Ton voisin dit que le bus coûte trop cher. Tu défends le bus pour aller au lycée. Construis trois phrases.

--- solution ---

« Tu as raison, le ticket est cher. » J'accorde. « Mais ici, on parle du trajet du lycée, avec l'abonnement. » Je distingue. « Il coûte 280 euros par an, et la voiture, 360. » Je réponds, avec un compte qu'il peut vérifier. Les nombres sont fictifs, l'ordre ne l'est pas.
:::

:::attention
Accorder un point que l'on croit faux, pour avoir l'air aimable, c'est mentir avec le sourire.
:::

:::point id=P4 type=nombre unite="%" reponse="62.5"
On te fait 8 objections. Tu en accordes 2, et tu en distingues 1. À quelle part dois-tu encore répondre ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le cahier de gauche"
Mon père et moi, nous nous sommes disputés tous les dimanches pendant vingt ans. La politique, surtout. Il arrivait avec des articles découpés. J'arrivais avec les miens. Ma mère coupait le son en servant la salade. Quand il est mort, j'ai trouvé un cahier dans son bureau. Qu'y avait-il dedans ?

--- solution ---

Sur les pages de gauche, il avait écrit : « Ce qu'elle dit. » Il y avait vingt ans de dimanches. Mes idées étaient là, toutes, avec les dates, et mieux dites que je ne les avais dites. Sur les pages de droite, il avait écrit : « Ce que je réponds. » Il y avait des flèches, des chiffres, de la colère. Vers la fin, beaucoup de pages de droite étaient blanches. Sur la dernière, il y avait trois mots, au crayon : « Elle a raison. » Il ne me l'avait pas dit. J'ai cherché longtemps de quel dimanche il parlait. Et puis j'ai pris un stylo, et sur la page blanche d'à côté, j'ai commencé à écrire ce qu'il disait, lui.
:::

## Récapitulatif {#S7}

:::resume
Dis l'objection avant eux, et réponds-y : la citer ne suffit pas. Redis l'idée de l'autre jusqu'à son « oui ». Corrige en commençant par le vrai, à deux plutôt qu'en public. Accorde ce qui est juste, précise de quel cas tu parles, puis réponds. Et rends-lui la parole.
:::

:::references
- [douglass-1852] couvre : le discours de Rochester.
- [objections-okeefe] couvre : se taire, citer, ou répondre.
- [regles-rapoport] couvre : la règle en quatre temps.
- [porter-wood-2021] couvre : les 28 expériences.
- [correction-quatre-pays] couvre : les quatre pays et les deux nombres.
:::
