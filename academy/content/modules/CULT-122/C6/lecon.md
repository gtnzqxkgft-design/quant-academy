## Quarante degrés, et la route {#S1}

:::presentation
Une famille du Texas fait quatre heures de route, par quarante degrés, pour un mauvais repas. Le soir, elle découvre que personne ne voulait y aller. À l'inverse, à une foire anglaise, près de huit cents visiteurs devinent ensemble le poids d'un bœuf à moins de 1 % près. Pourquoi un groupe est-il tantôt si bête, tantôt si juste ? Ce chapitre cherche ce qui fait la différence.
:::

:::objectifs
- Repérer une fausse unanimité.
- Raconter l'expérience d'Asch sans la déformer.
- Dire à quelle condition une foule devine bien.
- Mener une réunion où les doutes sortent à temps.
:::

## Personne n'a rien dit {#S2}

:::definition id=def-unanimite titre="Fausse unanimité"
Situation où chacun **doute en silence**, et croit que **les autres sont d'accord**. Le groupe prend alors une décision que presque personne ne voulait.
:::

:::exemple titre="Le voyage à Abilene"
Jerry Harvey raconte cette histoire en 1974. Son beau-père propose le voyage. Sa femme dit que c'est une bonne idée. Lui accepte, pour suivre. Sa belle-mère aussi. Au retour, que découvrent-ils ?

--- solution ---

Que tous auraient préféré rester. Le beau-père avait proposé la sortie en croyant que les autres s'ennuyaient. Chacun avait pris le « oui » des autres pour une envie. C'est le récit d'une seule famille, et non une étude. Mais beaucoup de réunions s'y reconnaissent.
:::

:::attention
« Personne n'a rien dit » n'est pas un résultat. C'est une question que l'on n'a pas encore posée.
:::

:::point id=P1 type=nombre unite="%" reponse="64"
En secret, 50 personnes sont contre un projet. À main levée, 18 seulement le disent. Quelle part des opposants s'est tue ?
:::

## Suivre les autres {#S3}

:::definition id=def-conformisme titre="Conformisme"
Changer sa réponse pour **s'aligner sur celle du groupe**, parce que l'on croit qu'il a raison, ou parce que l'on ne veut pas être seul.
:::

:::exemple titre="Les lignes d'Asch"
Dans les années 1950, Solomon Asch demande laquelle de trois lignes a la même longueur qu'une autre. C'est évident. Mais des complices donnent tous, avant la personne testée, la même réponse fausse. Que trouve-t-il ?

--- solution ---

Sur 123 personnes, 6 suivent le groupe à chaque fois, soit 4,9 %. Plus de la moitié répondent juste au moins neuf fois sur douze. Beaucoup cèdent au moins une fois. Les deux moitiés sont vraies : le groupe pèse, et l'on y résiste souvent. Les manuels ont surtout gardé la première.
:::

:::attention
La force du groupe varie. Une synthèse de 133 études, dans 17 pays, montre qu'elle a baissé aux États-Unis depuis les années 1950.
:::

:::point id=P2 type=nombre unite="réponses" reponse="96"
Dans une expérience, on recueille 150 réponses devant un groupe qui se trompe. 36 % suivent le groupe. Combien ne le suivent pas ?
:::

## La foule qui devine {#S4}

:::definition id=def-foule titre="Sagesse de la foule"
Le milieu, ou la moyenne, de nombreuses estimations est souvent plus juste que la plupart d'entre elles, **si chacune a été faite séparément**.
:::

:::propriete id=prop-foule titre="Deux estimations qui encadrent"
Si deux personnes se trompent en sens contraires, la moyenne de leurs réponses est plus proche du vrai que la moyenne de leurs deux erreurs.
:::

:::demonstration de=prop-foule
Soit $v$ la vraie valeur. L'une répond $v + a$, l'autre $v - b$, avec $a$ et $b$ positifs. La moyenne des réponses est $v + \frac{a - b}{2}$. Son erreur vaut donc la moitié de l'écart entre $a$ et $b$. La moyenne des deux erreurs vaut $\frac{a + b}{2}$, qui est plus grande. Si les deux se trompent du même côté, ce gain disparaît : voilà pourquoi il ne faut pas qu'elles se copient.
:::

:::exemple titre="Le bœuf de Plymouth"
En 1907, Francis Galton dépouille 787 billets. Le milieu des réponses est 1 207 livres. Le bœuf, une fois préparé, en pèse 1 198. Que se passerait-il si les visiteurs avaient répondu à voix haute ?

