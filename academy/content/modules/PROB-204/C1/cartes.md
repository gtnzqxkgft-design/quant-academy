## L'annonce sous la droite {#S1}

:::mission ref=K01 kp=PROB-204.C1:residu retour=S6 titre="Une fleuriste, un rond-point, un samedi"
Sa camionnette est morte en plein rond-point, un jour de mariage, avec quarante bouquets à l'arrière. Il lui en faut une autre d'ici lundi. Deux annonces viennent de tomber, elle n'a le temps d'en appeler qu'une. Donne ton pari.
--- apres ---
B était **moins chère**. A était moins chère **pour ce qu'elle est**. C'est la seconde phrase qui fait décrocher le téléphone. Pourquoi A est-elle bradée ? La droite n'en sait rien : elle dit quel capot ouvrir.
:::

:::predire ref=K02 kp=PROB-204.C1:residu confiance=oui figure=nuage titre="Cinq annonces, une qui détonne"
Reprenons depuis le début, avec les cinq annonces seulement. Chaque point est une camionnette. Sans calcul, à l'œil : laquelle détonne ?
--- apres ---
Tu viens de comparer chaque prix à un prix **imaginaire**, celui que les autres laissaient attendre. Il reste à dire d'où il sort.
:::

:::carte ref=K03 kp=PROB-204.C1:residu lire=def-residu figure=residu titre="L'écart a un nom : le résidu"
Au dos d'une facture, le garagiste de la fleuriste écrit : $\hat y = 24 - 1{,}5x$. « Ne me demande pas d'où ça sort. » Le chapeau de $\hat y$ veut dire « prix **prévu** ». Le **résidu**, c'est observé moins prévu : $e = y - \hat y$. Négatif : sous la droite.
:::

:::estompe ref=K04 kp=PROB-204.C1:residu montrer=1 titre="La règle du garagiste, annonce par annonce"
Il l'a griffonnée entre deux vidanges. Fais-la passer sur trois annonces.
--- etape but="L'annonce à 10 000 km" ---
$x = 1$. Prévu : $24 - 1{,}5 = 22{,}5$ k€. Demandé : $23$. Résidu : $23 - 22{,}5 = 0{,}5$ k€.
--- etape but="Le prix prévu à 50 000 km" ---
$x = 5$. $24 - 7{,}5 = 16{,}5$ k€.
--- etape but="Son résidu" ---
$19 - 16{,}5 = 2{,}5$ k€, au-dessus de la règle.
--- etape but="L'annonce à 16 k€" ---
Prévu à $40\,000$ km : $18$ k€. Résidu : $16 - 18 = -2$ k€.
--- apres ---
Deux mille euros sous la règle : voilà, en un nombre, ce que ton œil avait vu.
:::

:::carte ref=K05 kp=PROB-204.C1:residu titre="À toi : l'ordre des coups de fil"
La fleuriste a une pause de dix minutes entre deux couronnes. Prépare-lui sa liste, la plus tentante en premier.
:::

:::piege ref=K06 kp=PROB-204.C1:residu confiance=oui titre="« Freins neufs, pneus neufs, étagères neuves ! »"
La fleuriste appelle quand même la plus chère de la liste, pour comprendre. La vendeuse a réponse à tout.
--- apres ---
Un résidu, c'est tout ce que $x$ ne raconte pas, versé dans le même sac. Il pose une question au vendeur. Il n'y répond pas.
:::

## Laquelle des droites ? {#S2}

:::predire ref=K07 kp=PROB-204.C1:moindres-carres confiance=oui figure=trois-droites titre="Trois règles, un seul comptoir"
Au café, le garagiste défend sa règle. Le concessionnaire a la sienne. Le beau-frère aussi : « $18$ k€, et puis c'est tout. » Pour les départager, quelqu'un propose d'additionner les résidus.
--- apres ---
Une règle qui se moque des kilomètres fait donc aussi bien que les autres. L'arbitre est mauvais. Il en faut un qui n'oublie aucune erreur.
:::

:::carte ref=K08 kp=PROB-204.C1:moindres-carres lire=def-scr figure=carres-un titre="Des erreurs qui ne s'effacent plus"
Un carré n'est jamais négatif : plus rien ne s'annule. On additionne donc les **carrés** des résidus. Sur la figure, chaque erreur est devenue un vrai carré, et l'on compte l'aire totale. On l'appelle **SCR**, somme des carrés des résidus.
:::

