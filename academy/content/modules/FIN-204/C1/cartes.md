## Un record suspect {#S1}

:::mission ref=K01 kp=FIN-204.C1:nominal-reel retour=S6 titre="Une ligne pour le gérant"
Tu es analyste dans un fonds d'actions. La bourse ouvre dans dix minutes ; le gérant lira une ligne, pas deux. Le PIB (produit intérieur brut) est la valeur de ce qu'un pays produit en un an. Réponds au jugé, indique ta confiance.
--- apres ---
Le titre du journal ne mentait pas : $6$ est plus grand que $4$. Mais un record en euros peut cacher une production qui s'essouffle, et une bonne année peut décevoir. Deux questions suffisent : combien sans les prix, et contre quel attendu ?
:::

:::predire ref=K02 kp=FIN-204.C1:nominal-reel confiance=oui titre="L'hôtel qui bat son record"
Commençons petit : un hôtel de la côte d'Orvanie, une seule chose à vendre. Son directeur fête l'année. A-t-il raison ?
--- apres ---
Plus d'euros, moins de clients. Un pays peut faire exactement pareil : battre un record parce que les étiquettes ont changé.
:::

:::carte ref=K35 kp=FIN-204.C1:nominal-reel lire=def-nominal-reel figure=aire-recettes titre="Deux façons de grandir"
Le même hôtel, en dessin : la largeur est le nombre de nuits, la hauteur est le prix, la surface est la recette. Le PIB **nominal** est la surface. Le PIB **réel** ne suit que la largeur.
:::

:::exemple ref=K04 kp=FIN-204.C1:nominal-reel pourquoi_apres=2 titre="L'Orvanie, l'an dernier"
PIB nominal $+4$ %, prix $+1{,}5$ %. De combien la production a-t-elle grandi ?
--- etape but="Écrire deux multiplicateurs" ---
Le montant : $1{,}04$. Les prix : $1{,}015$.
--- etape but="Enlever les prix du montant" ---
$1{,}04 / 1{,}015 \approx 1{,}0246$.
--- etape but="Lire la croissance réelle" ---
La production a pris environ $2{,}5$ %.
:::

:::estompe ref=K05 kp=FIN-204.C1:nominal-reel montrer=1 parties=b,c titre="Et cette année, le fameux record ?"
À toi. C'est la moitié de la ligne que le gérant attend.
--- etape but="Le multiplicateur des prix" ---
Prix $+5$ %, donc $1{,}05$.
--- etape but="La croissance réelle" ---
$1{,}06 / 1{,}05 \approx 1{,}0095$, soit $+1{,}0$ %.
--- etape but="Par rapport à l'an dernier" ---
$1{,}0 - 2{,}5 = -1{,}5$ point.
--- apres ---
Le nominal accélère, la production ralentit. La moitié de la mission est faite. Reste « plus ou moins que prévu ? » : la réponse attendra la section sur les marchés.
:::

:::piege ref=K06 kp=FIN-204.C1:nominal-reel confiance=oui titre="Une belle année au supermarché"
Même réflexe, dans une entreprise. Aucun calcul long n'est nécessaire.
--- apres ---
Devant des ventes qui montent, on sépare l'**effet prix** et l'**effet volume**. Les communiqués sur le PIB parlent pareil : « en valeur » pour le nominal, « en volume » pour le réel.
:::

:::piege ref=K07 kp=FIN-204.C1:nominal-reel confiance=oui titre="Quand la soustraction déraille"
Avec de petits taux, soustraire tombe presque juste. Dans certains pays, les prix prennent $40$ % en un an.
--- apres ---
Soustraire est un raccourci pour les petits taux. Tu connais l'outil qui le rend exact : le logarithme change le produit en somme, $\ln(1+\gamma) = \ln(1+g) + \ln(1+\pi)$, avec $\gamma$ pour le nominal, $g$ pour la production, $\pi$ pour les prix.
:::

:::recap refs=K03,P1 kp=FIN-204.C1:nominal-reel titre="Sans regarder"
:::

## Qui a produit quoi {#S2}

:::predire ref=K08 kp=FIN-204.C1:valeur-ajoutee confiance=oui titre="Un mouton, un pull, combien de fois ?"
On sait enlever les prix. Mais ce montant, d'où sort-il ? Personne ne compte un pays entier d'un coup : on additionne des entreprises. Et là, un piège attend tout le monde.
--- apres ---
Additionner les ventes compte la laine trois fois. Le chiffre gonflerait dès qu'une entreprise se coupe en deux, sans un pull de plus.
:::

