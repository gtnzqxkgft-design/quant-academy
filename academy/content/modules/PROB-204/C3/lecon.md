## Il manque 1 500 euros {#S1}

:::presentation
Un directeur veut supprimer un vendeur dans chacune de ses $120$ boutiques. Sa droite le dit, et son calcul est juste. Pourtant, il perdrait de l'argent. Il a comparé des boutiques de rues difficiles à des boutiques de rues tranquilles, sans le voir. Ce chapitre apprend à égaliser ce qui n'est pas égal, à repérer la variable qui manque, puis à dire dans quel sens la droite se trompe, et de combien.
:::

:::objectifs
- Lire un coefficient « à … égal » dans une régression à deux variables, et prévoir avec elle.
- Dire si une variable oubliée fausse une pente : il faut deux conditions.
- Trouver le sens de l'erreur, puis sa taille : $\beta_2\,\delta$.
- Lire deux variables presque identiques sans en tirer de fausse conclusion.
- Ne pas contrôler une conséquence de ce qu'on étudie.
:::

Les enseignes, boutiques, camionnettes et entreprises de ce chapitre sont des exemples fictifs.

Voici huit des $120$ boutiques de chaussures. Leurs chiffres sont arrondis pour que le mécanisme se voie. $x$ compte les vendeurs, $z$ les concurrents dans la même rue, $y$ est la marge de la semaine en €, avant salaires.

| $x$ | $z$ | $y$ |
|---|---|---|
| $2$ | $0$ | $14\,000$ |
| $2$ | $1$ | $11\,000$ |
| $2$ | $1$ | $11\,000$ |
| $2$ | $2$ | $8\,000$ |
| $4$ | $1$ | $15\,000$ |
| $4$ | $2$ | $12\,000$ |
| $4$ | $2$ | $12\,000$ |
| $4$ | $3$ | $9\,000$ |

:::exemple titre="Deux réponses avec les mêmes boutiques"
Combien rapporte un vendeur de plus ?

--- solution ---

1. **Toutes les boutiques.** Marges moyennes : $11\,000$ € avec $2$ vendeurs, $12\,000$ € avec $4$. Pente : $500$ € par vendeur.
2. **Un seul concurrent.** De $11\,000$ à $15\,000$ € : $2\,000$ € par vendeur.
3. **Deux concurrents.** De $8\,000$ à $12\,000$ € : encore $2\,000$ € par vendeur.
4. **D'où vient l'écart ?** Les boutiques à $4$ vendeurs ont en moyenne $2$ concurrents, les autres $1$. La première comparaison change deux choses à la fois.
:::

:::definition id=def-egal titre="Toutes choses égales par ailleurs"
Comparer des cas qui ont la même valeur de $z$, c'est mesurer l'effet de $x$ **à $z$ égal**.

L'expression « toutes choses égales par ailleurs » (en latin, *ceteris paribus*) ne vise que ce qu'on a vraiment égalisé.
:::

:::point id=P1 type=nombre reponse="3" unite="k€"
Coût d'entretien annuel moyen de tracteurs, en k€. Tracteurs de $100$ chevaux : $40$ à $3$ ans, $46$ à $5$ ans. Tracteurs de $200$ chevaux : $64$ à $3$ ans, $70$ à $5$ ans. À puissance égale, de combien ce coût monte-t-il par année d'âge ?
:::

## Une machine à égaliser {#S2}

Trier les boutiques par groupes marche avec une variable. Avec trois, les groupes deviennent minuscules : $4$ niveaux de concurrence, $5$ tailles et $6$ régions font déjà $120$ cases. La régression multiple égalise sans trier.

:::definition id=def-multiple titre="Régression multiple"
Le modèle à deux variables s'écrit
$$y = \beta_0 + \beta_1 x + \beta_2 z + \varepsilon.$$
Les **moindres carrés** donnent $\hat y = \hat\beta_0 + \hat\beta_1 x + \hat\beta_2 z$ : les trois nombres qui rendent la somme des carrés des résidus la plus petite.

