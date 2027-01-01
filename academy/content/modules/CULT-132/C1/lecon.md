## Cinq valises dans l'entrée {#S1}

:::presentation
Ce cours te présente trente livres, cinq par chapitre. Ici, cinq départs : une baleine, un roi qui refuse la mort, un voyageur et son désert de sel, une planète qui rend les disparus, et un homme qui rentre chez lui. Pour chacun, une scène, une question, et la façon dont le livre est né. On ne raconte jamais la fin.
:::

:::objectifs
- Raconter une scène de chacun des cinq livres, sans dire la fin.
- Dire comment chacun est né, et comment il a été reçu.
- Calculer ce que gagne un auteur, et ce que perd un texte traduit deux fois.
- Dire ce qu'un livre a de toi, avant même de l'ouvrir.
:::

## La mer, et l'inconnu dans ton lit {#S2}

:::definition id=def-rencontre titre="Rencontrer un livre"
C'est connaître **une scène**, **la question** qu'elle pose, et **comment il est né**. Ce n'est pas l'avoir lu. C'est savoir si l'on a envie de le lire.
:::

:::exemple titre="Moby-Dick, de Herman Melville"
États-Unis, 1851. L'auberge est pleine, et Ismaël doit partager son lit avec Queequeg, un harponneur inconnu. Il en a très peur. L'homme se montre très conciliant. Quelle question cette scène te pose-t-elle ?

--- solution ---

De qui as-tu peur, sans l'avoir rencontré ? Tout le roman est dans cette chambre : un homme simple, un étranger, et la mer qui attend. À Londres, le livre a paru sans son épilogue, peut-être par une erreur d'impression, et cela a pu nuire à l'accueil. Du vivant de Melville, il s'en est vendu environ 3 200.
:::

:::attention
Les scènes de ce cours viennent de notices et de guides de lecture, et non d'une relecture des livres. Quand tu ouvriras le livre, c'est lui qui aura raison.
:::

:::point id=P1 type=nombre unite="dollars" reponse="600"
Un roman fictif coûte 2 dollars. L'auteur touche 12 % du prix. Il en vend 2 500. Combien gagne-t-il ?
:::

## La route, et le texte en morceaux {#S3}

:::definition id=def-tablette titre="Un texte en morceaux"
L'**Épopée de Gilgamesh** a été écrite en Mésopotamie, entre environ 2100 et 1200 avant notre ère, sur des **tablettes d'argile**. Beaucoup sont cassées. On la **reconstitue** à partir de plusieurs copies.
:::

:::exemple titre="Gilgamesh, sans nom d'auteur"
Son ami Enkidu est mort. Le roi part chercher le secret de la vie sans fin. On lui demande de rester éveillé sept jours. Quelle est la question ?

--- solution ---

Que cherche-t-on, quand on ne peut pas accepter ? En 1872, à Londres, un savant a présenté une tablette de ce poème qui raconte un déluge, comme la Bible. En 2011, un musée d'Irak a acheté une autre tablette, à des trafiquants. Elle ajoute vingt lignes, avec des singes et des cigales. Certains pensent qu'il fallait la sauver. D'autres, que payer encourage le pillage.
:::

:::exemple titre="Les Voyages, d'Ibn Battûta"
Il part de Tanger en 1325. Après 25 jours de désert, il entre à Taghaza. Les maisons sont en blocs de sel, et les toits en peau de chameau. Il n'aime pas l'endroit. Que voit un voyageur : le pays, ou lui-même ?

--- solution ---

Les deux, et il faut apprendre à les séparer. Le sel est un fait. Le dégoût est un voyageur qui a soif. Le récit, achevé en 1355, n'a pas été écrit de sa main : il l'a dicté à un jeune lettré. Nous lisons donc un souvenir, raconté, puis mis en belles phrases par un autre.
:::

:::attention
Un récit de voyage ancien n'est pas une photographie. Une partie de ce que l'on y lit a pu être entendue ailleurs, ou arrangée.
:::

:::point id=P2 type=nombre unite="%" reponse="60"
Un texte ancien fictif comptait 800 lignes. On en possède 55 %. On en retrouve 40 de plus. Quelle part possède-t-on maintenant, en % ?
:::

## Une planète, et un traducteur {#S4}

:::definition id=def-traduire titre="Traduire"
C'est **choisir**, à chaque phrase, ce que l'on garde : le sens, le son, le rire. Un traducteur **écrit** un texte nouveau, fidèle à un autre.
:::

:::exemple titre="Solaris, de Stanislas Lem"
Pologne, 1961. Kelvin arrive dans une station au-dessus d'un océan vivant. La femme qu'il a aimée, et qui est morte, est là. Si l'on te rendait quelqu'un, serait-ce lui, ou ton souvenir ?

--- solution ---

Le roman tourne autour de cette question, sans trancher. Il en pose une autre, sans le vouloir : qui lit-on, quand on lit une traduction ? La version anglaise de 1970 a été faite d'après la version française de 1964. Lem la jugeait mauvaise. Il a fallu attendre 2011 pour une traduction anglaise directe du polonais.
:::

