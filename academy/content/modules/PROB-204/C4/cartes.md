## Zéro ou un {#S1}

:::mission ref=K01 kp=PROB-204.C4:double-difference retour=S5 titre="« Ça marche, on étend à tout le réseau »"
Odile dirige un réseau de bowlings. Le mardi, on y entend la climatisation. Elle a baissé la partie d'un euro dans seize salles, et vient de t'écrire huit mots et onze points d'exclamation. Prends ton pari avant sa réunion.
--- apres ---
Les pistes se sont remplies, la caisse s'est vidée. Sur les $120$ parties gagnées, $80$ seraient venues toutes seules. Pour le voir, il fallait quatre cases, et compter en pour cent.
:::

:::predire ref=K02 kp=PROB-204.C4:indicatrice confiance=oui figure=deux-colonnes titre="Une droite pour deux tas de points"
Avant le tarif, plus simple. Odile rénove : néons, sono, chaussures qui ne collent plus. Nino, le stagiaire, cherche ce que cela rapporte en parties. Son $x$ n'est pas un nombre : c'est « oui » ou « non ».
--- apres ---
Une variable qui vaut $1$ pour « oui » et $0$ pour « non » s'appelle une **indicatrice** (*dummy*). La régression n'a rien remarqué : pour elle, c'est un $x$ comme un autre.
:::

:::carte ref=K03 kp=PROB-204.C4:indicatrice lire=def-indicatrice titre="Le coefficient est un écart"
$\hat y = \hat\beta_0 + \hat\beta_1 D$. Quand $D = 0$, il reste $\hat\beta_0$ : la moyenne du groupe à $0$. Quand $D = 1$, on lit $\hat\beta_0 + \hat\beta_1$ : la moyenne du groupe à $1$. Donc $\hat\beta_1$ est l'**écart entre les deux moyennes**.
:::

:::exemple ref=K04 kp=PROB-204.C4:indicatrice figure=deux-moyennes pourquoi_apres=1 titre="Pourquoi les moyennes, et rien d'autre"
La droite des moindres carrés cherche la plus petite somme de carrés. Avec $0$ et $1$, sa recherche tient en trois lignes.
--- etape but="Couper la somme en deux" ---
Les salles à $D = 0$ ont toutes la même prévision, $\hat\beta_0$. Les salles à $D = 1$ aussi : $\hat\beta_0 + \hat\beta_1$. Deux paquets, deux hauteurs à choisir.
--- etape but="Régler chaque paquet" ---
La hauteur qui rend la somme des carrés la plus petite est la **moyenne** du paquet : $\hat\beta_0 = 220$, et $\hat\beta_0 + \hat\beta_1 = 280$.
--- etape but="Soustraire" ---
$\hat\beta_1 = 280 - 220 = 60$ parties de plus dans une salle rénovée, en moyenne.
:::

:::piege ref=K05 kp=PROB-204.C4:indicatrice confiance=oui titre="« Un et deux, c'est plus poli »"
Nino n'aime pas les zéros : « ça vexe les salles ». Il relance la même régression avec ses propres codes.
--- apres ---
La pente a survécu, la constante non. Avec $0$ et $1$, **les deux** coefficients parlent : une moyenne, puis un écart. Voilà pourquoi on choisit ces codes.
:::

:::pont ref=K06 kp=PROB-204.C4:indicatrice domaine=physique titre="Le compresseur qu'on n'a pas le droit d'arrêter"
Un ingénieur veut savoir ce que consomme un compresseur. L'arrêter pour mesurer ? Interdit. Mais il s'arrête tout seul, plusieurs fois par heure : une indicatrice fait le travail.
--- apres ---
La moyenne d'une colonne de $0$ et de $1$ est une **proportion**. Un tableur la donne en une fonction.
:::

:::predire ref=K07 kp=PROB-204.C4:reference confiance=oui titre="Zéro, un, deux"
Rita, qui tient le bar du siège, pose la question qui fâche : « Et mes bowlings tout neufs, tu les ranges où ? » Nino a une idée en trois secondes.
--- apres ---
Trois hauteurs à régler, et seulement deux boutons. Il en manque un : une **seconde indicatrice**.
:::