$\hat\beta_1$ compare, en moyenne, deux cas où $x$ diffère de $1$ et où $z$ est **égal**. La variable $z$ s'appelle une **variable de contrôle**.
:::

Pour les huit boutiques, on trouve $\hat y = 10\,000 + 2\,000x - 3\,000z$. Le calcul demande que $z$ ne soit pas une fonction affine exacte de $x$ ; on verra à la fin ce qui arrive quand elle en est proche. L'erreur type garde le sens du chapitre précédent, mais $s$ divise par $n - 3$, car trois nombres ont été choisis sur les données.

:::exemple titre="Lire la ligne d'un tableur"
Les vendeurs sont en colonne B, les concurrents en colonne C, la marge en colonne D. On tape `DROITEREG(D2:D121 ; B2:C121 ; VRAI ; VRAI)`. Dans certains tableurs, la fonction s'appelle `LINEST`.

--- solution ---

1. La première ligne donne les coefficients, de la **dernière** colonne à la première, puis la constante : concurrents, vendeurs, constante.
2. La deuxième ligne donne leurs erreurs types, dans le même ordre.
3. Avec le fichier du chapitre : $-3\,076$ ; $2\,025$ ; $10\,077$, puis $261$ ; $175$ ; $641$.
4. Phrase exacte : « Dans ces $120$ boutiques, à nombre de concurrents égal, un vendeur de plus va avec $2\,025$ € de marge en plus par semaine, en moyenne. »
:::

:::attention
« À … égal » ne vise que les variables du modèle. Si les grosses équipes sont aussi dans les rues passantes, et si le passage n'est pas dans la régression, le coefficient des vendeurs contient encore un peu de l'effet du passage.
:::

:::exemple titre="Le même problème en travaux pratiques"
On mesure la résistance de fils de plus en plus longs. La salle chauffe pendant la séance, et la chaleur augmente aussi la résistance. Comment isoler l'effet de la longueur ?

--- solution ---

1. **Tenir constant** : garder la salle à la même température.
2. **Mesurer et contrôler** : noter la température et la mettre dans la régression.
3. **Tirer au sort** l'ordre des fils : la température ne suit plus la longueur, en moyenne.
4. Refaire dix fois la séance dans le même ordre ne corrige rien : c'est dix fois la même erreur.
:::

:::point id=P2 type=nombre reponse="34"
Une régression donne $\hat y = 25 + 4x - 3z$. Que prévoit-elle pour $x = 6$ et $z = 5$ ?
:::

## Des suspects et des alibis {#S3}

:::definition id=def-delta titre="Variable oubliée et δ"
Une **variable oubliée** (en anglais, *omitted variable*) est une variable $z$ qui n'est pas dans la régression.

On note $\delta$ (« delta ») la pente de $z$ sur $x$ : ce que $z$ gagne en moyenne quand $x$ augmente de $1$.

La régression **courte** ne contient que $x$. La régression **longue** contient $x$ et $z$.
:::

:::propriete id=prop-deux-conditions titre="Deux conditions pour fausser une pente"
Oublier $z$ fausse la pente de $x$ si les **deux** conditions sont réunies :

- $z$ agit sur $y$ : $\beta_2 \neq 0$ ;
- $z$ varie avec $x$ : $\delta \neq 0$.
:::

Dans l'enquête, un suspect doit avoir un mobile et avoir été présent. La pluie fait baisser la marge, mais elle tombe autant sur les petites équipes que sur les grosses : elle a un alibi. Elle ne déplace pas la pente en moyenne ; elle disperse les points et augmente l'erreur type. Le nombre de casiers suit le nombre de vendeurs, mais aucun client ne les voit : alibi aussi.

:::propriete id=prop-signe titre="Le sens de l'erreur"
La pente courte est **trop grande** quand $\beta_2$ et $\delta$ ont le même signe, **trop petite** quand leurs signes sont contraires.

