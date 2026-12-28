## Compter sous une courbe {#S1}

:::mission ref=K01 kp=MATH-104.C2:erreur retour=S5 titre="Deux factures pour la même cuisson"
Un four de céramiste a chauffé six heures. L'artisane compte $310$ kWh, son fournisseur d'électricité $370$. Mêmes relevés, aucune erreur de calcul, et pourtant soixante kilowattheures de dispute. Réponds à l'instinct, puis dis si tu en es sûr.
--- apres ---
L'écart vaut $\dfrac{6 \times (80 - 20)}{n}$ : une durée, une montée, un nombre de tranches. La forme de la courbe n'y entre pas. On peut donc promettre une précision **avant** de faire le calcul.
:::

:::predire ref=K02/1 kp=MATH-104.C2:accumuler confiance=oui titre="La première cuisson"
Un kilowatt pendant une heure, c'est un kilowattheure (kWh) : voilà ce que facture le fournisseur. Ce premier four ne connaît que deux réglages.
--- apres ---
Chaque réglage compte pour le temps qu'il **dure**. Puissance fois durée, réglage par réglage, puis on additionne : tout le chapitre répète ce geste.
:::

:::carte ref=K03 kp=MATH-104.C2:accumuler figure=deux-reglages titre="Un rectangle, c'est de l'énergie"
Dessine la puissance en hauteur et le temps en largeur : chaque réglage devient un rectangle, et son **aire** est l'énergie consommée. Une aire n'est donc pas forcément une surface de papier. Son unité est celle de la hauteur, multipliée par celle de la largeur.
:::

:::predire ref=K04 kp=MATH-104.C2:encadrer confiance=oui titre="Ce qui se passe entre deux relevés"
Retour au four de la mission. Sa puissance grimpe sans cesse : plus un seul palier à multiplier.
--- apres ---
On ne connaît pas le nombre, mais on tient deux **bornes** sûres. Elles ne demandent qu'une chose : que la puissance ne redescende pas.
:::

:::exemple ref=K05 kp=MATH-104.C2:encadrer pourquoi_apres=2 figure=deux-compteurs titre="Les deux comptes, avec trois tranches"
Pour aller vite, on ne garde qu'un relevé toutes les $2$ h : $20$, $50$, $70$ et $80$ kW.
--- etape but="Compter comme l'artisane" ---
Chaque tranche prend son relevé de **début** : $2 \times (20 + 50 + 70) = 280$ kWh.
--- etape but="Compter comme le fournisseur" ---
Chaque tranche prend son relevé de **fin** : $2 \times (50 + 70 + 80) = 400$ kWh.
--- etape but="Conclure" ---
La puissance monte : le premier compte est trop petit, le second trop grand. L'énergie réelle est entre $280$ et $400$ kWh.
:::

:::carte ref=K06/1 kp=MATH-104.C2:encadrer lire=def-sommes titre="Leurs noms : somme à gauche, somme à droite"
Coupe la durée en $n$ tranches de même largeur. La **somme à gauche** $G_n$ donne à chaque tranche la hauteur de son bord gauche ; la **somme à droite** $D_n$, celle de son bord droit. Dans les deux cas : largeur fois hauteur, puis on additionne. Ce sont les **sommes de Riemann**.
:::

:::estompe ref=K07 kp=MATH-104.C2:encadrer montrer=1 parties=b,c titre="L'émail, toutes les demi-heures"
Même méthode, tranches plus étroites. La puissance ne baisse à aucun moment.
--- etape but="Trouver la largeur, dans la bonne unité" ---
Une demi-heure, c'est $0{,}5$ h. La puissance est en kW et l'on veut des kWh : la largeur doit être en heures.
--- etape but="Somme à gauche" ---
$0{,}5 \times (40 + 52 + 58) = 75$ kWh.
--- etape but="Somme à droite" ---
$0{,}5 \times (52 + 58 + 66) = 88$ kWh.
:::

:::piege ref=K08 kp=MATH-104.C2:encadrer confiance=oui titre="Le four refroidit"
--- apres ---
Gauche et droite ne veulent pas dire petit et grand. Si la fonction **monte**, $G_n$ est la borne du bas. Si elle **descend**, $G_n$ est la borne du haut. Regarde le sens avant de conclure.
:::

:::recap refs=P1,K02/2,K06/2 titre="Sans regarder"
:::

## Deux bords, un écart {#S2}

:::predire ref=K09 kp=MATH-104.C2:erreur confiance=oui titre="Deux fois plus de relevés"
L'artisane et son fournisseur veulent se mettre d'accord. Leur première idée : relever la puissance plus souvent.
--- apres ---
Personne n'a vu les nouveaux relevés, et pourtant l'écart est certain. Comment est-ce possible ? La réponse tient dans une soustraction.
:::