:::estompe ref=K09 kp=FIN-204.C1:valeur-ajoutee montrer=1 parties=b,c titre="Qui a fait quoi, au juste ?"
Prends chaque entreprise à part : ce qu'elle vend, moins ce qu'elle a acheté à une autre.
--- etape but="L'éleveur" ---
Il n'achète rien : $12$ M€.
--- etape but="La filature" ---
$30 - 12 = 18$ M€.
--- etape but="Le tricoteur" ---
$75 - 30 = 45$ M€.
--- apres ---
$12 + 18 + 45 = 75$. La somme des apports redonne le prix des pulls. Un pays peut donc se compter entreprise par entreprise, ou d'un seul coup à la caisse du magasin.
:::

:::carte ref=K10 kp=FIN-204.C1:valeur-ajoutee lire=def-valeur-ajoutee figure=chaine-laine titre="La valeur ajoutée"
Ce qu'une entreprise ajoute à ce qu'elle a acheté : ventes moins achats aux **autres entreprises**. Le PIB est la somme de ces apports.
:::

:::piege ref=K11 kp=FIN-204.C1:valeur-ajoutee confiance=oui titre="Les pulls du 31 décembre"
Et si personne n'achète ? La réponse change la lecture de bien des communiqués.
--- apres ---
Un PIB peut donc grandir grâce à des entrepôts qui se remplissent. Regarde cette ligne de près : un stock qui gonfle peut annoncer des machines à l'arrêt au trimestre suivant.
:::

:::predire ref=K12 kp=FIN-204.C1:demande confiance=oui titre="Dix milliards de téléphones"
Changeons de côté : au lieu de regarder ceux qui fabriquent, regardons ceux qui achètent.
--- apres ---
Les acheteurs ne disent pas d'où vient l'objet. Il faut donc retirer ce qui a été fabriqué ailleurs, sinon on compterait le travail des autres pays.
:::

:::carte ref=K13 kp=FIN-204.C1:demande lire=def-demande titre="Quatre tiroirs, une correction"
Les ménages consomment, l'État dépense, l'étranger achète. On investit aussi : machines, bâtiments neufs, stocks. Puis on retire les importations, déjà rangées dans l'un de ces tiroirs. Essaie avec l'Orvanie de l'an dernier.
--- apres ---
Cette année, les mêmes tiroirs donnent $480 + 164 + 193 + 255 - 244 = 848$ Md€. Et $848 / 800 = 1{,}06$. Voilà d'où sort le $+6$ % du journal.
:::

:::classer ref=K14 kp=FIN-204.C1:demande titre="Quel tiroir ?"
Cinq dépenses de la semaine. Deux d'entre elles ne vont nulle part.
--- apres ---
Une seule question décide : a-t-on **produit** quelque chose ? Une retraite ou un vieux vélo déplacent de l'argent. Le jour où la retraitée achète du pain, ce pain compte.
:::

:::piege ref=K15 kp=FIN-204.C1:demande confiance=oui titre="Importer, est-ce perdre ?"
On lit partout que « les importations font baisser le PIB ». Regarde cette usine, qui commence justement par importer.
--- apres ---
Le signe moins ne punit personne : il efface ce qui était déjà compté dans un autre tiroir. Sans pièces importées, il n'y aurait pas de vélo à vendre.
:::

:::recap refs=K10,K13 kp=FIN-204.C1:demande titre="Sans regarder"
:::

## Enlever la hausse des prix {#S3}

:::predire ref=K16 kp=FIN-204.C1:deflateur confiance=oui titre="L'hôtel flambe, l'acier frémit"
Au début, on t'a **donné** la hausse des prix. Quelqu'un a bien dû la calculer, avec des nuits d'hôtel et des tonnes d'acier.
--- apres ---
Une moyenne simple donnerait la même voix à un vendeur de glaces et à une aciérie. Il faut une méthode où chaque produit pèse ce qu'il rapporte. La voici.
:::

:::estompe ref=K17 kp=FIN-204.C1:deflateur montrer=1 parties=b,c titre="Refaire la facture aux anciens prix"
L'astuce : garder les quantités de cette année, et y recoller les étiquettes de l'an dernier.
--- etape but="Les nuits, aux anciens prix" ---
$44 \times 50 = 2\,200$ M€.
--- etape but="L'acier, aux anciens prix" ---
$9{,}5 \times 600 = 5\,700$ M€.
--- etape but="La croissance réelle" ---
$7\,900 / 8\,000 = 0{,}9875$, soit $-1{,}25$ %.
--- apres ---
Aux prix de cette année, la même production vaut $44 \times 60 + 9{,}5 \times 640 = 8\,720$ M€ : $+9$ % en euros. La côte annoncera un record, et elle a produit moins.
:::