:::piege ref=K09 kp=PROB-204.C1:moindres-carres confiance=oui titre="Cinq petites bêtises ou une énorme ?"
Pourquoi des carrés, et pas les écarts sans leur signe ? Regarde qui le carré punit.
--- apres ---
Une droite notée au carré préfère se tromper un peu partout que beaucoup quelque part. Cela a un prix : une seule annonce absurde peut l'attirer très loin. Un chapitre entier lui est réservé plus loin.
:::

:::manipuler modele=fonction famille=trinome a=5 b=-220 c=2436 x=16 x_min=16 x_max=28 x_pas=1 sans=racines,delta,formule masquer=sommet nom_x="hauteur" nom_y="somme des carrés" ref=K10 kp=PROB-204.C1:moindres-carres titre="Monter, descendre"
Une règle droite a deux boutons : la hauteur et la pente. Bloque la pente et tourne le premier. La somme des carrés dessine une parabole. Cherche le creux.
--- apres ---
À $x = 4$, cette règle prévoit $22 - 4 = 18$ : le prix moyen, au kilométrage moyen. Un hasard ?
:::

:::estompe ref=K11 kp=PROB-204.C1:moindres-carres montrer=1 titre="Non, pas un hasard"
Change la pente bloquée : $-2$ au lieu de $-1$. On va voir si la règle repasse par le milieu du nuage.
--- etape but="Regrouper ce qui ne bouge pas" ---
Le résidu est $y - (c - 2x) = (y + 2x) - c$. Le premier morceau est connu pour chaque annonce : seul $c$ change.
--- etape but="La meilleure hauteur" ---
C'est la moyenne de $25, 25, 24, 29, 27$, donc $c = 26$ : la moyenne est le nombre dont les carrés des écarts font la plus petite somme.
--- etape but="Le point de passage" ---
$26 - 2 \times 4 = 18 = \bar y$. La règle passe par le point moyen.
--- etape but="La somme des résidus" ---
Elle est nulle, pour n'importe quelle pente.
--- apres ---
Le premier bouton est réglé une fois pour toutes : la droite passe par le **point moyen**. Les trois règles du café y passaient toutes. Reste le second bouton.
:::

:::manipuler modele=fonction famille=trinome a=20 b=60 c=56 x=0 x_min=-3 x_max=1 x_pas=0.1 sans=racines,delta,formule masquer=sommet nom_x="pente essayée" nom_y="somme des carrés" ref=K12 kp=PROB-204.C1:moindres-carres titre="Pencher"
La droite est clouée au point moyen des cinq annonces, $(4 ; 18)$. Il ne reste qu'à la faire pivoter. Au départ, elle est plate : c'est la règle du beau-frère. Trouve la pente qui laisse le moins de carrés.
--- apres ---
$-1{,}5$, avec une hauteur qui tombe sur $24$. Au dos de sa facture grasse, le garagiste avait **la meilleure droite possible**. Il ne sait pas pourquoi. Toi, tu vas savoir.
:::

:::carte ref=K13 kp=PROB-204.C1:moindres-carres lire=def-moindres-carres figure=carres-deux titre="La droite des moindres carrés"
C'est la droite qui rend la SCR la plus petite. Pente $\hat\beta_1$, ordonnée à l'origine (*intercept*) $\hat\beta_0$ : tes anciens $m$ et $p$. Ailleurs, on parle de **régression** de $y$ sur $x$. $y$ est la variable **expliquée**, $x$ l'**explicative**.
--- apres ---
On dit **erreur** pour la vraie droite, inconnue, et **résidu** pour la tienne. Pour parler de la première, il faudra supposer des choses : annonces prises au hasard, erreurs nulles en moyenne, aussi dispersées partout, sans lien entre elles.
:::

:::recap refs=K03,P1 kp=PROB-204.C1:residu titre="Sans regarder"
:::

## Trois divisions, et c'est tracé {#S3}

:::predire ref=K14 kp=PROB-204.C1:pente confiance=oui titre="Deux mauvaises pentes, une bonne"
Personne ne va pousser un curseur toute sa vie. Voici une première économie : deux essais ratés suffisent pour trouver la bonne pente.
--- apres ---
Une parabole est symétrique, et une parabole a une formule pour son creux. On peut donc écrire la meilleure pente **sans aucun essai**.
:::

