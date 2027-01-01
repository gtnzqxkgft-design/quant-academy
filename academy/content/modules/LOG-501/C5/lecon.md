## Ce que l'on photographie {#S1}

:::presentation
Depuis des dizaines d'années, des milliers de visiteurs reviennent de chez Toyota avec des photos. Beaucoup ont copié les outils. Peu ont obtenu les résultats. Ce chapitre cherche ce que les photos ne montrent pas, avec une usine américaine rouverte en 1984, une filiale prise en faute en 2023, et une réserve de puces que l'on n'attendait pas là. Toyota n'y est ni un héros ni un coupable. Les ateliers des calculs sont fictifs.
:::

:::objectifs
- Dire à quel problème répond un outil.
- Comparer le prix d'un arrêt et celui d'un silence.
- Distinguer ce qui vient des gens et ce qui vient du système.
- Trouver les exceptions d'une règle célèbre.
:::

## L'outil, et sa raison {#S2}

:::definition id=def-outil titre="Copier la réponse, oublier la question"
Un **outil** est visible : une étiquette, un cordon, un tableau. Sa **raison** ne l'est pas : le problème qu'il montre, et ce que l'on fait quand il le montre. Spear et Bowen ont étudié plus de quarante usines pendant quatre ans. Pour eux, le cœur du système est une suite d'expériences : on dit ce que l'on attend, on regarde ce qui arrive, et l'on corrige tout de suite.
:::

:::exemple titre="Deux mille contre deux"
En 2007, un reportage de la BBC compte environ 2 000 appels par semaine au cordon, dans une usine Toyota du Kentucky. Dans une usine neuve d'un concurrent, environ deux. Laquelle a le plus de problèmes ?

--- solution ---

On ne peut pas le savoir avec ces deux nombres. On sait seulement laquelle en **entend** parler. Deux mille appels par semaine font à peu près un appel toutes les deux minutes et demie, si l'on compte seize heures par jour. Chacun demande qu'une personne soit prête à venir. Le cordon ne coûte presque rien. Les gens qui accourent, sans reproche, toute la journée, sont la vraie dépense. Nous avons lu ce reportage par l'intermédiaire d'un blog spécialisé.
:::

:::attention
Un outil peut en supposer un autre. Des étiquettes sans réglages courts donnent de grandes séries bien étiquetées.
:::

:::point id=P1 type=nombre reponse="15"
Une usine reçoit 1 200 appels par semaine. Elle travaille 5 jours, avec 2 équipes de 8 heures chaque jour. Combien d'appels par heure ?
:::

## Le signal que l'on ose donner {#S3}

:::definition id=def-signal titre="Le coût d'un problème qui avance"
Un défaut coûte peu là où il naît. Il coûte plus à chaque étape, parce que l'on a construit par-dessus. Un **signal** le rend visible tôt. Il n'a de valeur que si celui qui le donne n'en paie pas le prix.
:::

:::exemple titre="Une filiale qui n'a pas osé"
Le 20 décembre 2023, une commission rend son rapport sur Daihatsu, une filiale de Toyota. Elle a trouvé 174 irrégularités nouvelles, dans 25 catégories d'essais, sur 64 modèles et 3 moteurs. Certaines remontent à 1989. Comment est-ce possible, dans ce groupe ?

--- solution ---

La commission cite des délais de développement trop serrés, et une forte pression pour réussir les essais du premier coup. Elle n'a pas jugé Toyota responsable de ces fautes. Toyota a de son côté parlé de sa responsabilité de surveillance. Le groupe le plus célèbre pour son cordon avait donc une maison où l'on ne le tirait pas. Cela ne prouve pas que la méthode est fausse. Cela montre qu'elle ne se transmet ni par le nom, ni par l'affiche.
:::

:::attention
Un indicateur d'alertes qui baisse peut annoncer deux choses opposées. Ne récompense jamais la baisse sans être allé voir.
:::

:::point id=P2 type=nombre unite="€" reponse="500"
Une ligne sort 40 voitures par heure. Un appel l'arrête 3 minutes. Chaque voiture non faite coûte 250 €. Combien coûte cet arrêt ?
:::

## Les mêmes gens, autrement {#S4}

:::definition id=def-memes titre="Le système avant les personnes"
Un **système de travail** : les règles, les réponses aux problèmes, la confiance, les conséquences. Quand les mêmes personnes donnent des résultats très différents dans deux systèmes, l'explication « ce sont de mauvais ouvriers » ne tient plus.
:::

:::exemple titre="Fremont, 1982, puis 1984"
L'usine de General Motors à Fremont, en Californie, ferme en 1982. Les absences y dépassent souvent 20 %. Elle rouvre en 1984 sous le nom de NUMMI, gérée avec Toyota. Elle reprend 85 % de ses anciens salariés, selon un chercheur. Les absences tombent à 2 ou 3 %, et sa qualité devient l'une des meilleures du constructeur. Que peut-on en conclure ?

--- solution ---