| | $z$ monte avec $x$ ($\delta > 0$) | $z$ baisse quand $x$ monte ($\delta < 0$) |
|---|---|---|
| $z$ fait monter $y$ ($\beta_2 > 0$) | trop grande | trop petite |
| $z$ fait baisser $y$ ($\beta_2 < 0$) | trop petite | trop grande |
:::

:::exemple titre="Trois affaires classées"
Dans quel sens se trompe chaque pente courte ?

--- solution ---

1. **Pompiers et dégâts**, taille du feu oubliée. Un gros feu attire plus de pompiers et détruit plus : mêmes signes, pente trop grande. À feu de même taille, un pompier de plus ajoute moins de dégâts que la droite ne le dit, ou en retire.
2. **Traitement et guérison**, gravité oubliée. On traite surtout les cas graves, et la gravité baisse les chances : signes contraires, pente trop petite.
3. **Prix du café et clients**, distance à la gare oubliée. Loin de la gare, les prix sont bas et les clients rares : deux signes moins, pente trop grande.
:::

:::attention
« Trop petite » se lit sur l'axe des nombres. Pour des camionnettes, la pente du prix vaut $-90$ € par millier de kilomètres sans l'âge, et $-60$ € avec l'âge. Comme $-90 < -60$, la pente courte est trop petite : elle **exagère la baisse**. En cas de doute, dis-le ainsi, en mots.
:::

:::point id=P3 type=ensemble forme=numeros reponse="{1 ; 3}"
Une variable $z$ est oubliée. Dans lesquels de ces quatre cas la pente courte est-elle trop **grande** ?

1. $z$ fait monter $y$, et monte avec $x$.
2. $z$ fait baisser $y$, et monte avec $x$.
3. $z$ fait baisser $y$, et baisse quand $x$ monte.
4. $z$ fait monter $y$, et n'a aucun lien avec $x$.
:::

## La reconstitution {#S4}

:::propriete id=prop-biais titre="Biais de variable oubliée"
Si $y = \beta_0 + \beta_1 x + \beta_2 z + \varepsilon$, où $\varepsilon$ n'a pas de lien avec $x$, la régression de $y$ sur $x$ seul vise
$$\beta_1 + \beta_2\,\delta.$$
Le **biais** est $\beta_2\,\delta$. Avec les coefficients calculés sur un même fichier, l'égalité est exacte :
$$\text{pente courte} = \hat\beta_1 + \hat\beta_2\,\hat\delta.$$
:::

:::demonstration de=prop-biais
**Idée.** La pente d'une somme est la somme des pentes.

1. La pente de $y$ sur $x$ vaut $\dfrac{S_{xy}}{S_{xx}}$, avec $S_{xy} = \sum_i (x_i - \bar x)\,y_i$. C'est une somme en $y$ : si $y$ est fait de plusieurs morceaux, la pente est la somme des pentes de chaque morceau.
2. Morceau $\beta_0$ : une constante a une pente nulle.
3. Morceau $\beta_1 x$ : la pente de $x$ sur $x$ vaut $1$. Il reste $\beta_1$.
4. Morceau $\beta_2 z$ : par définition, la pente de $z$ sur $x$ est $\delta$. Il reste $\beta_2\,\delta$.
5. Morceau $\varepsilon$ : sa pente est nulle en moyenne si les erreurs n'ont pas de lien avec $x$.
:::

Vérification des unités : des € par concurrent, multipliés par des concurrents par vendeur, donnent des € par vendeur.

:::exemple titre="Les 1 500 € retrouvés"
Un vendeur rapporte $2\,000$ € à concurrence égale. Un concurrent retire $3\,000$ €. Les boutiques qui ont un vendeur de plus ont $0{,}5$ concurrent de plus.

--- solution ---

1. Biais : $-3\,000 \times 0{,}5 = -1\,500$ €.
2. Pente courte : $2\,000 - 1\,500 = 500$ €. C'est celle du directeur.
3. Si $\delta$ dépasse $\dfrac{2\,000}{3\,000} \approx 0{,}67$, la pente courte devient négative : l'oubli peut renverser un signe.
:::

