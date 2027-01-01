## Vingt-six fois le noir {#S1}

:::presentation
Le 18 août 1913, à Monte-Carlo, la boule de la roulette tombe vingt-six fois de suite sur le noir. Les joueurs se ruent sur le rouge, convaincus qu'il est en retard. Ce chapitre montre trois façons de mal lire le hasard : lui prêter une mémoire, voir une cause dans chaque paquet, et s'attribuer un simple retour à l'ordinaire. Il montre aussi que des savants s'y sont trompés.
:::

:::objectifs
- Dire quand le passé compte, et quand il ne compte pas.
- Comparer un paquet à ce que ferait le hasard.
- Prévoir ce qui suit un résultat exceptionnel.
- Chercher un groupe de comparaison avant de croire une cause.
:::

## Le hasard ne se souvient pas {#S2}

:::definition id=def-independance titre="Événements indépendants"
Deux événements sont indépendants quand **connaître l'un ne change pas la chance de l'autre**. Deux lancers de pièce le sont. Deux cartes tirées sans remise ne le sont pas.
:::

:::exemple titre="La série, et le tour suivant"
Une roulette européenne a 37 cases, dont 18 noires. Quelle est la chance de vingt-six noirs de suite ? Et celle du noir au tour suivant ?

--- solution ---

La série entière a environ une chance sur 67 millions, quand on l'annonce d'avance. Mais une fois les vingt-six tours passés, le suivant n'en sait rien : $18 \div 37$, soit 48,6 %. Ceux qui misaient sur le rouge avaient la même chance que le matin.
:::

:::attention
« Cela finit par s'équilibrer » est vrai des **parts**, sur un très grand nombre d'essais. Rien ne vient rattraper les écarts déjà faits.
:::

:::point id=P1 type=nombre unite="%" reponse="30"
Une urne contient 50 boules, dont 15 rouges. On remet la boule après chaque tirage. Six rouges viennent de sortir. Quelle est la chance que la suivante soit rouge ?
:::

## Le hasard fait des paquets {#S3}

:::definition id=def-paquet titre="Paquet dû au hasard"
Des cas **groupés** dans le temps ou dans l'espace, sans cause commune. Pour le savoir, on compare leur nombre à celui que donnerait le hasard seul.
:::

:::propriete id=prop-piles titre="Que des piles"
Si $n$ personnes lancent chacune $k$ fois une pièce équilibrée, environ $\frac{n}{2^k}$ ne font que des piles.
:::

:::demonstration de=prop-piles
Au premier lancer, la moitié environ tombe sur pile : il reste $\frac{n}{2}$ personnes. Parmi elles, la moitié refait pile : il reste $\frac{n}{4}$. Chaque lancer divise encore par deux, puisque la pièce n'a pas de mémoire. Après $k$ lancers, il reste $\frac{n}{2^k}$ personnes, en moyenne.
:::

:::exemple titre="Londres sous les bombes"
Des habitants pensent que certains quartiers sont visés. Un actuaire, R. D. Clarke, découpe le sud de la ville en 576 carrés et y compte 537 bombes. Son article paraît en 1946. Que trouve-t-il ?

--- solution ---

Le hasard seul prévoit 227 carrés sans bombe. Il y en a 229. Trente-cinq carrés en ont reçu trois. Tout cela ressemble de très près au hasard. Les paquets étaient réels, et personne ne les avait voulus.
:::

:::python
```python
n = 1000
for k in range(1, 11, 3):
    print(k, "lancers :", n / 2**k)
```
```sortie
1 lancers : 500.0
4 lancers : 62.5
7 lancers : 7.8125
10 lancers : 0.9765625
```
:::

:::attention
Le hasard explique beaucoup de paquets, mais pas tous. Si les comptes dépassent nettement ce qu'il prévoit, il faut chercher.
:::

:::point id=P2 type=nombre unite="personnes" reponse="10"
160 personnes lancent chacune une pièce quatre fois. Combien, environ, ne font que des piles ?
:::

## Après l'exceptionnel {#S4}

:::definition id=def-retour titre="Retour vers la moyenne"
Quand un résultat dépend en partie du hasard, un résultat **extrême** est le plus souvent suivi d'un résultat **plus proche de la moyenne**.
:::