:::estompe ref=K10 kp=MATH-104.C2:erreur montrer=0 figure=colonne-des-ecarts titre="Où passent les relevés du milieu : la preuve"
**L'idée** : soustraire les deux comptes et regarder qui survit. Sur le dessin, les écarts glissent dans une seule colonne.
--- etape but="Soustraire avec trois tranches" ---
$(b + c + d) - (a + b + c) = d - a$. Les relevés du milieu sont dans les deux comptes : ils s'annulent.
--- etape but="Passer à un nombre quelconque de tranches" ---
Rien ne change : il reste le dernier relevé, moins le premier. C'est la hauteur de la colonne.
--- etape but="Multiplier par la largeur" ---
Une tranche mesure $\dfrac{T}{n}$. L'écart vaut donc largeur fois montée totale : l'aire de la colonne.
:::

:::carte ref=K11/1 kp=MATH-104.C2:erreur lire=prop-ecart titre="L'écart se calcule d'avance"
Si $f$ est **croissante** sur $[a \, ; b]$, l'aire est entre $G_n$ et $D_n$, et
$$D_n - G_n = \dfrac{(b - a)\,(f(b) - f(a))}{n}.$$
En mots : durée fois montée, divisé par le nombre de tranches. Si $f$ est décroissante, $G_n$ et $D_n$ échangent leurs rôles.
:::

:::piege ref=K12 kp=MATH-104.C2:erreur confiance=oui titre="D'accord, et faux ensemble"
--- apres ---
L'écart ne garantit rien si la fonction monte **puis** redescend : les deux comptes peuvent tomber d'accord loin de la vérité. Avant d'employer la formule, vérifie que la fonction va dans un seul sens.
:::

:::carte ref=K13/1 kp=MATH-104.C2:erreur titre="La parade : couper au sommet"
Coupe la durée là où la fonction change de sens. Sur la montée, $G_n$ est la borne du bas ; sur la descente, c'est $D_n$. Chaque morceau a de nouveau son écart garanti, largeur fois variation, et les deux écarts s'**ajoutent**.
:::

:::manipuler modele=pas_a_pas a=0.25 dt=2 dt_min=0.1 dt_max=2 dt_pas=0.1 t_max=16 masquer=ecart ref=K14 kp=MATH-104.C2:erreur titre="Sous l'eau, pas de GPS"
Un drone sous-marin ne reçoit rien des satellites : il compte lui-même son trajet, avec sa **dernière** vitesse lue. Resserre le pas `dt` et compare le trajet calculé au trajet exact.
--- apres ---
Deux fois plus de relevés, deux fois moins d'erreur. Mais ici l'erreur va toujours dans le même sens : elle s'accumule. Un vrai drone peut remonter de temps en temps pour corriger sa position.
:::

:::recap refs=P2,K11/2 titre="Sans regarder"
:::

## De plus en plus fin {#S3}

:::predire ref=K15 kp=MATH-104.C2:definition titre="Une courbe qui ne cache rien"
Pour départager les deux camps, un technicien choisit une courbe dont on connaît chaque hauteur : plus besoin de relevés. Commence avec trois tranches.
--- apres ---
Entre $5$ et $14$ : c'est vague. Le triangle de mêmes extrémités ferait $13{,}5$, et la courbe passe dessous. Il faut serrer l'étau.
:::

:::python kp=MATH-104.C2:definition titre="Le programme du technicien"
```python
for n in [1, 3]:
    largeur = 3 / n
    somme = 0
    for k in range(n):
        x = k * largeur
        aire = largeur * x**2
        somme = somme + aire
    print(n, somme)
```
```sortie
1 0.0
3 5.0
```
--- apres ---
C'est la somme à **gauche** : elle arrive par le bas. Relancé avec $30$ tranches, le programme trouve $8{,}555$ ; avec $300$, $8{,}955$ ; avec $3\,000$, $8{,}996$. Tu vois où elle va ?
:::

:::manipuler modele=limite u="9*(n+1)*(2*n+1)/(2*n^2)" limite=9 epsilon=2 epsilon_crans=0.5,1,2 rang=1 rang_min=1 rang_max=40 rang_pas=1 n_max=60 y_min=6 y_max=18 sans=formule ref=K16 kp=MATH-104.C2:definition titre="L'étau se referme par le haut"
Voici la somme à **droite** de $x^2$ sur $[0 \, ; 3]$, tranche après tranche. Règle la bande sur $1$, puis avance le rang jusqu'à ce que plus aucun point n'en sorte.
--- apres ---
Une bande plus étroite, plus de tranches. Mais il y en a toujours un nombre qui suffit : les deux sommes se rejoignent sur un seul nombre.
:::