Que le système comptait énormément. Mais pas qu'il expliquait tout. Ces ouvriers avaient perdu leur emploi pendant deux ans. Le contrat leur offrait aussi une protection contre les licenciements. Le constructeur a essayé de refaire la même chose dans une autre usine, à Van Nuys. Là, personne n'avait vécu la fermeture, et des cadres refusaient d'arrêter la ligne, parce que leur prime dépendait du nombre de voitures. La copie a échoué. L'une des sources est le récit d'un ancien de Toyota : il connaît l'histoire de près, et il n'est pas neutre.
:::

:::propriete id=prop-effectif titre="Employer assez de monde"
Si une part $a$ des salariés est absente, avec $a < 1$, il faut employer $\frac{n}{1-a}$ personnes pour en avoir $n$ présentes.
:::

:::demonstration de=prop-effectif
Soit $x$ le nombre de salariés. Les absents sont $a x$, donc les présents sont $x - a x = (1-a)\,x$. On veut $(1-a)\,x = n$. Comme $a < 1$, le nombre $1 - a$ n'est pas nul, et l'on peut diviser : $x = \frac{n}{1-a}$. Avec $a = 0{,}20$, on trouve $1{,}25\,n$ : il faut 25 % de monde en plus, et non 20 %.
:::

:::python
```python
def employer(n, a):
    return n / (1 - a / 100)

for a in (2, 5, 10, 20):
    print(a, round(employer(400, a)))
```
```sortie
2 408
5 421
10 444
20 500
```
:::

:::point id=P3 type=nombre unite="personnes" reponse="400"
Un atelier a besoin de 340 personnes présentes. 15 % des salariés sont absents chaque jour. Combien faut-il en employer ?
:::

## Juste à temps, sauf quand {#S5}

:::definition id=def-juste titre="Le stock couvre le temps de remplacement"
« Juste à temps » veut dire : garder ce que l'on consommera **en attendant le suivant**, et rien de plus. Pour une pièce livrée chaque heure, c'est presque rien. Pour une pièce qui met quatre mois à venir, c'est quatre mois.
:::

:::methode titre="S'inspirer sans singer"
1. Quel est **mon** problème ?
2. Quel problème leur outil résout-il ?
3. Qu'est-ce qui doit être vrai pour qu'il marche ?
4. Où l'essayer, en petit ?
5. Qu'en disent ceux qui s'en servent ?
:::

:::exemple titre="Le placard plein de puces"
Après le séisme de 2011, Toyota dresse la liste de ses pièces fragiles. Il demande à des fournisseurs de garder de deux à six mois de puces, selon le temps qu'il faut pour en recevoir. En mars 2021, la presse raconte que Toyota résiste mieux que les autres. Fin de l'histoire ?

--- solution ---

Non. En août 2021, Toyota annonce qu'il réduira sa production de septembre d'environ 40 %, à cause des puces et de l'épidémie dans des usines d'Asie du Sud-Est. La réserve avait fait gagner des mois. Elle n'était pas infinie. Deux leçons à la fois : la règle célèbre avait ses exceptions depuis dix ans, et l'exception elle-même avait une limite. Un article écrit en mars ne pouvait pas le savoir.
:::

:::attention
Cite un succès avec sa date. Puis cherche ce qui s'est passé après.
:::

:::point id=P4 type=nombre unite="€" reponse="30000"
Une pièce met 10 semaines à arriver. On en utilise 600 par semaine, à 5 € pièce. Combien vaut le stock qui couvre l'attente ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La berceuse de ma tante"
Mon neveu ne s'endormait qu'avec ma tante. Mes parents avaient tout copié : la berceuse, la lumière, la couverture. Rien. Un soir, ils ont filmé ma tante pour trouver. Que voyait-on ?

--- solution ---

Rien. Elle chantait faux, comme tout le monde. Ils ont regardé trois fois. Puis ma mère a coupé le son. Et là, on ne voyait plus que cela : ma tante ne faisait rien d'autre. Elle n'avait pas son téléphone. Elle ne regardait pas la porte. Elle n'attendait pas qu'il dorme. Mon père, le lendemain, a laissé sa montre dans la cuisine. Il s'est assis par terre, à côté du lit, sans se presser. Il a oublié la moitié des paroles. Le petit a pris son doigt, et il a dormi. Mon père est resté là longtemps, avec son doigt prisonnier.
:::

## Récapitulatif {#S7}

:::resume
Un outil sans sa raison est un décor. Un signal ne vaut que si l'on ose le donner. Les mêmes personnes, dans un autre système, peuvent donner un tout autre résultat. « Juste à temps » veut dire couvrir le temps de remplacement, court ou long. Et un succès se raconte avec sa date, puis avec la suite.
:::

:::references
- [toyota-adn] couvre : l'étude des quarante usines.
- [toyota-corde-2007] couvre : les appels au cordon, d'après la BBC.
- [nummi-shook] couvre : le récit de l'usine rouverte.
- [nummi-adler] couvre : les absences et les anciens salariés.
- [nummi-npr-2010] couvre : la formation, et la copie ratée.
- [nummi-van-nuys] couvre : la comparaison des deux usines.
- [daihatsu-2023] couvre : les 174 irrégularités.
- [daihatsu-causes-2023] couvre : les causes relevées.
- [toyota-reuters-2021] couvre : les listes de pièces et les puces.
- [toyota-puces-2021] couvre : la liste de 1 500 pièces.
- [toyota-septembre-2021] couvre : la baisse de septembre 2021.
:::