:::carte ref=K18 kp=FIN-204.C1:deflateur lire=def-deflateur figure=trois-factures titre="Le déflateur"
Deux factures pour la **même** production : l'une aux prix d'aujourd'hui, l'autre aux prix de l'année de base. Leur rapport dit de combien ont monté les prix de tout ce que le pays fabrique.
--- apres ---
Avec les poids de l'an dernier, on trouvait environ $10$ %. Ici, ce sont les quantités de cette année qui pèsent : plus de nuits, moins d'acier. L'hôtel, qui a le plus augmenté, compte donc un peu plus.
:::

:::carte ref=K19 kp=FIN-204.C1:deflateur titre="Deux publications, un verdict"
Un tableau te donne le PIB nominal et le déflateur, et personne n'a écrit la croissance réelle. À toi de la retrouver.
:::

:::piege ref=K20 kp=FIN-204.C1:deflateur confiance=oui titre="Le café double"
Dans les rues d'Orvanie, tout le monde se plaint du prix du café.
--- apres ---
Un habitant et un statisticien peuvent avoir raison tous les deux : l'un regarde ce qu'il achète, l'autre ce que le pays fabrique. L'indice des courses des ménages a droit à son propre chapitre, le prochain.
:::

:::recap refs=K18,P3 kp=FIN-204.C1:deflateur titre="Sans regarder"
:::

## À quelle vitesse ? {#S4}

:::predire ref=K21 kp=FIN-204.C1:rythmes confiance=oui titre="Deux titres, un seul trimestre"
Tu ouvres deux journaux le même matin. L'un des pays semble s'effondrer. C'est le même.
--- apres ---
L'usage change d'une rive à l'autre : les États-Unis annoncent le rythme annualisé, la zone euro la variation du trimestre. Comparer les deux sans convertir est une faute facile à faire, et facile à repérer quand on connaît l'usage.
:::

:::carte ref=K22 kp=FIN-204.C1:rythmes lire=def-annualise titre="Et si cela durait un an ?"
Quatre trimestres semblables, donc quatre fois le même multiplicateur. C'est une hypothèse de lecture : rien ne dit que cela durera.
:::

:::python kp=FIN-204.C1:rythmes
```python
# PIB réel, base 100
# t : chaque valeur, à son tour
# round(x, 1) : 1 décimale (5.0)
pib = 100
for t in [0.8, 0.4, -0.2, 0.5]:
    pib = pib * (1 + t / 100)
    print(round(pib, 1))
```
```sortie
100.8
101.2
101.0
101.5
```
--- apres ---
Quatre trimestres différents, et $+1{,}5$ % entre le départ et l'arrivée. Pendant le troisième, le pays recule, et reste pourtant au-dessus de son point de départ. **Baisser** et **être bas** sont deux choses.
:::

:::predire ref=K23 kp=FIN-204.C1:ecart-production confiance=oui titre="L'atelier peut-il suivre ?"
Une vitesse ne dit pas si l'on force ou si l'on flâne. Pour le savoir, il faut une deuxième vitesse.
--- apres ---
Produire plus et prendre du retard en même temps : c'est possible, dès que les moyens grandissent plus vite que l'activité. Pour un pays, cette seconde vitesse s'appelle la **croissance potentielle**.
:::

:::carte ref=K24 kp=FIN-204.C1:ecart-production lire=def-ecart figure=ecart titre="L'écart de production"
Le PIB **potentiel** est ce que le pays peut produire sans surchauffe, avec ses travailleurs et ses machines. L'écart se note $z$ : négatif, des moyens dorment ; positif, on tire sur la corde.
:::

:::manipuler modele=fonction famille=exponentielle ref=K25 kp=FIN-204.C1:ecart-production titre="Rattraper une cible qui bouge" u0=784 taux=0.01 taux_min=0.01 taux_max=0.03 taux_pas=0.005 x=0 x_min=0 x_max=6 x_pas=1 y_min=760 y_max=960 compare=exponentielle compare_u0=800 compare_taux=0.015 nom_a="PIB réel" nom_b=potentiel nom_y="Md€ (prix fixes)" unite_x=ans lettre=n sans=formule
L'Orvanie part $2$ % sous son potentiel. À $1$ % par an, elle décroche : avance les années pour le voir. Essaie ensuite $2{,}5$ %.
--- apres ---
Une croissance positive ne suffit pas : à $1{,}5$ % par an, les deux courbes montent ensemble et le retard reste de $2$ %. Pour le combler, il faut aller **plus vite** que le potentiel, plusieurs années de suite.
:::