:::estompe ref=K15 kp=PROB-204.C1:pente montrer=1 titre="Le secret du garagiste"
La démonstration tient en quatre lignes. C'est celle du chapitre à savoir refaire sans notes : on la demande souvent à l'oral.
--- etape but="Partir du point moyen" ---
On compte tout depuis $(\bar x ; \bar y)$. La droite devient $Y = bX$. Une seule inconnue : $b$.
--- etape but="Un carré à développer" ---
$(Y - bX)^2 = Y^2 - 2bXY + b^2X^2$.
--- etape but="Additionner" ---
$\mathrm{SCR}(b) = S_{yy} - 2b\,S_{xy} + b^2\,S_{xx}$.
--- etape but="Descendre au creux" ---
$b = \dfrac{2S_{xy}}{2S_{xx}} = \dfrac{S_{xy}}{S_{xx}}$.
--- apres ---
Et si $S_{xx} = 0$ ? Toutes les camionnettes auraient le même kilométrage. Aucune droite ne pourrait dire ce que coûtent des kilomètres que personne n'a.
:::

:::carte ref=K16 kp=PROB-204.C1:pente lire=prop-pente titre="Deux sommes, une division"
$S_{xy}$ additionne les produits des écarts, $S_{xx}$ les carrés des écarts de $x$. La pente est leur quotient :
$$\hat\beta_1 = \frac{S_{xy}}{S_{xx}}, \qquad \hat\beta_0 = \bar y - \hat\beta_1\,\bar x.$$
La seconde égalité dit seulement que la droite passe par le point moyen.
:::

:::exemple ref=K17 kp=PROB-204.C1:pente pourquoi_apres=3 titre="Les cinq annonces, à la main"
Plus de curseur, plus de facture. Un crayon.
--- etape but="Les moyennes" ---
$\bar x = 4$ et $\bar y = 18$.
--- etape but="Les écarts" ---
De $x$ : $-3, -1, 0, 1, 3$. De $y$ : $5, 1, -2, 1, -5$.
--- etape but="Les deux sommes" ---
$S_{xy} = -15 - 1 + 0 + 1 - 15 = -30$. $S_{xx} = 9 + 1 + 0 + 1 + 9 = 20$.
--- etape but="La pente" ---
$\hat\beta_1 = \dfrac{-30}{20} = -1{,}5$ k€ par dizaine de milliers de km.
--- etape but="L'ordonnée à l'origine" ---
$\hat\beta_0 = 18 + 1{,}5 \times 4 = 24$. On retrouve la facture.
:::

:::estompe ref=K18 kp=PROB-204.C1:pente montrer=1 titre="Les scooters du fils"
Le fils de la fleuriste veut un scooter. Il a relevé quatre annonces, et il sait déjà laquelle lui plaît. Trace d'abord sa droite.
--- etape but="Les écarts" ---
De $x$ : $-2, -1, 1, 2$. De $y$ : $6, 2, -2, -6$.
--- etape but="La somme des produits" ---
$S_{xy} = -12 - 2 - 2 - 12 = -28$.
--- etape but="La pente" ---
$\dfrac{-28}{10} = -2{,}8$ centaines d'euros par an.
--- etape but="L'ordonnée à l'origine" ---
$24 + 2{,}8 \times 3 = 32{,}4$ centaines d'euros.
:::

:::carte ref=K19 kp=PROB-204.C1:pente titre="Seul : quatre triporteurs"
Pour livrer en centre-ville, un triporteur ferait l'affaire. Personne ne t'aide, cette fois : pose tes deux colonnes d'écarts.
:::

:::piege ref=K20 kp=PROB-204.C1:pente confiance=oui titre="Le raccourci du beau-frère"
« Pourquoi retirer les moyennes ? Je multiplie, je divise, terminé. » Il trouve que les camionnettes **gagnent** $3\,300$ € tous les $10\,000$ km. Il veut acheter la plus usée.
--- apres ---
Sa droite passe par $(0 ; 0)$ : une camionnette qui n'a jamais roulé serait **gratuite**. Retirer les moyennes, c'est libérer la droite de ce clou-là.
:::

:::pont ref=K21 kp=PROB-204.C1:pente domaine=finance titre="Le même calcul, en salle de marché"
Remplace les kilomètres par l'indice, et le prix par une action. La pente s'appelle alors le **bêta**. Une seule division la donne, la même que tout à l'heure.
--- apres ---
Un bêta de $1{,}3$ : quand l'indice perd $1$ %, l'action perd $1{,}3$ % **en moyenne**. Le résidu du jour est ce que l'indice n'explique pas : une nouvelle, une rumeur, un procès.
:::