:::propriete id=prop-deux titre="Deux pertes ne s'ajoutent pas"
Si une première traduction perd une part $a$, et une seconde une part $b$ de ce qui reste, la perte totale est plus petite que $a + b$.
:::

:::demonstration de=prop-deux
On part d'un tout qui vaut 1. Après la première traduction, il reste $1 - a$. La seconde perd $b \times (1 - a)$. La perte totale est donc $a + b \times (1 - a)$, c'est-à-dire $a + b - a \times b$. Comme $a$ et $b$ sont positifs, $a \times b$ l'est aussi. La perte totale est donc plus petite que $a + b$. On ne peut pas perdre deux fois la même finesse.
:::

:::python
```python
reste = 100
for p in [80, 80, 80]:
    reste = reste * p / 100
    print(round(reste, 1))
```
```sortie
80.0
64.0
51.2
```
:::

:::exemple titre="Lire la sortie"
Trois traductions à la suite, qui gardent chacune 80 %. Que reste-t-il ?

--- solution ---

Un peu plus de la moitié. Chaque traducteur a pourtant fait un bon travail. C'est la chaîne qui coûte. Cherche, sur la page de garde, la mention « traduit de », et vérifie de quelle langue.
:::

:::attention
Une traduction n'est pas seulement une perte. Certaines sont devenues des livres aimés pour eux-mêmes. Le calcul de cette section ne sait pas compter cela.
:::

:::point id=P3 type=nombre unite="finesses" reponse="140"
Un livre fictif contient 250 finesses. Une traduction en garde 80 %. Une seconde, faite d'après la première, garde 70 % du reste. Combien en reste-t-il ?
:::

## Rentrer, et ne plus être le même {#S5}

:::definition id=def-retour titre="Le récit de retour"
Un personnage **revient** là d'où il vient. Il compare le lieu avec son **souvenir**. Le lieu a changé, lui aussi, et il doit trouver une **nouvelle place**.
:::

:::exemple titre="Saison de la migration vers le Nord, de Tayeb Salih"
Soudan, 1966. Après sept ans d'études en Europe, un homme rentre dans son village, au bord du Nil. Il y a là un étranger que personne ne connaît bien. Un soir, ivre, cet homme récite un poème en anglais. Peut-on rentrer chez soi sans avoir changé ?

--- solution ---

Le narrateur croyait être le seul à porter deux mondes. Il découvre un miroir, et il n'aime pas ce qu'il y voit. Le roman est paru d'abord dans une revue de Beyrouth. On a su plus tard qu'elle était financée en secret par les services américains, la CIA. L'auteur n'y pouvait rien. Un livre peut être libre dans une maison qui ne l'est pas.
:::

:::attention
Ce roman parle aussi de violence et de domination. Ce n'est pas une carte postale. Il vaut mieux le savoir avant de l'ouvrir.
:::

:::point id=P4 type=nombre unite="%" reponse="60"
Un village fictif de 400 habitants. Chaque année, 10 anciens partent, et 20 nouveaux arrivent. Tu rentres après 10 ans. Quelle part du village d'aujourd'hui t'a connu, en % ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Toujours pas de baleine"
Mon père conduisait un autobus. Il n'avait jamais lu un roman. Quand je suis partie étudier, j'avais oublié Moby-Dick sur la table de la cuisine. Il a téléphoné le dimanche suivant. « J'en suis à la page 12, a-t-il dit. Il dort avec un type. » Je n'ai pas su quoi répondre. Combien de temps cela a-t-il duré ?

--- solution ---

Quatorze mois. Il en lisait deux pages, au terminus, moteur éteint. Chaque dimanche, il me donnait des nouvelles du bateau. « On a quitté le port. » « Le capitaine est sorti, il n'a pas l'air bien. » « Toujours pas de baleine. » Je riais. Puis je me suis mise à attendre le dimanche. Un soir de juin, le téléphone a sonné. Ce n'était pas le bon jour. J'ai décroché tout de suite. Je l'entendais respirer, et derrière lui, il y avait le bruit de la pluie sur l'autobus. « Je l'ai vue », a dit mon père.
:::

## Récapitulatif {#S7}

:::resume
Moby-Dick commence par un lit partagé avec un inconnu, et s'est peu vendu du vivant de Melville. Gilgamesh nous arrive en morceaux d'argile. Ibn Battûta a dicté ses voyages. Solaris s'est longtemps lu en anglais à travers le français. Chez Salih, celui qui rentre découvre qu'il n'est pas seul à avoir changé.
:::

:::references
- [moby-dick-beinecke] couvre : *Moby-Dick*, l'édition de Londres et les ventes.
- [gilgamesh-epopee] couvre : l'âge du poème, et l'épreuve des sept jours.
- [gilgamesh-cedres-2015] couvre : la tablette achetée en 2011.
- [tablette-deluge-bm] couvre : la tablette du Déluge.
- [ibn-battuta-berkeley] couvre : Taghaza, et le récit dicté.
- [solaris-lem] couvre : *Solaris* et ses traductions.
- [saison-migration-salih] couvre : le roman de Tayeb Salih, et la revue de Beyrouth.
:::