:::exemple titre="L'instructeur de vol"
Un instructeur de l'armée de l'air israélienne jure que le compliment gâte les pilotes, et que le reproche les améliore. Il l'a vu cent fois. Que voit-il vraiment ?

--- solution ---

Il complimente après un vol exceptionnel. Le suivant est plus ordinaire, avec ou sans compliment. Il reproche après un vol désastreux. Le suivant est meilleur, avec ou sans reproche. Ce qu'il voit est exact. La cause qu'il y met est fausse.
:::

:::attention
Le retour vers la moyenne joue dans les deux sens, et il ne dit pas que les progrès n'existent pas. Il dit qu'un seul résultat ne suffit pas à les voir.
:::

:::point id=P3 type=nombre reponse="13"
Une classe a 10 de moyenne. Un élève vient d'avoir 16. D'habitude, la moitié de l'écart se retrouve au contrôle suivant. Quelle note attends-tu ?
:::

## Comparer avant de croire {#S5}

:::definition id=def-temoin titre="Groupe de comparaison"
Un groupe **semblable**, au départ, à celui que l'on étudie, et pour lequel on n'a **rien changé**. Il montre ce qui serait arrivé de toute façon.
:::

:::methode titre="Devant une série"
1. Le passé change-t-il vraiment la chance du prochain cas ?
2. Combien de cas sans histoire ai-je oubliés ?
3. Que ferait le hasard seul ?
4. Que sont devenus ceux qui n'ont rien changé ?
:::

:::exemple titre="La main chaude, deux fois"
En 1985, des chercheurs comparent la réussite des tireurs après une série réussie à leur réussite habituelle. Elles se ressemblent. Ils concluent à une illusion. Où est la faute ?

--- solution ---

Dans un petit nombre de tirs, même une pièce sans talent semble faire **moins** bien après une série, à cause de la façon de compter. Avec trois lancers, la moyenne est de 42 %, et non de 50. Un joueur qui fait « pareil » fait donc mieux que prévu. Miller et Sanjurjo l'ont montré en 2018. La taille de la main chaude se discute encore.
:::

:::attention
Comparer aussi les conclusions célèbres fait partie du travail. La roulette, elle, n'a toujours pas de main.
:::

:::point id=P4 type=nombre unite="points" reponse="2"
Avec une méthode, un groupe passe de 5 à 12 points. Un groupe semblable, sans la méthode, passe de 4 à 9. Combien de points peut-on attribuer à la méthode ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Les numéros de mon oncle"
Mon oncle jouait au loto tous les vendredis. Toujours les mêmes numéros. Un jour, à table, je lui ai expliqué, avec une serviette en papier, qu'ils n'avaient pas plus de chances de sortir parce qu'ils n'étaient jamais sortis. Il m'a écouté jusqu'au bout. Il a gardé la serviette. Pourquoi a-t-il joué quand même ?

--- solution ---

Je l'ai su bien plus tard, quand il a fallu vider ses tiroirs. Il y avait les tickets, tous, attachés par année avec un élastique. Aucun n'avait été vérifié. Ma tante les a regardés un long moment. Le 4, c'était ma sœur. Le 11, mon père. Le 23, elle. Le 30, c'était moi. « Il disait qu'il allait jouer, a-t-elle dit. Il s'asseyait au café avec son stylo. Et il nous écrivait. » La serviette était pliée dans le fond, avec mon calcul. Il avait ajouté, en dessous : « Il a raison, ce petit. »
:::

## Récapitulatif {#S7}

:::resume
Un tirage indépendant n'a pas de mémoire : rien n'est en retard. Le hasard fait des paquets, et il faut compter aussi les cas vides. Un résultat exceptionnel est souvent suivi d'un résultat ordinaire, quoi que l'on fasse. Avant de croire une cause, regarde ce que devient un groupe semblable où rien n'a changé.
:::

:::references
- [montecarlo-1913] couvre : les vingt-six noirs de 1913 et leurs chances.
- [clarke-1946] couvre : les bombes de Londres et les carrés.
- [regression-manuel] couvre : l'instructeur de vol.
- [galton-1886] couvre : les tailles des parents et des enfants.
- [gilovich-1985] couvre : la main chaude vue comme une illusion.
- [miller-sanjurjo-2018] couvre : la faute de comptage.
:::