:::fichier nom=camionnettes.csv corrige=camionnettes-corrige.xlsx ref=K22 kp=PROB-204.C1:pente titre="À toi : soixante annonces, un seul coup de fil"
Cinq annonces, c'était pour la main. En voici soixante. Le tableur a la formule dans le ventre : `PENTE(y ; x)`, le prix **d'abord**. Ajoute une colonne « résidu » et trouve celle qu'il faut appeler. (Selon ta version, les fonctions s'appellent `SLOPE` et `INTERCEPT`.)
--- apres ---
Quatre mille euros sous la droite. Avant de courir, la bonne question : « qu'est-ce qu'elle a ? »
:::

:::recap refs=K08,P2 kp=PROB-204.C1:moindres-carres titre="Sans regarder"
:::

## Quatre-vingts pour cent de quoi ? {#S4}

:::predire ref=K23 kp=PROB-204.C1:unite confiance=oui titre="Dix fois moins ?"
Le concessionnaire revient, triomphant, avec un autre nombre pour les **mêmes** annonces.
--- apres ---
Une pente sans son unité, c'est un prix sans sa monnaie. Lis-la à voix haute : « tant de $y$ pour un $x$ de plus ».
:::

:::pont ref=K24 kp=PROB-204.C1:unite domaine=physique titre="Le capteur qui parlait en millivolts"
Un étalonnage, c'est une droite des moindres carrés : on plonge le capteur dans des bains de température connue, et l'on relève sa tension. Reste à traduire sa réponse pour le logiciel. Oublie une unité ici, et l'usine croit que son four est en train de geler.
:::

:::predire ref=K25 kp=PROB-204.C1:r2 confiance=oui titre="Combien de carrés en moins ?"
Le beau-frère prévoyait $18$ k€ pour tout le monde. Le garagiste tient compte des kilomètres. Qu'a-t-on gagné à l'écouter ?
:::

:::carte ref=K26 kp=PROB-204.C1:r2 lire=def-r2 figure=barre-r2 titre="$R^2$ : la part disparue"
Sans $x$, on prévoit la moyenne : il reste $S_{yy}$. Avec la droite, il reste la SCR. La **part de variance expliquée** est ce qui a disparu :
$$R^2 = 1 - \frac{\mathrm{SCR}}{S_{yy}}.$$
$0$ : la droite ne sert à rien. $1$ : tous les points sont dessus. « Expliquée » par le calcul, pas « causée ».
:::

:::piege ref=K27 kp=PROB-204.C1:r2 confiance=oui titre="« Quatre-vingts pour cent de mes prix sont bons ! »"
Le garagiste a encadré son $0{,}80$ au-dessus de la caisse. Il l'explique à chaque client, et chaque fois autrement.
--- apres ---
Aucun des cinq résidus n'est nul, donc **aucun** prix n'est tombé juste. Et pourtant $R^2 = 0{,}80$.
:::

:::estompe ref=K28 kp=PROB-204.C1:r2 montrer=1 titre="Un vieil ami, au carré"
Pas besoin de calculer les résidus un par un : la SCR se lit au creux de la parabole.
--- etape but="Remplacer b par la meilleure pente" ---
$S_{yy} - 2\dfrac{S_{xy}^2}{S_{xx}} + \dfrac{S_{xy}^2}{S_{xx}} = S_{yy} - \dfrac{S_{xy}^2}{S_{xx}}$. Ce qui disparaît est donc $\dfrac{S_{xy}^2}{S_{xx}}$.
--- etape but="Ce qui disparaît" ---
$\dfrac{1\,600}{25} = 64$.
--- etape but="La part" ---
$\dfrac{64}{100} = 0{,}64$.
--- etape but="La corrélation" ---
$r = -0{,}8$ : la racine de $0{,}64$, avec le signe de la pente.
--- apres ---
$R^2$ est le **carré de la corrélation**. Une corrélation de $0{,}5$ semble honorable : elle ne fait disparaître qu'un quart des carrés.
:::

:::piege ref=K29 kp=PROB-204.C1:r2 confiance=oui figure=loin titre="L'épave qui fait monter la note"
Le garagiste trouve un moyen d'atteindre $0{,}97$ : ajouter à la liste une épave gratuite, au fond d'un champ. La droite ne bouge pas d'un millimètre.
--- apres ---
Un $R^2$ dépend de l'**étalement** des points autant que de la droite. Ne compare pas deux $R^2$ sans regarder deux nuages.
:::

:::python kp=PROB-204.C1:r2 titre="Facultatif : l'épave, en Python"
```python
# Relance avec 2 au lieu de 0 à la dernière ligne : la pente bouge-t-elle ?
def droite(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    syy = sum((b - my) ** 2 for b in y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    pente = sxy / sxx
    return pente, my - pente * mx, round(sxy ** 2 / (sxx * syy), 2)

km = [1, 3, 4, 5, 7]
prix = [23, 19, 16, 19, 13]
print(droite(km, prix))
print(droite(km + [16], prix + [0]))
```
```sortie
(-1.5, 24.0, 0.8)
(-1.5, 24.0, 0.97)
```
:::