:::carte ref=K17 kp=MATH-104.C2:definition lire=def-integrale titre="Le nom de ce nombre : l'intégrale"
Le nombre où $G_n$ et $D_n$ se rejoignent est l'**intégrale** de $f$ entre $a$ et $b$, notée
$$\int_a^b f(x)\,\mathrm{d}x.$$
Le signe $\int$ est un S étiré, comme « somme ». Pour une fonction continue, ce nombre existe toujours : on l'**admet**. Quand $f$ est positive, c'est l'aire sous la courbe.
:::

:::piege ref=K18 kp=MATH-104.C2:definition confiance=oui titre="Des rectangles qui disparaissent"
--- apres ---
« Zéro fois l'infini » ne veut rien dire tout seul. On additionne d'abord, on passe à la limite **ensuite**. C'est tout le plan du calcul qui vient.
:::

:::carte ref=K19 kp=MATH-104.C2:definition titre="À toi : le plan de bataille"
Un nombre tout rond, $9$, sort d'une forêt de rectangles. Hasard, ou certitude ? Pour le prouver, il faut les bons gestes, dans le bon ordre.
:::

:::estompe ref=K20 kp=MATH-104.C2:definition montrer=0 titre="D'où sort le neuf : la preuve"
**L'idée** : écrire toute la somme avec la seule lettre $n$. On te donne $1^2 + 2^2 + \dots + n^2 = \dfrac{n(n+1)(2n+1)}{6}$. Pour $n = 3$ : $\dfrac{3 \times 4 \times 7}{6} = 14 = 1 + 4 + 9$.
--- etape but="Mesurer le rectangle numéro k" ---
Sa largeur est $\dfrac{3}{n}$, son bord droit est en $\dfrac{3k}{n}$, sa hauteur vaut $\left(\dfrac{3k}{n}\right)^2 = \dfrac{9k^2}{n^2}$.
--- etape but="Additionner" ---
$D_n = \dfrac{27}{n^3} \times \dfrac{n(n+1)(2n+1)}{6} = \dfrac{9(n+1)(2n+1)}{2n^2}$.
--- etape but="Passer à la limite, des deux côtés" ---
$D_n$ tend vers $9$. L'écart $D_n - G_n = \dfrac{27}{n}$ tend vers $0$ : $G_n$ tend aussi vers $9$. L'aire, coincée entre les deux, vaut exactement $9$.
:::

:::carte ref=K21/1 kp=MATH-104.C2:definition lire=prop-carre figure=un-tiers titre="Toujours un tiers"
Remplace $3$ par un nombre $b > 0$. La même preuve donne
$$\int_0^b x^2\,\mathrm{d}x = \dfrac{b^3}{3}.$$
Le rectangle qui enferme la courbe a pour côtés $b$ et $b^2$. La courbe en laisse toujours **un tiers** au-dessous, deux tiers au-dessus. Personne ne l'a deviné : cela sort du calcul.
:::

:::pont ref=K22 kp=MATH-104.C2:definition domaine=info titre="Une machine qui additionne"
Un ordinateur cherche rarement une formule : le plus souvent, il additionne des tranches, très vite. Reste à savoir combien.
--- apres ---
Trois secondes pour six décimales, c'est peu. Pour neuf décimales, il faudrait trois quarts d'heure. Il existe un raccourci qui donne $9$ en une ligne, sans une seule tranche : le prochain chapitre dira pourquoi il marche.
:::

:::recap refs=P3,K21/2,K13/2 titre="Sans regarder"
:::

## Sous l'axe, et les règles {#S4}

:::pont ref=K23 kp=MATH-104.C2:signe domaine=physique titre="Le wagonnet qui revient"
Changement de décor. Une montée, un wagonnet lancé, personne pour le pousser. Dessine la courbe de sa **vitesse** avant de répondre.
--- apres ---
À cet instant, la surface au-dessus de l'axe et la surface au-dessous se compensent. Il faut donc compter la seconde **en moins**.
:::

:::manipuler modele=acceleration v0=4 a=-1 t=0 t_min=0 t_max=10 t_pas=1 masquer=x ref=K24/1 kp=MATH-104.C2:signe titre="L'aire change de camp"
Le même wagonnet, un peu plus tard. Lance le temps jusqu'à $9$ s et compare les deux aires entre la vitesse et l'axe.
--- apres ---
L'aire du dessus fait avancer, celle du dessous ramène en arrière. La position est le **bilan** des deux.
:::