:::exemple titre="L'enseigne rivale, l'erreur inverse"
Ses grosses équipes sont dans les rues calmes : $\delta = -0{,}4$. Un concurrent y retire $2\,500$ €. Sa pente courte est de $1\,600$ € par vendeur, et un vendeur coûte $800$ €. Doit-elle embaucher ?

--- solution ---

1. Biais : $-2\,500 \times (-0{,}4) = 1\,000$ €. La pente courte est trop grande.
2. À concurrence égale : $1\,600 - 1\,000 = 600$ €.
3. $600 < 800$ : non. La droite l'aurait poussée à embaucher à perte.
:::

:::attention
Plus de données ne corrigent pas un biais. Avec $12\,000$ boutiques et la même habitude de renfort, la pente courte vise toujours $500$ €, avec une erreur type dix fois plus petite environ. Une erreur précise a l'air sûre.
:::

La pente courte n'est pas fausse pour tout. Une compagnie aérienne (fictive) suit le marché avec un coefficient de $1{,}2$ à pétrole égal, perd $0{,}5$ % quand le pétrole prend $1$ %, et le pétrole prend $0{,}4$ % en moyenne quand le marché prend $1$ %. Sur le marché seul, la pente vaut $1{,}2 - 0{,}5 \times 0{,}4 = 1$. Qui couvre déjà le pétrole a besoin de $1{,}2$ ; qui ne couvre que le marché a besoin de $1$. Deux questions, deux pentes.

Une régression égalise ce qu'on a mesuré. Un **tirage au sort** des $x$ égalise aussi, en moyenne, ce qu'on n'a pas mesuré : $\delta$ devient nul en moyenne, quelle que soit la variable oubliée. C'est pourquoi une régression seule ne prouve pas une cause.

:::python
```python
def pente(x, y):
    mx = sum(x) / len(x)
    my = sum(y) / len(y)
    haut = 0
    bas = 0
    for i in range(len(x)):
        haut = haut + (x[i] - mx) * (y[i] - my)
        bas = bas + (x[i] - mx) ** 2
    return haut / bas

vendeurs = [2, 2, 2, 2, 4, 4, 4, 4]
# concurrents : renforts choisis, puis équipes réparties partout
choisi = [0, 1, 1, 2, 1, 2, 2, 3]
croise = [0, 1, 2, 3, 0, 1, 2, 3]
for rues in [choisi, croise]:
    marge = []
    for i in range(8):
        marge.append(10000 + 2000 * vendeurs[i] - 3000 * rues[i])
    # delta, puis la pente courte
    print(pente(vendeurs, rues), pente(vendeurs, marge))
```
```sortie
0.5 500.0
0.0 2000.0
```
:::

:::point id=P4 type=nombre reponse="4"
Dans la régression longue, $\beta_1 = 7$ et $\beta_2 = 12$. La pente de $z$ sur $x$ vaut $\delta = -0{,}25$. Quelle pente vise la régression courte ?
:::

## Deux jumelles {#S5}

:::definition id=def-jumelles titre="Colinéarité"
Deux variables explicatives sont presque **colinéaires** quand l'une se déduit presque de l'autre par une fonction affine. Si $r$ est leur corrélation, alors, à bruit et étalement égaux, l'erreur type de chaque coefficient est multipliée par
$$\dfrac{1}{\sqrt{1 - r^2}}$$
par rapport à deux variables sans corrélation.
:::

:::exemple titre="Surface et rayons"
Seule, la surface donne $+210$ € de marge pour $10$ m² de plus, erreur type $27$. On ajoute la longueur des rayons, dont la corrélation avec la surface vaut $0{,}99$ : $+260$ € pour la surface, $-50$ € pour $10$ m de rayons, erreurs types $190$. Les rayons font-ils perdre de l'argent ?

--- solution ---

