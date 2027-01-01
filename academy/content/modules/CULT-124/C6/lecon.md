## Rendez-vous en l'an 2000 {#S1}

:::presentation
En 1958, l'ONU annonce 6,28 milliards d'humains pour l'an 2000. Il y en aura 6,06. Comment peut-on viser aussi juste à quarante-deux ans, et pourquoi deux équipes sérieuses ne sont-elles pas d'accord sur 2100 ? Ce chapitre apprend à lire une projection : son « si », sa fourchette, et la façon dont elle se corrige. Il ne dit pas s'il faut être plus ou moins nombreux.
:::

:::objectifs
- Mesurer l'erreur d'une prévision, et la juger.
- Retrouver l'hypothèse derrière un nombre.
- Lire et comparer deux fourchettes.
- Reconnaître une correction honnête.
:::

## L'erreur d'une prévision {#S2}

:::definition id=def-erreur titre="L'erreur d'une prévision"
L'écart entre **le nombre prévu** et **le nombre réel**, divisé par **le nombre réel**. On la juge avec deux autres choses : **à combien d'années** on visait, et **avec quelle méthode**.
:::

:::exemple titre="Le tir de 1958"
L'ONU prévoyait 6,28 milliards d'habitants pour l'an 2000. L'estimation faite en 1998 est de 6,06. Est-ce une bonne prévision ?

--- solution ---

L'écart est de 0,22 milliard, soit 220 millions de personnes. En part : 0,22 ÷ 6,06 = 3,6 %. C'est peu pour quarante-deux ans. Deux raisons : beaucoup des habitants de l'an 2000 étaient déjà nés, et les erreurs faites sur chaque pays se compensent en partie. Pour un seul pays, l'erreur est souvent bien plus grande. Il faut aussi le dire : les anciennes projections pour l'an 2000 étaient toutes trop hautes.
:::

:::attention
Des erreurs qui vont toutes dans le même sens ne se compensent pas. Elles montrent une idée fausse partagée.
:::

:::point id=P1 type=nombre unite="%" reponse="8"
Une ville fictive attendait 540 milliers d'habitants. Elle en a 500 milliers. Quelle est l'erreur, en pour cent de la population réelle ?
:::

## Une projection dit « si » {#S3}

:::definition id=def-projection titre="Une projection"
Un **calcul qui commence par « si »** : si les femmes ont tant d'enfants, si l'on vit jusqu'à tel âge, si tant de gens arrivent et partent. Elle ne promet rien. Elle montre **où mènent les hypothèses**.
:::

:::exemple titre="Deux dixièmes d'enfant"
En 2021, l'Insee projette 68,1 millions d'habitants en France pour 2070, avec 1,8 enfant par femme. Que se passe-t-il si l'on change ce seul nombre ?

--- solution ---

Avec 2,0 enfants, 4,1 millions de plus. Avec 1,6, 4 millions de moins. Une différence que l'on ne verrait pas dans une cour d'école déplace donc huit millions de personnes d'un bout à l'autre. Les autres hypothèses, l'espérance de vie et les arrivées, comptent aussi.
:::

:::propriete id=prop-gen titre="Une différence se multiplie"
Si chaque génération est multipliée par $m$, alors après $k$ générations, la taille d'une génération est multipliée par $m^k$.
:::

:::demonstration de=prop-gen
La première génération compte $a$ personnes. La deuxième en compte $a \times m$, la troisième $a \times m \times m$. À chaque étape, on multiplie encore par $m$. Après $k$ étapes, on a donc $a \times m^k$. Avec $m = 1{,}1$, trois générations donnent environ 1,33 : un tiers de plus. Avec $m = 0{,}9$, elles donnent environ 0,73 : plus d'un quart de moins.
:::

:::python
```python
def projeter(n, t, p):
    for i in range(t):
        n = n * (1 + p / 100)
    return n

print(round(projeter(100, 50, 1)))
print(round(projeter(100, 50, 0.5)))
print(round(projeter(100, 50, -0.5)))
```
```sortie
164
128
78
```
:::

:::attention
Le « si » se perd souvent entre le rapport et le journal. Va le rechercher.
:::

:::point id=P2 type=nombre unite="millions" reponse="7.5"
Dans une projection fictive, deux dixièmes d'enfant de plus ajoutent 3 millions d'habitants. Si l'effet reste proportionnel, combien de millions pour cinq dixièmes ?
:::

## Entre tant et tant {#S4}

:::definition id=def-fourchette titre="La fourchette"
Un **intervalle** où l'on s'attend à trouver le vrai nombre. Elle **s'élargit** quand on regarde **plus loin**.
:::