:::piege ref=K26 kp=FIN-204.C1:ecart-production confiance=oui titre="Le potentiel change d'avis"
Le PIB se mesure, puis se corrige un peu. Le potentiel, lui, s'estime, et l'estimation peut basculer des années plus tard.
--- apres ---
Personne n'a jamais vu un PIB potentiel. Une banque centrale qui règle ses taux sur cet écart peut se tromper de sens en toute bonne foi. Dans une note, écris « estimé à ».
:::

:::recap refs=K22,K24 kp=FIN-204.C1:ecart-production titre="Sans regarder"
:::

## Ce que le marché savait déjà {#S5}

:::predire ref=K27 kp=FIN-204.C1:surprise confiance=oui titre="La meilleure année, et la bourse baisse"
Tu sais lire la production, les prix, la vitesse. Il manque la seconde moitié de ta ligne au gérant.
--- apres ---
Un cours contient déjà, en principe, ce que le marché attend. C'est surtout l'inattendu qui le fait bouger. Un bon chiffre peut donc décevoir, et un mauvais soulager.
:::

:::carte ref=K28 kp=FIN-204.C1:surprise lire=def-surprise titre="La surprise"
Avant chaque annonce, on interroge des économistes. La médiane de leurs réponses sert souvent d'**attendu** ; les professionnels disent le consensus. La surprise est ce qui manque, ou ce qui dépasse.
--- apres ---
Tu reconnais ces deux nombres ? Ce sont ceux de l'Orvanie. Ta ligne au gérant a maintenant ses deux moitiés : combien sans les prix, et contre quel attendu.
:::

:::carte ref=K29 kp=FIN-204.C1:surprise titre="Quatre annonces, un matin chargé"
Oublie quel pays va bien ou mal. Cherche lequel a **étonné**.
:::

:::classer ref=K30 kp=FIN-204.C1:surprise titre="Quatre écrans s'allument"
Chaque ligne nomme son canal. Suis ce fil-là, et oublie les autres.
--- apres ---
Regarde l'action : deux canaux, deux sens. Annoncer « la croissance déçoit, donc les actions baissent » oublie la moitié de l'histoire. Nomme le canal **avant** de donner le sens.
:::

:::travail duree=15 titre="Un vrai communiqué, trois lignes"
Cherche le dernier communiqué trimestriel sur le PIB d'un pays de ton choix, sur le site de son institut de statistique. Écris trois lignes, comme pour un gérant.
--- grille ---
- J'ai écrit si le chiffre est en volume ou en valeur.
- J'ai écrit s'il porte sur un trimestre ou s'il est annualisé.
- J'ai trouvé un attendu daté d'avant l'annonce, ou écrit que je n'en ai pas trouvé.
- J'ai nommé un canal avant de parler d'un marché.
--- apres ---
Le plus instructif est souvent dans les lignes du bas : la contribution des stocks, celle du commerce extérieur, et la révision du trimestre précédent.
:::

:::recap refs=K28,P5 kp=FIN-204.C1:surprise titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K31 kp=FIN-204.C1:rythmes titre="Quatre fois plus vite ?"
Le recruteur tourne son écran vers toi : « Votre voisin vient de me dire cela. Vous êtes d'accord ? »
:::

:::carte ref=K32 kp=FIN-204.C1:deflateur titre="Le ministre et ses soixante pour cent"
« Vérifiez-moi ça avant l'interview. » Rien n'est faux dans la phrase du ministre. Tout est dans ce qu'elle ne dit pas.
:::

:::carte ref=K33 kp=FIN-204.C1:valeur-ajoutee titre="La tempête qui enrichit"
Une très vieille question d'économiste, faite pour un entretien. Elle sépare ceux qui récitent et ceux qui savent ce que le PIB compte.
:::

:::piege ref=K34 kp=FIN-204.C1:surprise confiance=oui titre="Bonne nouvelle, écrans rouges"
Dernière question. La croissance bat les prévisions, et tout baisse. Le recruteur attend une explication, une seule.
:::