## Ce que la droite invente {#S5}

:::predire ref=K30 kp=PROB-204.C1:portee confiance=oui titre="On te paiera pour l'emporter"
La fleuriste a repéré un vétéran. Il a fait plusieurs fois le tour de la Terre. Demande son prix à la droite.
--- apres ---
La droite n'a pas de doute, pas de honte et pas de frein. Elle répond à tout. C'est à toi de lui interdire certaines questions.
:::

:::classer ref=K31 kp=PROB-204.C1:portee titre="Quatre questions au comptoir"
La queue s'allonge. Trie les clients : à qui la droite peut-elle répondre ?
:::

:::piege ref=K32 kp=PROB-204.C1:portee confiance=oui figure=bords titre="« Neuve, elle vaut donc 24 000 € »"
Le concessionnaire lit la règle du garagiste, remplace $x$ par $0$, et sourit. Un peu vite.
--- apres ---
Une camionnette perd souvent beaucoup dès qu'elle quitte la vitrine. Tes cinq annonces, toutes d'occasion, n'en ont rien vu.
:::

:::pont ref=K33 kp=PROB-204.C1:portee domaine=physique titre="Le ressort, lui, a commencé à zéro"
Même calcul, autre établi. Ne récite pas la règle précédente : regarde où commencent les mesures.
--- apres ---
Ce n'est pas « l'ordonnée à l'origine ne veut rien dire ». C'est : **zéro fait-il partie de ce que l'on a vu ?**
:::

:::carte ref=K34 kp=PROB-204.C1:portee titre="Les kilomètres ou les années ?"
La fleuriste ajoute une colonne qu'on avait oubliée depuis le début. Regarde les deux colonnes monter ensemble.
--- apres ---
Ta pente reste bonne pour **prévoir** un prix. Pour dire **pourquoi**, il manque quelque chose. Le chapitre *Deux causes à la fois* met les deux colonnes dans le même calcul.
:::

:::recap refs=K16,K26,P4 kp=PROB-204.C1:r2 titre="Sans regarder"
:::

:::travail duree=30 titre="Ta propre chasse"
Choisis un objet qui se revend beaucoup : un vélo, un téléphone, une guitare, toujours le **même modèle**. Relève cinq annonces réelles, avec un $x$ qui compte (âge, kilomètres, taille). Trace la droite à la main, vérifie au tableur, puis écris la question que tu poserais au vendeur le moins cher **pour ce qu'il vend**.
--- grille ---
- Les cinq annonces sont notées avec leur $x$, leur prix et leurs unités.
- La pente trouvée à la main et celle du tableur sont les mêmes, à l'arrondi près.
- La pente est écrite en une phrase, avec ses deux unités.
- Le résidu le plus bas est calculé, avec son signe.
- La question au vendeur porte sur une chose que $x$ ne dit pas.
- La plage des $x$ observés est écrite à côté de la droite.
:::

## Comme en entretien {#S6}

:::carte ref=K35 kp=PROB-204.C1:portee titre="La phrase que tu signes"
Quatre phrases, le même nombre. Une seule ne dit rien de trop. En entretien, on écoute surtout les mots que tu évites.
:::

:::carte ref=K36 kp=PROB-204.C1:residu titre="Le café renversé sur la feuille"
Il reste quatre résidus lisibles sur cinq. On te regarde. Tu n'as ni les $x$ ni les $y$.
:::

:::carte ref=K37 kp=PROB-204.C1:pente titre="Retourner la droite"
Question classique, et piège classique : presque tout le monde répond « l'inverse ».
:::

:::carte ref=K38 kp=PROB-204.C1:unite titre="Dix pour cent sur tout"
L'indice des prix bouge pendant la nuit. Qu'est-ce qui change dans ton analyse, et qu'est-ce qui s'en moque ?
:::

:::carte ref=K39 kp=PROB-204.C1:r2 titre="Un point de plus, sans rien recalculer"
La fleuriste a acheté A. Une dernière annonce arrive, trop tard. On te demande ce qu'elle change, de tête.
--- apres ---
Une seule annonce, et la droite a glissé. Avec cinq **autres** annonces, quelle pente aurais-tu trouvée ? $-1{,}5$ encore, ou $-0{,}4$ ? Ta pente est calculée. Il reste à savoir si elle est **sûre**.
:::