:::carte ref=K08 kp=PROB-204.C4:reference lire=def-reference figure=trois-marches titre="Un groupe sert de zéro"
Trois groupes, **deux** indicatrices. Le groupe qui n'en a pas est la **référence** : sa moyenne est la constante. Chaque coefficient dit « combien de plus, ou de moins, **que la référence** ». Pour comparer deux autres groupes, on soustrait.
:::

:::estompe ref=K09 kp=PROB-204.C4:reference montrer=1 parties=b,c titre="Le même réseau, vu d'en haut"
Le directeur du bowling neuf refuse d'être comparé à « standard ». Il veut être le zéro. Refais le modèle pour lui.
--- etape but="La constante" ---
Un bowling neuf a $S = 0$ et $R = 0$. Il ne reste que $\hat\beta_0$ : c'est sa moyenne, $315$.
--- etape but="Le coefficient de S" ---
$220 - 315 = -95$.
--- etape but="Le coefficient de R" ---
$280 - 315 = -35$.
--- apres ---
Mêmes salles, mêmes prévisions, autres coefficients. Devant une indicatrice, pose d'abord la question : **par rapport à qui ?**
:::

:::piege ref=K10 kp=PROB-204.C4:reference confiance=oui titre="Une colonne chacun, pour être juste"
Nino trouve injuste qu'un groupe n'ait pas sa colonne. Il ajoute la troisième, garde la constante, et ferme l'avertissement du logiciel sans le lire.
--- apres ---
On l'appelle le **piège des indicatrices** (*dummy variable trap*). Certains logiciels refusent, d'autres retirent une colonne à ta place. Dans ce cas, cherche laquelle : c'est ta référence.
:::

:::recap refs=K03,P1 kp=PROB-204.C4:indicatrice titre="Sans regarder"
:::

## Quatre moyennes, un effet {#S2}

:::predire ref=K11 kp=PROB-204.C4:double-difference confiance=oui titre="Copie n° 1 : quatre cases"
Retour au mardi d'Odile. Trois personnes ont eu ce tableau avant toi, et en ont tiré trois nombres différents. Trouve le tien.
--- apres ---
On appelle ce nombre l'**effet propre** : ce que la mesure ajoute à ce qui serait arrivé sans elle.
:::

:::classer ref=K12 kp=PROB-204.C4:double-difference titre="Trois lecteurs, trois nombres"
Voici leurs calculs. Personne n'a fait de faute de soustraction, et pourtant deux de ces nombres contiennent un passager clandestin.
:::

:::carte ref=K13 kp=PROB-204.C4:double-difference lire=def-double-difference figure=quatre-points titre="La quatrième case"
Deux indicatrices et leur **produit** : $T{\times}A$ vaut $1$ dans une seule case, au tarif réduit **et** après. Son coefficient $\hat\beta_3$ dit ce que cette case a de plus que ce que les trois autres laissaient prévoir. C'est la **double différence** (*difference in differences*).
:::

:::estompe ref=K14 kp=PROB-204.C4:double-difference montrer=1 parties=b,c,d titre="Copie n° 2 : en coefficients"
Recopie le tableau d'Odile sous sa nouvelle forme. Quatre cases, quatre coefficients : rien ne se perd.
--- etape but="La case où tout s'annule" ---
$T = 0$ et $A = 0$ : une salle à $8$ €, avant. $\hat\beta_0 = 380$.
--- etape but="L'avance de départ" ---
$\hat\beta_1 = 400 - 380 = 20$.
--- etape but="La hausse générale" ---
$\hat\beta_2 = 456 - 380 = 76$.
--- etape but="Le mardi sans tarif" ---
$380 + 20 + 76 = 476$. Il en est venu $520$, d'où $\hat\beta_3 = 44$.
--- apres ---
Le logiciel donnera aussi l'erreur type de $\hat\beta_3$. Prudence : deux mardis d'une même salle se ressemblent, et la formule usuelle les croit sans lien.
:::

