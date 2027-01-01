## Le mot que l'on a perdu {#S1}

:::presentation
Le 13 mai 1940, Churchill promet quatre choses à son pays. On n'en a retenu que trois. Pourquoi certaines phrases restent-elles, et pas d'autres ? Ce chapitre montre quatre outils : faire court, faire sonner, redire, et s'arrêter à trois. Il montre aussi leur défaut commun : ils marchent aussi bien pour le faux que pour le vrai.
:::

:::objectifs
- Calculer un débit de parole et raccourcir un texte.
- Nommer la figure qui fait tenir une phrase : rime, contraste, reprise, trois temps.
- Te protéger d'une phrase qui sonne trop bien.
- Réécrire une phrase plate.
:::

## Faire court {#S2}

:::definition id=def-bref titre="La brièveté"
Dire une idée avec **le moins de mots qu'il lui faut**. Une phrase brève tient entière dans la mémoire. Brève ne veut pas dire pauvre : c'est souvent la fin d'un long travail.
:::

:::exemple titre="Gettysburg"
En 1863, Edward Everett parle deux heures. Lincoln parle ensuite deux minutes, 272 mots. Que s'écrivent-ils le lendemain ?

--- solution ---

272 ÷ 2 = 136 mots par minute. Un cours d'université, en anglais, tourne autour de 145 : Lincoln ne se presse pas. Son discours est soixante fois plus court que l'autre. Everett lui écrit qu'il serait heureux d'avoir approché l'idée centrale en deux heures aussi bien que lui en deux minutes.
:::

:::attention
Couper n'est pas cacher. Si tu enlèves une limite importante, tu as raccourci la phrase et menti un peu.
:::

:::point id=P1 type=nombre reponse="130"
Un discours fictif de 390 mots dure 3 minutes. Combien de mots par minute ?
:::

## Faire sonner {#S3}

:::definition id=def-rythme titre="Le rythme"
Le **retour régulier** d'un son ou d'une longueur. La **rime** fait revenir un son. Le **contraste** met face à face deux moitiés bâties pareil, et opposées.
:::

:::exemple titre="Des proverbes qui riment"
En 2000, des chercheurs font juger des proverbes anglais. Certains riment. D'autres disent la même chose, sans la rime. Lesquels paraissent les plus justes ?

--- solution ---

Ceux qui riment. Mais l'avantage diminue quand on demande aux lecteurs de juger le sens et non la forme. L'oreille nous influence surtout quand nous ne le remarquons pas. Le remède est simple : redis la phrase avec des mots plats.
:::

:::python
```python
def mots(p):
    return p.count(" ") + 1

a = "la piscine est fermée"
b = "nous souhaitons vous informer que"
print(mots(a))
print(mots(b + " " + a))
```
```sortie
4
9
```
:::

:::attention
Une belle phrase ne prouve rien. Une phrase laide non plus.
:::

:::point id=P2 type=nombre unite="%" reponse="64"
Ta phrase passe de 25 mots à 9. Quelle part as-tu enlevée ?
:::

## Redire {#S4}

:::definition id=def-reprise titre="La reprise"
Commencer **plusieurs phrases par les mêmes mots**. Le début sert d'appui, et chaque phrase apporte une idée neuve. On l'appelle aussi **anaphore**.
:::

:::exemple titre="Le léopard"
Des lecteurs lisent que le léopard est l'animal terrestre le plus rapide. C'est faux : c'est le guépard, et beaucoup le savent. Que se passe-t-il quand ils relisent la phrase ?

--- solution ---

En moyenne, ils la croient un peu plus. Une étude de 2019 retrouve cet effet avec des phrases plausibles et avec des phrases qui ne le sont pas. L'effet est petit, et il ne transforme pas n'importe quoi en vérité. Mais il est gratuit, et ceux qui répètent le faux le savent.
:::

:::methode titre="Corriger une erreur sans la répéter"
1. Commence par la phrase vraie.
2. Cite l'erreur une seule fois, en disant que c'en est une.
3. Explique pourquoi.
4. Termine par la phrase vraie.
:::