:::exemple titre="Deux équipes pour 2100"
L'ONU, en 2024, voit un sommet d'environ 10,3 milliards au milieu des années 2080, puis 10,2 en 2100. Une équipe, en 2020, voyait un sommet de 9,7 milliards en 2064, puis 8,8 en 2100. Laquelle croire ?

--- solution ---

Aucune les yeux fermés. L'équipe de 2020 pense que l'école des filles et l'accès à la contraception feront baisser les naissances plus vite. Des démographes ont critiqué ses données et ses hypothèses. Mais elle donne une fourchette, de 6,8 à 11,8 milliards, et le nombre de l'ONU est dedans. Le désaccord porte sur une hypothèse que l'on peut surveiller : le nombre d'enfants par femme.
:::

:::attention
Deux nombres différents peuvent être d'accord, si leurs fourchettes se recouvrent.
:::

:::point id=P3 type=nombre unite="millions" reponse="6"
Une projection fictive donne entre 54 et 66 millions d'habitants. On l'écrit « le milieu, plus ou moins tant ». Combien de millions de chaque côté ?
:::

## Une prévision se corrige {#S5}

:::definition id=def-revision titre="La révision"
On **compare** la prévision à ce qui est arrivé, on **change l'hypothèse** si l'écart grandit, et on **montre l'ancien nombre** à côté du nouveau.
:::

:::exemple titre="De 68,1 à 65,9 millions"
Pour la France de 2070, l'Insee annonçait 68,1 millions d'habitants en 2021, et 65,9 en 2026. S'était-il trompé ?

--- solution ---

Il a mis son calcul à jour : 2,2 millions de moins, soit 3,2 %. Entre-temps, les naissances ont été plus basses que dans l'hypothèse de 2021 : 1,56 enfant par femme en 2025, et non 1,8. Selon les hypothèses, la nouvelle projection va de 61 à 71 millions. L'ancien nombre est encore dedans.
:::

:::methode titre="Décider avec une fourchette"
1. Écris ce que tu ferais au bord bas.
2. Écris ce que tu ferais au bord haut.
3. Cherche ce qui est bon dans les deux cas, et commence par là.
4. Note la date où tu recompteras.
:::

:::attention
Une prévision qui n'a pas bougé depuis vingt ans n'est pas solide. Personne ne l'a relue.
:::

:::point id=P4 type=nombre unite="milliers" reponse="490"
Une ville fictive a 400 milliers d'habitants, et on la projette sur 20 ans. Les 5 premières années, elle gagne 6 milliers par an. Puis on corrige : 4 milliers par an. Combien de milliers à la fin ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La boîte à biscuits"
En 1999, notre maîtresse nous avait fait écrire une lettre à nous-mêmes, à ouvrir vingt ans plus tard. Elle avait tout mis dans une boîte à biscuits. En 2019, elle nous a retrouvés, un par un. Nous étions dix-neuf dans son salon. On a beaucoup ri : il y avait des voitures volantes dans presque toutes les lettres. Qui n'a pas ri ?

--- solution ---

Malik. Il avait lu la sienne tout seul, près de la fenêtre. La maîtresse lui a demandé s'il voulait la partager. Il l'a tendue, et elle a lu : « J'espère que maman ira mieux. » On ne savait plus où regarder. À l'époque, on savait seulement qu'il mangeait souvent à la cantine du soir. « Alors ? » a dit la maîtresse, tout bas. Malik a montré la rue. Une petite voiture rouge était garée en double file, et une dame cherchait quelque chose dans son sac. « Elle est venue me déposer », a-t-il dit. « Elle conduit très mal. » La maîtresse a ouvert la fenêtre, et elle lui a crié de monter prendre un café.
:::

## Récapitulatif {#S7}

:::resume
Une projection est un calcul qui commence par « si ». On la juge sur sa distance, sa méthode et ses hypothèses. Une fourchette dit jusqu'où l'on ne serait pas surpris, et elle s'élargit avec le temps. Une bonne prévision se corrige, et montre ses ratures. Décide ce qui tient aux deux bords.
:::

:::references
- [nrc-six-milliards] couvre : la prévision de 1958 et l'erreur pour l'an 2000.
- [wpp-2024] couvre : les projections de l'ONU pour 2100.
- [insee-projections-2021] couvre : les hypothèses pour la France de 2070.
- [insee-projections-2026] couvre : la projection corrigée.
- [insee-bilan-2025] couvre : 1,56 enfant par femme en 2025.
- [vollset-2020] couvre : la projection de l'autre équipe.
:::