1. Facteur : $\dfrac{1}{\sqrt{1 - 0{,}99^2}} \approx 7{,}1$, et $27 \times 7{,}1 \approx 190$.
2. Rayons : de $-50 - 380 = -430$ à $-50 + 380 = 330$ €. On ne connaît même pas le signe.
3. Pour une boutique qui s'agrandit de $10$ m² **et** de $10$ m de rayons, le modèle prévoit $260 - 50 = 210$ € : la somme garde son sens.
:::

Pourquoi le partage est-il si fragile ? Prends deux boutiques où surface et rayons valent $1$ et $1$, puis $2$ et $2$, pour des marges de $2$ et $4$. Tous les couples tels que $b_1 + b_2 = 2$ tombent juste : $1$ et $1$, $5$ et $-3$, $-2$ et $4$. Les données fixent la somme, pas le partage. Quand la ressemblance n'est pas totale, il existe un seul meilleur couple, mais un rien le déplace.

:::attention
« Aucun des deux n'est significatif » ne veut pas dire « aucun des deux ne compte ». Garde une seule des deux variables, ou parle de leur somme. La prévision reste bonne tant que les deux continuent de varier ensemble.
:::

:::point id=P5 type=nombre reponse="1.04" tolerance="0.01"
Deux variables explicatives ont une corrélation de $0{,}28$. À bruit égal, par combien l'erreur type est-elle multipliée ? Arrondis au centième.
:::

## Comme en entretien {#S6}

La bonne réponse commence souvent par une question : qui a décidé des $x$ ?

:::exemple titre="Contrôler une conséquence"
Les renforts sont tirés au sort. Un vendeur de plus sert $30$ clients de plus par semaine, à $50$ € de marge chacun, et fait gagner $500$ € sur les autres clients. On ajoute le nombre de clients à la régression : le coefficient des vendeurs tombe à $500$ €. Lequel guide l'embauche ?

--- solution ---

1. **Comment y penser.** Effet total d'un vendeur : $30 \times 50 + 500 = 2\,000$ €.
2. À nombre de clients égal, on lui retire les clients qu'il a amenés. Le nombre de clients est une **conséquence** des vendeurs.
3. La régression sans les clients guide l'embauche : $2\,000$ €.
4. **À dire.** « Je contrôle ce qui précède la décision, pas ce qu'elle produit. »
:::

:::exemple titre="Le R² qui monte"
On ajoute une colonne absurde. Le $R^2$ passe de $0{,}57$ à $0{,}58$. Est-elle utile ?

--- solution ---

1. **Comment y penser.** Avec un coefficient nul, on retrouve l'ancien modèle. Les moindres carrés font au moins aussi bien : $R^2$ ne descend pas quand on ajoute une colonne, sur les mêmes lignes.
2. **À dire.** « Un $R^2$ qui monte ne prouve rien. Je demande si la variable manquait, et si elle précède la décision. »
:::

:::resume
- Le coefficient de $x$ se lit « à $z$ égal », et « égal » ne vise que les variables du modèle.
- `DROITEREG` écrit la dernière colonne d'abord, la constante à la fin.
- Une variable oubliée fausse la pente si elle agit sur $y$ **et** varie avec $x$. Sinon, au pire, elle ajoute du bruit.
- Pente courte $= \beta_1 + \beta_2\,\delta$. Mêmes signes : trop grande. Signes contraires : trop petite.
- Plus de données réduisent l'erreur type, pas le biais.
- Deux variables jumelles : leur somme est connue, leur partage ne l'est pas.
- On contrôle ce qui précède la décision, pas ses conséquences.
- Une régression égalise ce qu'on a mesuré ; le tirage au sort égalise aussi, en moyenne, ce qu'on n'a pas mesuré.
:::

:::references
- [mit-15-060] couvre : la régression à plusieurs variables pour décider, au tableur ; en anglais.
- [openstax-business-statistics] couvre : la régression multiple et les variables presque colinéaires ; en anglais.
:::
