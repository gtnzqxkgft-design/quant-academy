## Trois petits mots de plus {#S1}

:::presentation
En 1964, les avocats de Nelson Mandela lui demandent d'enlever la dernière phrase de son discours. Il la garde, et il ajoute « s'il le faut ». Ce chapitre construit un discours court, du premier mot au dernier : une entrée, une histoire, une preuve, une réponse, une fin. À la fin du chapitre, tu as un plan de trois minutes.
:::

:::objectifs
- Écrire une première phrase qui fait désirer la suite.
- Choisir entre un récit et une statistique, ou les attacher ensemble.
- Répartir les mots d'un discours de trois minutes.
- Écrire une dernière phrase qui demande quelque chose.
:::

## La première phrase {#S2}

:::definition id=def-premiere titre="L'entrée"
Les premières secondes, quand **tout le monde écoute encore**. Elle montre **le sujet** et donne **envie de la suite**. Les remerciements et le parcours peuvent attendre.
:::

:::exemple titre="Un peu avant minuit"
Le 14 août 1947, l'Inde va devenir indépendante. Nehru commence par un souvenir, « il y a de longues années », et un rendez-vous avec le destin. Qu'ajoute-t-il aussitôt ?

--- solution ---

Que la promesse est tenue « non pas entièrement, ni dans sa pleine mesure, mais très largement ». Le pays vient d'être partagé, dans la violence. Il commence la fête par un aveu. C'est la traduction de l'auteur du cours : le discours est en anglais.
:::

:::attention
« Je vais être bref » prend du temps, et rend les gens méfiants.
:::

:::point id=P1 type=nombre unite="s" reponse="30"
Ton entrée fait 65 mots. Tu parles à 130 mots par minute. Combien de secondes dure-t-elle ?
:::

## Une histoire, ou un nombre {#S3}

:::definition id=def-recit titre="Le récit"
**Une personne**, **un moment**, et **un changement**. Il peut tenir en une phrase. Sans personne ou sans changement, c'est une description.
:::

:::exemple titre="Le lendemain matin"
Une étude de 2024 compare deux messages : une statistique et une histoire. Elle mesure leur effet tout de suite, puis un jour après. Que reste-t-il ?

--- solution ---

L'effet de la statistique baisse de 73 %, celui de l'histoire de 32 %. Sur 100 au départ, il reste 27 et 68 : environ 2,5 fois plus pour l'histoire. Mais si l'on entend beaucoup d'histoires qui se ressemblent, l'avantage disparaît. Une histoire ne dit pas non plus combien de gens sont concernés : pour cela, il faut le nombre.
:::

:::attention
Une histoire vraie peut tromper, si elle est très rare. Dis toujours combien il y en a.
:::

:::point id=P2 type=nombre unite="personnes" reponse="136"
Une histoire convainc 200 personnes. Le lendemain, 32 % sont revenues en arrière. Combien tiennent encore ?
:::

## Cinq morceaux {#S4}

:::definition id=def-plan titre="Le plan en cinq parties"
**Entrée** : la porte. **Récit** : ce qui se passe. **Preuve** : pourquoi c'est vrai. **Réponse** : l'objection que la salle a déjà. **Fin** : ce que l'on demande.
:::

:::exemple titre="Un plan de deux mille ans"
Un manuel latin sans nom d'auteur, vers les années 80 avant notre ère, compte six parties. Quintilien en garde cinq. Faut-il leur obéir ?

--- solution ---

Non. Aristote, bien avant eux, en jugeait deux indispensables : dire de quoi il s'agit, et le prouver. Ces plans sont des conseils de professeurs, et non des lois mesurées. Ils servent surtout à ne rien oublier. Une fois que tu connais le moule, tu peux en sortir.
:::

:::propriete id=prop-mots titre="La taille de ta feuille"
Si tu parles à $w$ mots par minute pendant $m$ minutes, ton texte doit contenir $w \times m$ mots. Une partie qui prend une part $p$ du temps en contient $p \times w \times m$.
:::