:::pont ref=K15 kp=PROB-204.C4:double-difference domaine=finance titre="À toi : la Bourse change une règle"
On achète une action un peu plus cher qu'on ne la revend au même instant : c'est l'**écart achat-vente** (*bid-ask spread*), un coût pour chaque investisseur. Une Bourse change sa règle pour certaines actions seulement. Voilà des témoins tout trouvés.
:::

:::piege ref=K16 kp=PROB-204.C4:double-difference confiance=oui titre="Le carnet de Rita"
Rita note tout, depuis vingt ans, surtout les litres. Elle retrouve l'année d'avant : « Tes seize salles, là… elles ne grimpaient pas déjà plus vite que les autres ? »
--- apres ---
Une régression ne prouve pas une cause. Un témoin s'en approche, à une condition : **sans la mesure, les deux groupes auraient suivi le même chemin**. On ne le prouve pas. On regarde les années d'avant.
:::

:::fichier nom=bowlings.csv corrige=bowlings-corrige.xlsx ref=K17 kp=PROB-204.C4:double-difference titre="Un autre mardi, quatre-vingts lignes"
Quarante salles, deux lignes chacune : plus personne ne te donne les moyennes. `MOYENNE.SI.ENS` remplit les quatre cases. Ensuite, insère une colonne « produit » juste après `apres`, et laisse `DROITEREG` retrouver ton nombre. (En anglais : `AVERAGEIFS`, `LINEST`.)
--- apres ---
Même nombre par les deux chemins (`DROITEREG` range les coefficients à l'envers : le premier est celui de la dernière colonne). L'intérêt du second : il accepte d'autres colonnes, la taille, le parking, la pluie.
:::

:::recap refs=K08,P2 kp=PROB-204.C4:reference titre="Sans regarder"
:::

## Des logarithmes pour parler en pour cent {#S3}

:::predire ref=K18 kp=PROB-204.C4:log-pourcent confiance=oui titre="Rita n'est pas d'accord"
« $76$ parties de plus quand on part de $380$, ce n'est pas $76$ parties de plus quand on part de $400$ », grogne-t-elle en rinçant un verre. Reprends sa remarque au sérieux.
--- apres ---
En nombre, on attendait $476$ parties ; en pour cent, $480$. Deux hypothèses, deux points de comparaison. Aucun tableau ne choisit pour toi.
:::

:::exemple ref=K19 kp=PROB-204.C4:log-pourcent pourquoi_apres=2 titre="Copie n° 3 : en logarithmes"
Il faut un outil qui **additionne**, comme la régression, mais qui parle de **multiplications**, comme Rita. Tu l'as rencontré au lycée.
--- etape but="Les témoins" ---
$\ln 456 - \ln 380 = \ln\dfrac{456}{380} = \ln 1{,}2 \approx 0{,}182$.
--- etape but="Les salles à 7 €" ---
$\ln\dfrac{520}{400} = \ln 1{,}3 \approx 0{,}262$.
--- etape but="La double différence" ---
$0{,}262 - 0{,}182 = 0{,}080$. C'est le $\hat\beta_3$ du modèle qui explique $\ln(\text{parties})$.
--- etape but="Revenir aux parties" ---
$e^{0{,}080} \approx 1{,}083$ : le tarif a multiplié les parties par $1{,}083$, soit $+8{,}3$ %.
:::

:::predire ref=K20 kp=PROB-204.C4:log-pourcent confiance=oui titre="« Zéro vingt, donc vingt pour cent »"
Nino lit un autre modèle en logarithme, à voix haute, pour tout le bureau. Avant de sortir ta calculatrice : a-t-il raison, un peu trop, pas assez ?
:::

:::manipuler modele=fonction famille=exponentielle u0=100 taux=0.010050167 x=0 x_min=0 x_max=60 x_pas=5 y_min=90 y_max=190 trace=complet compare=affine compare_m=1 compare_p=100 sans=formule masquer=taux nom_x="coefficient × 100" nom_y="base 100" nom_a=exact nom_b="lecture rapide" ref=K21 kp=PROB-204.C4:log-pourcent titre="Jusqu'où peut-on lire vite ?"
La courbe dit vrai, la droite est la lecture de Nino. Elles partent collées. Avance le curseur, et trouve l'endroit où tu ne lui pardonnes plus.
--- apres ---
Jusqu'à $0{,}10$, l'erreur tient en un demi-point environ : lis vite. Au-delà, sors la calculatrice.
:::

:::carte ref=K22 kp=PROB-204.C4:log-pourcent lire=prop-log-pourcent titre="La règle exacte"
Dans $\ln y = \dots + \beta D$, passer de $0$ à $1$ **ajoute** $\beta$ à $\ln y$, donc **multiplie** $y$ par $e^{\beta}$. La variation est $e^{\beta} - 1$. Quand $\beta$ est petit, $e^{\beta} - 1 \approx \beta$ : d'où la lecture rapide.
:::

:::piege ref=K23 kp=PROB-204.C4:log-pourcent confiance=oui titre="Un bowling sans bar"
Quelques salles du réseau n'ont pas de bar. Rita y voit une injustice. Nino y voit un coefficient : « moins zéro cinquante, donc moitié moins ».
--- apres ---
Un coefficient de $-1$ ne vide pas la salle non plus : $e^{-1} \approx 0{,}37$, il reste plus d'un tiers des parties.
:::

:::pont ref=K24 kp=PROB-204.C4:log-pourcent domaine=finance titre="Une année, deux rendements"
Les quants comptent souvent les rendements en logarithme : d'une année à l'autre, ils s'additionnent. Mais la valeur d'un compte, elle, se multiplie. Traduis.
:::

:::recap refs=K15,P3 kp=PROB-204.C4:double-difference titre="Sans regarder"
:::

## De combien les parties répondent au prix {#S4}

:::predire ref=K25 kp=PROB-204.C4:elasticite confiance=oui titre="Copie n° 4 : en prix"
Odile : « Et avec **deux** euros de moins ? » Le tarif n'est plus un oui ou un non : il faut relier les parties au prix. Nino divise un pour cent par un autre, à l'aller, puis au retour.
--- apres ---
En logarithmes, la dispute s'arrête : $\dfrac{\ln(520/480)}{\ln(7/8)} \approx -0{,}6$. Au retour, les deux signes changent, et le quotient reste $-0{,}6$.
:::

:::carte ref=K26 kp=PROB-204.C4:elasticite lire=def-elasticite titre="Ce nombre s'appelle l'élasticité"
Deux logarithmes : $\ln y = a + \beta \ln x$. Ce $\beta$ est l'**élasticité** (*elasticity*) de $y$ par rapport à $x$ : quand $x$ gagne $1$ %, $y$ change d'environ $\beta$ %. Elle n'a pas d'unité : en euros ou en dollars, c'est le même nombre.
:::

:::carte ref=K27 kp=PROB-204.C4:elasticite titre="D'où sort ce pour cent ?"
Nino a recopié la démonstration, puis fait tomber ses fiches. Quatre lignes sont exactes, une seule est approchée.
:::

:::estompe ref=K28 kp=PROB-204.C4:elasticite montrer=1 titre="Et si on faisait l'inverse ?"
Rita, vingt ans de comptoir : « Tu montes de dix pour cent, et tu regardes qui reste. » Regarde pour elle.
--- etape but="Traduire la hausse" ---
Le prix est multiplié par $1{,}1$ : $\ln(\text{prix})$ gagne $\ln 1{,}1$, donc $\ln(\text{parties})$ perd $0{,}6 \ln 1{,}1$.
--- etape but="Les parties" ---
$1{,}1^{-0{,}6} \approx 0{,}944$.
--- etape but="En pour cent" ---
$0{,}944 - 1 = -0{,}056$, soit $-5{,}6$ %.
--- etape but="La recette" ---
$1{,}1 \times 0{,}944 \approx 1{,}039$, soit $+3{,}9$ %.
--- apres ---
Des clients partent, mais moins vite que le prix ne monte : la caisse y gagne. C'est le tarif d'Odile, lu à l'envers.
:::

:::manipuler modele=fonction famille=exponentielle u0=110 taux=0.1 x=0 x_min=-2 x_max=0 x_pas=0.1 niveau=100 y_min=85 y_max=115 trace=complet sans=formule masquer=antecedent nom_x="élasticité" nom_y="recette (base 100)" ref=K29 kp=PROB-204.C4:elasticite titre="Le point de bascule"
Toujours $10$ % de hausse, mais d'autres clients. Le curseur règle leur élasticité ; la courbe donne la recette, qui valait $100$ avant. À droite, des clients qui ne réagissent pas du tout. Va voir les autres.
--- apres ---
Entre $-1$ et $0$, la demande est dite **inélastique** : augmenter rapporte. Sous $-1$, elle est **élastique** : augmenter coûte.
:::

:::piege ref=K30 kp=PROB-204.C4:elasticite confiance=oui titre="Trois concurrents à dix minutes"
Une salle du réseau a trois rivaux dans la même rue. Nino lui applique la recette des autres : « dix pour cent de plus, puisque ça rapporte ».
--- apres ---
Une élasticité appartient à **des clients**, pas à un produit. Changer de rue, c'est changer de nombre.
:::

:::python kp=PROB-204.C4:elasticite titre="Facultatif : la caisse, prix par prix"
```python
# Change e : -1, puis -1.5. Quel prix remplit le mieux la caisse ?
# Puis remets -0.6 et ajoute 80 à la liste : crois-tu la dernière ligne ?
e = -0.6
for prix in [6, 7, 8, 9, 10]:
    parties = 400 * (prix / 8) ** e
    print(prix, round(parties), round(prix * parties))
```
```sortie
6 475 2852
7 433 3034
8 400 3200
9 373 3354
10 350 3499
```
:::

:::classer ref=K31 kp=PROB-204.C4:quatre-formes titre="Où est passé le logarithme ?"
Odile a commandé quatre études. Les quatre se vantent du même nombre, $0{,}3$, en gras, page une. Elles ne disent pas du tout la même chose.
:::

:::carte ref=K32 kp=PROB-204.C4:quatre-formes lire=quatre-formes figure=boussole titre="La boussole"
Logarithme à gauche : $y$ change **en pour cent**. Logarithme à droite : $x$ change **en pour cent**. Dans $y = a + b \ln x$, $1$ % de $x$ en plus donne $0{,}01 \times b$ de $y$ en plus. Si $x$ change beaucoup, reviens au logarithme.
:::

:::pont ref=K33 kp=PROB-204.C4:quatre-formes domaine=physique titre="Les planètes aussi ont une élasticité"
Kepler a cherché pendant des années le lien entre la distance d'une planète et la durée de son année. Toi, tu as deux planètes et deux logarithmes.
--- apres ---
Une puissance devient une droite quand on prend les logarithmes, et l'exposant devient la pente. Les physiciens lisent un exposant, les économistes une élasticité.
:::

:::recap refs=K22,P4,P5 kp=PROB-204.C4:log-pourcent titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K34 kp=PROB-204.C4:log-pourcent titre="Moins cinquante, plus cinquante"
Celle-ci se pose debout, sans calculatrice.
:::

:::carte ref=K35 kp=PROB-204.C4:elasticite titre="Le nombre à ne pas rater"
Odile tient encore à son euro de moins. Donne-lui le nombre de parties à partir duquel il ne coûte rien.
:::

:::carte ref=K36 kp=PROB-204.C4:elasticite titre="Le problème à l'envers"
D'habitude, on part du prix et l'on cherche les clients. Cette fois, le nombre de clients est commandé.
:::

:::carte ref=K37 kp=PROB-204.C4:double-difference titre="La petite salle du bout de la ligne"
Deux notes, une seule mesure, aucune erreur de calcul. Elles vont pourtant se contredire.
:::

:::carte ref=K38 kp=PROB-204.C4:double-difference titre="Ce qu'Odile avait oublié de dire"
Fin de réunion. Odile range ses papiers, puis lâche une phrase en enfilant son manteau.
:::