:::carte ref=K25 kp=MATH-104.C2:signe lire=def-signee figure=dessous-dessus titre="Aire signée, aire totale"
Là où $f$ est négative, les rectangles ont une hauteur négative : l'intégrale les compte **en moins**. Elle donne l'**aire signée**, ce qui est au-dessus de l'axe moins ce qui est au-dessous. L'**aire totale** compte tout en positif. L'une dit où tu arrives, l'autre ce que tu as parcouru.
:::

:::piege ref=K26 kp=MATH-104.C2:signe confiance=oui titre="Un bilan nul"
--- apres ---
Une intégrale nulle ne veut pas dire qu'il ne s'est rien passé. Au bout de $8$ s, le wagonnet est revenu au départ, mais il a roulé $16$ m.
:::

:::pont ref=K27 kp=MATH-104.C2:signe domaine=finance titre="Ce que coûte un découvert"
Une banque facture un découvert au montant **et** à la durée. Elle multiplie, palier par palier, puis elle additionne : c'est une aire, en euros × jours.
--- apres ---
Les jours où le compte était positif n'effacent rien : la banque lit l'aire **sous** l'axe, pas le bilan. Des frais peuvent s'ajouter, selon le contrat.
:::

:::predire ref=K28/1 kp=MATH-104.C2:regles titre="Le morceau manquant"
On ne sait rien de $f$, sinon deux bilans qui partent du même endroit. Cela suffit.
--- apres ---
On met les morceaux bout à bout, puis on enlève celui qu'on connaît. Un morceau peut être négatif alors que le total est positif.
:::

:::carte ref=K29 kp=MATH-104.C2:regles lire=prop-regles titre="Trois règles pour ne plus recalculer"
- **Chasles** : $\int_a^b f + \int_b^c f = \int_a^c f$.
- **Linéarité** : $\int_a^b (kf + g) = k\int_a^b f + \int_a^b g$.
- **Bornes retournées**, par convention : $\int_b^a f = -\int_a^b f$.

Les deux premières se voient sur les rectangles : on les range bout à bout, on multiplie toutes les hauteurs par $k$, on les empile.
:::

:::piege ref=K30 kp=MATH-104.C2:regles confiance=oui titre="Quatre lignes, une faute"
--- apres ---
On sépare une **somme**. Un produit, non : la hauteur $x \times x$ d'une tranche ne se fabrique pas avec deux aires déjà additionnées.
:::

:::predire ref=K31/1 kp=MATH-104.C2:comparer titre="Presque rien, et pourtant"
Ni formule, ni relevés : on sait seulement entre quelles hauteurs la courbe reste.
--- apres ---
Un rectangle qui tient dessous, un rectangle qui recouvre tout. Quand un calcul te paraît louche, ces deux-là te disent en dix secondes s'il est possible.
:::

:::estompe ref=K32 kp=MATH-104.C2:comparer montrer=0 figure=entre-deux titre="Dessous, dessus : la preuve"
**L'idée** : comparer tranche par tranche, puis passer à la limite. On suppose $a < b$ et $m \leq f(x) \leq M$ sur $[a \, ; b]$.
--- etape but="Comparer les sommes" ---
Chaque hauteur de $G_n$ est entre $m$ et $M$, et les $n$ tranches couvrent toute la largeur $b - a$ : $m(b - a) \leq G_n \leq M(b - a)$.
--- etape but="Passer à la limite" ---
$G_n$ tend vers l'intégrale, les deux bouts ne bougent pas : l'ordre large est conservé.
--- etape but="Conclure" ---
$m(b - a) \leq \int_a^b f(x)\,\mathrm{d}x \leq M(b - a)$ : c'est l'**inégalité de la moyenne**. Avec $m = 0$, elle dit qu'une fonction positive a une intégrale positive.
:::

:::recap refs=P4,K28/2,K31/2 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K33 kp=MATH-104.C2:erreur titre="À toi : couper la dispute en deux"
Deux comptes, et il faut n'en annoncer qu'un. Et si le bon choix n'était dans aucun des deux camps ?
:::

:::carte ref=K34 kp=MATH-104.C2:signe titre="À toi : un monstre qui disparaît"
La formule fait peur, et c'est voulu. Avant de la toucher, regarde les bornes.
:::

:::carte ref=K35 kp=MATH-104.C2:definition titre="À toi : une limite déguisée"
En haut, de plus en plus de termes. En bas, un cube. Cherche où se cachent les rectangles.
:::

:::carte ref=K36 kp=MATH-104.C2:regles titre="À toi : deux aires, un seul dessin"
La seconde te résiste ? Ne la calcule pas. Dessine un carré de côté $1$ et les deux courbes dedans.
:::

:::carte ref=K37 kp=MATH-104.C2:comparer titre="À toi : la somme contre l'aire"
D'un côté, cent fractions à additionner. De l'autre, une aire sous une courbe. Tu n'as à calculer ni l'une, ni l'autre.
:::