--- solution ---

L'erreur de la foule est de 9 livres, soit 0,75 %. À voix haute, chacun aurait entendu les précédents. Une étude de 2011, avec 144 étudiants, montre ce qui arrive : les réponses se rapprochent, et elles ne deviennent pas plus justes. On gagne un accord, et l'on perd les erreurs qui se compensaient. Un relecteur a corrigé plus tard les nombres de Galton : 1 208 et 1 197.
:::

:::python
```python
foule = [900, 1150, 1400, 1050]
print(sum(foule) / len(foule))

suiveurs = [900, 950, 980, 930]
print(sum(suiveurs) / len(suiveurs))
```
```sortie
1125.0
940.0
```
:::

:::attention
La foule ne sait pas tout. Si tout le monde se trompe du même côté, le milieu se trompe aussi.
:::

:::point id=P3 type=nombre reponse="275"
Quatre personnes estiment, chacune de son côté : 210, 260, 340 et 290. Quelle est la moyenne ?
:::

## Le chef parle en dernier {#S5}

:::definition id=def-premortem titre="L'échec imaginé"
Avant de commencer, chacun suppose que le projet **a déjà échoué**, et écrit seul pourquoi. Le doute devient une tâche demandée. Le psychologue Gary Klein appelle cet exercice *premortem*.
:::

:::methode titre="Décider à plusieurs"
1. Chacun écrit son avis, seul, avant la discussion.
2. On lit tous les avis.
3. La personne qui décide parle en dernier.
4. On imagine l'échec, et l'on cherche les raisons.
5. On note la décision, et ce que l'on en attend.
:::

:::exemple titre="Chez le régent"
Nelson Mandela raconte les réunions de son enfance, en Afrique du Sud. Chacun y parlait, et l'on critiquait le régent devant lui. Que faisait le régent ?

--- solution ---

Il écoutait sans répondre. À la fin seulement, il résumait, et il cherchait un accord. S'il n'y en avait pas, on se réunissait de nouveau. Cette façon de faire prend du temps. Et elle n'était pas ouverte à tous : Mandela note que les femmes n'y avaient pas la même place.
:::

:::attention
Les preuves que l'échec imaginé évite de vrais échecs restent peu nombreuses. Il coûte dix minutes. C'est un pari raisonnable, pas une recette.
:::

:::point id=P4 type=nombre unite="min" reponse="5"
Une réunion dure 60 minutes, à 9 personnes. Le chef parle 20 minutes. Combien de minutes reste-t-il à chacun des autres ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La plus petite d'abord"
Chez nous, quand il fallait décider quelque chose, mon père faisait le tour de la table en commençant par la plus petite. Ma sœur avait cinq ans. Un soir, il a demandé : « Est-ce qu'on déménage ? » Il avait un nouveau travail, loin. Ma mère avait l'air contente. Mon frère aussi. Pourquoi commencer par elle ?

--- solution ---

« Et Moustache ? » a dit ma sœur. C'était le chat du voisin. Il venait tous les matins, et le voisin n'avait que lui. On a ri, puis on n'a plus ri. Mon frère a dit : « Moi non plus, je ne veux pas trop. » Ma mère a dit : « Je croyais que ça te faisait plaisir », et elle regardait mon père. Lui n'avait encore rien dit. Il a plié sa serviette. « J'accepterai celui d'ici, alors. Il est moins bien payé. » Il avait l'air de quelqu'un à qui l'on vient d'enlever un sac. Le lendemain matin, il a mis lui-même la soucoupe devant la porte.
:::

## Récapitulatif {#S7}

:::resume
Un groupe peut faire ce que personne ne voulait, quand chacun se tait en croyant les autres d'accord. La pression existe, et beaucoup y résistent. Une foule devine bien si chacun répond seul. Donc : on écrit avant de parler, celui qui décide parle en dernier, et l'on demande les doutes au lieu de les attendre.
:::

:::references
- [abilene-1974] couvre : le voyage à Abilene.
- [asch-harford-2015] couvre : la relecture des résultats d'Asch.
- [bond-smith-1996] couvre : les 133 études et leur évolution.
- [galton-boeuf-1907] couvre : les 787 billets.
- [wallis-galton-2014] couvre : la correction des nombres de Galton.
- [lorenz-foule-2011] couvre : les 144 étudiants.
- [mandela-regent] couvre : les réunions chez le régent.
- [klein-premortem-2007] couvre : l'échec imaginé.
:::