:::demonstration de=prop-mots
En une minute, tu dis $w$ mots. En $m$ minutes, à la même vitesse, tu en dis $m$ fois plus : $w \times m$. Une partie qui prend une part $p$ du temps dure $p \times m$ minutes, donc elle contient $w \times p \times m$ mots. En vrai, on ralentit aux endroits importants et l'on se tait parfois : prévois un peu moins.
:::

:::python
```python
def feuille(w, m, parts):
    t = w * m
    return [round(t * p / 100) for p in parts]

print(145 * 3)
print(feuille(145, 3, [20] * 5))
print(feuille(140, 4, [15, 50, 20, 15]))
```
```sortie
435
[87, 87, 87, 87, 87]
[84, 280, 112, 84]
```
:::

:::attention
Le nombre de 145 mots par minute vient de cours en anglais. Chronomètre ta propre voix, en français.
:::

:::point id=P3 type=nombre unite="mots" reponse="120"
Tu parles à 150 mots par minute pendant 4 minutes, en 5 parties égales. Combien de mots par partie ?
:::

## La dernière phrase {#S5}

:::definition id=def-derniere titre="La fin"
Elle **revient au début**, et elle dit **ce que l'on demande** : un geste, un lieu, un moment. Ensuite, on se tait.
:::

:::methode titre="Écrire à l'envers"
1. Écris ce que tu demandes.
2. Écris la dernière phrase.
3. Choisis une preuve et une histoire.
4. Réponds à l'objection la plus forte.
5. Écris la première phrase.
6. Compte les mots, puis coupe.
:::

:::exemple titre="S'il le faut"
Mandela a écrit qu'il était prêt à mourir pour son idéal. Ses avocats craignent que le juge ne le prenne au mot. Pourquoi « s'il le faut » change-t-il la phrase ?

--- solution ---

Sans ces mots, on peut croire qu'il demande la mort. Avec eux, il dit qu'il l'accepterait. Le courage est le même, et le juge garde un autre choix. Il a été condamné à la prison à vie. Il en est sorti en 1990, vingt-sept ans après son arrestation. Personne ne peut dire ce que ces trois mots ont pesé.
:::

:::attention
Une fin qui recommence efface la première. Ce que tu as oublié de dire, la salle ne le sait pas.
:::

:::point id=P4 type=nombre unite="s" reponse="37"
Tu as 3 minutes. L'entrée prend 25 secondes, le milieu 118. Combien de secondes pour la fin ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Levez la main"
Ma mère a été cantinière pendant trente et un ans. Le jour de son départ, on lui a demandé un discours. Elle l'avait écrit, recopié, mis dans son sac. Elle est montée sur la petite estrade, elle a ouvert le sac, et la feuille n'y était pas. Il y avait toute l'école, et les anciens, au fond. Qu'a-t-elle dit ?

--- solution ---

Elle est restée un moment la main dans le sac. Puis elle a levé les yeux, et elle a dit : « Levez la main, ceux à qui j'ai donné du rab. » Il y a eu un petit bruit de tissu. Toutes les mains. Les grands, au fond, le directeur, le facteur. Elle a essayé de continuer, et elle n'a pas pu. « Bon », a-t-elle dit. « Il y a du gratin. » C'était la fin. La feuille était sur la table de la cuisine, à la maison. Je l'ai lue le soir. Elle commençait par : « Mesdames et messieurs, je serai brève. »
:::

## Récapitulatif {#S7}

:::resume
On t'écoute surtout au début et à la fin : soigne ces deux phrases. Une histoire tient mieux qu'un nombre, et le nombre dit combien. Un plan en cinq parties aide à ne rien oublier, sans être une loi. Compte tes mots. Termine par une demande claire, puis tais-toi.
:::

:::references
- [mandela-rivonia-1964] couvre : la dernière phrase et les avocats.
- [nehru-minuit-1947] couvre : la première phrase de la nuit du 14 août 1947.
- [recits-graeber-2024] couvre : l'histoire, la statistique et le lendemain.
- [plan-herennius] couvre : le plan en six parties, et en cinq.
- [debit-wingrove-2017] couvre : les 145 mots par minute.
:::