:::attention
Avant de croire une nouvelle lue cinq fois, compte les sources. Cinq messages peuvent venir d'une seule personne.
:::

:::point id=P3 type=nombre unite="%" reponse="15"
Sur une échelle fictive, une phrase passe de 4 à 4,6 après une relecture. De combien de pour cent monte-t-elle ?
:::

## Un, deux, trois {#S5}

:::definition id=def-trois titre="Les trois temps"
Trois éléments à la suite, souvent **de plus en plus forts**. Deux font une ligne, le troisième montre la règle et la termine.
:::

:::propriete id=prop-moyenne titre="L'argument de trop"
Si l'on te juge sur la **moyenne** de tes arguments, en ajouter un qui vaut moins que cette moyenne la fait **baisser**.
:::

:::demonstration de=prop-moyenne
Tes $n$ arguments ont pour moyenne $m$ : leur somme est $n \times m$. Tu en ajoutes un de valeur $d$, avec $d < m$. La nouvelle somme, $n \times m + d$, est plus petite que $n \times m + m = (n + 1) \times m$. En divisant par $n + 1$, on obtient une moyenne plus petite que $m$.
:::

:::exemple titre="Trois charmes, quatre alarmes"
En 2014, deux chercheurs comptent combien d'arguments il faut dans un message de vente. Que trouvent-ils ?

--- solution ---

Trois font meilleure impression que deux, et aussi que quatre ou plus, quand le public sait qu'on veut le convaincre. Au quatrième, il se méfie. L'étude portait sur des messages de vente. Churchill, lui, avait dit quatre choses, et c'est le public qui en a gardé trois. Ne fais pas de ce nombre une loi.
:::

:::attention
Les figures se mélangent. « Je suis venu, j'ai vu, j'ai vaincu » est à la fois bref, rythmé et en trois temps.
:::

:::point id=P4 type=nombre reponse="14"
Tes trois arguments valent 17, 16 et 15 sur 20. Tu en ajoutes un qui vaut 8. Quelle est ta nouvelle moyenne ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Bien arrivé"
Mon père partait souvent pour son travail. Chaque fois, le soir, il envoyait à ma mère le même message : « Bien arrivé. » Deux mots, un point. Elle râlait : « Il pourrait faire un effort. » Il l'a fait pendant dix-neuf ans. Il est mort un mardi, chez nous, dans son lit. Une semaine après, ma mère a sorti son téléphone. Que cherchait-elle ?

--- solution ---

Elle a fait défiler. « Bien arrivé. » « Bien arrivé. » « Bien arrivé. » Il y en avait tant que son pouce s'est fatigué. « Je croyais qu'il ne disait rien », a-t-elle dit. Le jour de mon départ pour mes études, elle n'a pas pleuré. Elle a seulement demandé que je prévienne. Le soir, j'ai posé ma valise. J'ai écrit deux mots, et j'ai mis le point. Elle a répondu tout de suite. Elle avait écrit : « Merci, mon chéri. » Puis, une minute plus tard : « Lui aussi, je crois. »
:::

## Récapitulatif {#S7}

:::resume
Une phrase reste quand elle est brève, quand elle sonne, quand elle revient, ou quand elle tient en trois temps. Ces outils servent aussi le faux : la rime et la répétition rendent une phrase plus croyable sans la rendre plus vraie. Redis-la avec des mots plats, compte les sources, puis décide.
:::

:::references
- [churchill-sueur-1940] couvre : les quatre mots de 1940.
- [gettysburg-272-mots] couvre : les 272 mots de Lincoln.
- [gettysburg-everett-nps] couvre : les deux orateurs et la lettre d'Everett.
- [debit-wingrove-2017] couvre : le débit d'un cours.
- [rime-mcglone-2000] couvre : les proverbes qui riment.
- [verite-repetee-fazio-2019] couvre : la répétition et le léopard.
- [trois-shu-carlson-2014] couvre : les trois arguments.
- [king-reve-1963] couvre : la reprise du discours de 1963.
:::
