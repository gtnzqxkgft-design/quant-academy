## Où poser le doigt ? {#S1}

:::mission ref=K01 kp=FIN-203.C3:ordre2 retour=S5 titre="Quarante millions avant ce soir"
Ruben gère un fonds d'obligations. Il a déjà la main sur le téléphone : « Un demi-point, c'est rien. » Blandine tient les risques. Elle ne dit pas non. Elle sort de son tiroir une règle en bois et des pièces. Réponds au jugé : la même question t'attend à la fin.
--- apres ---
La perte exacte est de $1\,663\,321$ €. Avec cette règle, le fonds pouvait acheter $36$ M€, pas $40$. Un demi-point, ce n'était pas rien.
:::

:::predire ref=K02 kp=FIN-203.C3:equilibre figure=regle titre="Cinq piles sur une règle"
Blandine a posé une pile de pièces sur chaque année. Une pile, c'est un paiement à venir, compté à sa valeur **d'aujourd'hui**. Tout doit tenir en équilibre sur un seul doigt. « Vas-y », dit-elle.
--- apres ---
Le doigt court vers ce qui pèse lourd, sans l'atteindre : les petites piles tirent un peu de l'autre côté. Presque cinq, donc. Mais presque comment ?
:::

:::manipuler ref=K03 kp=FIN-203.C3:equilibre modele=fonction famille=affine m=-100 p=463 x=3 x_min=0 x_max=5 x_pas=0.1 nom_x="place du doigt" nom_y="penche de" unite_x=ans nom_zero="équilibre à" masquer=racines sans=formule titre="Ne la fais pas tomber"
Ton doigt part du milieu. Une pile pousse d'autant plus fort qu'elle est loin de lui. La droite fait le total des piles, chacune multipliée par sa distance au doigt : au-dessus de zéro, la règle bascule à droite ; en dessous, à gauche. Trouve l'endroit où elle tient.
--- apres ---
$4{,}63$, pour être précis : quatre ans et sept mois et demi, alors que l'obligation en dure cinq. Ce nombre va te servir à tout autre chose qu'à faire tenir des pièces.
:::

:::carte ref=K04 kp=FIN-203.C3:equilibre lire=def-macaulay figure=regle-doigt titre="Le nom du point d'équilibre"
Chaque date compte selon ce que pèse sa pile. $F_t$ est le paiement de l'année $t$, $y$ le rendement actuariel, $P$ le prix :
$$D_{Mac} = \frac{1}{P}\sum_t t \times \frac{F_t}{(1+y)^t}$$
C'est la **duration de Macaulay**, en années : l'attente moyenne de tes euros.
:::

:::estompe ref=K05 kp=FIN-203.C3:equilibre montrer=1 parties=b,c titre="Sans la règle"
Blandine a rangé la règle. Il te reste un crayon, et trois piles qu'elle a déjà pesées pour toi.
--- etape but="Peser chaque paiement aujourd'hui" ---
$8/1{,}08 = 7{,}41$ ; $8/1{,}08^2 = 6{,}86$ ; $108/1{,}08^3 = 85{,}73$.
--- etape but="Multiplier chaque pile par sa date" ---
$7{,}41 + 2 \times 6{,}86 + 3 \times 85{,}73 = 278{,}32$.
--- etape but="Diviser par le poids total" ---
$278{,}32/100 \approx 2{,}78$ ans.
--- apres ---
Et sans aucun coupon ? Une seule pile, tout au bout : l'équilibre est à l'échéance, exactement. Chaque coupon tire le doigt vers aujourd'hui.
:::

:::piege ref=K06 kp=FIN-203.C3:equilibre confiance=oui titre="Une règle sans bout"
Ruben ricane : « Et si l'obligation ne rembourse jamais ? Elle va jusqu'à la Lune, ta règle ? » Une pile chaque année, pour toujours. Blandine attend ta réponse, elle aussi.
--- apres ---
Une règle infinie tient sur un doigt. L'argent très lointain existe, mais il ne pèse presque plus rien. Retiens ce $21$ : avant la fin du chapitre, tu sauras le démontrer en une ligne.
:::

:::recap refs=K04,P1 titre="Sans regarder"
:::

## La même réponse, par la dérivée {#S2}

:::predire ref=K07 kp=FIN-203.C3:modifiee titre="Les taux prennent un point"
Midi. Une nouvelle tombe, les taux passent de $4$ à $5$ %. Aucun paiement ne change d'un centime. Pourtant toutes les piles de Blandine sont en train de fondre. Regarde la plus grosse.
--- apres ---
Une année d'attente coûte environ un pour cent ; cinq années, presque cinq. La pile de l'an prochain, elle, a à peine fondu. Chaque pile perd selon son âge.
:::

:::estompe ref=K08 kp=FIN-203.C3:modifiee figure=fonte montrer=1 parties=b,c titre="Ce qu'il reste sur la règle"
Même obligation : $5$ ans, coupon $4$ %, encore à $100$ € ce matin. Repèse tout au taux de $5$ %.
--- etape but="Les cinq piles, après la fonte" ---
$3{,}81$ ; $3{,}63$ ; $3{,}46$ ; $3{,}29$ ; $81{,}49$.
--- etape but="Le nouveau prix" ---
La somme : $95{,}67$ €.
--- etape but="La perte, en pour cent" ---
$(95{,}67 - 100)/100 = -4{,}33$ %.
--- apres ---
$4{,}63$ ans d'un côté, $-4{,}33$ % de l'autre. Trop proche pour un hasard, trop loin pour être égal. Il y a deux coupables. Le premier : un point, c'est un grand pas.
:::

:::predire ref=K09 kp=FIN-203.C3:modifiee titre="Le plus petit pas possible"
Blandine tape le prix juste avant et juste après $4$ %. Quatre décimales, deux nombres presque identiques. Avec un pas aussi court, une courbe ressemble à une droite.
--- apres ---
De $4{,}33$ à $4{,}45$ : c'était le grand pas. De $4{,}45$ à $4{,}63$, il reste un coupable. Regarde : $4{,}63/1{,}04 = 4{,}45$. Quelqu'un a divisé par $1{,}04$. Qui ?
:::

:::exemple ref=K10 kp=FIN-203.C3:modifiee pourquoi_apres=2 titre="Le second coupable"
Une dérivée, c'est un pas infiniment petit. Dérivons le prix par rapport au taux.
--- etape but="Écrire le prix avec des puissances" ---
$P(y) = \sum_t F_t (1+y)^{-t}$.
--- etape but="Dériver chaque pile" ---
$P'(y) = \sum_t -t\,F_t (1+y)^{-t-1}$.
--- etape but="Sortir ce qui est commun" ---
$P'(y) = -\dfrac{1}{1+y} \sum_t t \times \dfrac{F_t}{(1+y)^t}$. La somme, tu la connais : $P \times D_{Mac}$.
--- etape but="Diviser par le prix" ---
$-\dfrac{P'(y)}{P} = \dfrac{D_{Mac}}{1+y}$.
:::

:::carte ref=K11 kp=FIN-203.C3:modifiee lire=prop-modifiee titre="Des années qui deviennent des pour cent"
La **duration modifiée** est la pente du prix, en proportion. On l'appelle aussi **sensibilité** :
$$D_{mod} = \frac{D_{Mac}}{1+y} \qquad \frac{\Delta P}{P} \approx -D_{mod}\,\Delta y$$
$\Delta y$ s'écrit en décimal : un point, c'est $0{,}01$. Le signe moins : le taux monte, le prix baisse.
:::

:::piege ref=K12 kp=FIN-203.C3:modifiee confiance=oui titre="Soixante-dix millions de perte"
Ruben a tapé la formule tout seul. Il est blanc. Son écran affiche une perte de $70$ M€, sur un titre qui en vaut $20$. Il allait appeler Blandine.
--- apres ---
Contrôle de poche : à $7$ de duration, un point coûte $7$ %, un demi-point $3{,}5$ %. Sur $20$ M€, cela fait $0{,}7$ M€. Cette faute-là guette même les plus habitués.
:::

:::carte ref=K13 kp=FIN-203.C3:modifiee titre="À toi : de l'attente à la perte"
D'habitude, on te donne une duration en années et un mouvement en **points de base** : le centième de point, noté pb. Un point, c'est donc $100$ pb. Deux gestes, puis un signe à ne pas rater.
:::

:::fichier nom=trente-ans.csv ref=K14 kp=FIN-203.C3:modifiee titre="Trente piles d'un coup" corrige=trente-ans-corrige.xlsx
Le titre que Ruben n'ose pas montrer : $30$ ans, coupon $2{,}5$ %, au rendement actuariel de $3{,}5$ %. Le fichier donne les trente paiements pour $100$ € de nominal. Ajoute deux colonnes, la pile et la pile fois sa date. Dix minutes, dans ton tableur.
--- apres ---
Un point de hausse, et plus d'un sixième du prix s'en va. Personne ne doute pourtant du remboursement. Garde ce fichier : il calcule n'importe quelle duration.
:::

:::recap refs=K11,P2 titre="Sans regarder"
:::

## Un point de base, en euros {#S3}

:::predire ref=K15 kp=FIN-203.C3:dv01 confiance=oui titre="Un centime par an"
Ce matin, le taux est passé de $3{,}00$ à $3{,}01$ %. Autant dire rien. Mais les titres neufs versent désormais un centime de plus que le tien, chaque année, pendant dix ans. Quelqu'un veut acheter le tien.
--- apres ---
$8{,}53$ centimes. C'est la duration modifiée de ce titre, trouvée sans dériver. L'astuce vaut pour une obligation cotée $100$ : son coupon est égal à son taux.
:::

:::carte ref=K16 kp=FIN-203.C3:dv01 lire=def-dv01 figure=centimes titre="Le prix du plus petit pas"
Le **DV01** (*dollar value of one basis point*, « valeur d'un point de base ») est la perte, en euros, quand le taux monte d'un point de base :
$$\text{DV01} = D_{mod} \times \text{valeur} \times 0{,}0001$$
On le donne positif. Sur une table de marché, c'est l'un des premiers nombres que l'on regarde le matin.
:::

:::piege ref=K17 kp=FIN-203.C3:dv01 confiance=oui titre="La taille ne dit rien"
Deux fonds passent devant Blandine. Le premier est trois fois plus gros que le second. Ruben a déjà choisi celui qui l'inquiète. Elle, elle regarde encore.
--- apres ---
Ni la taille ni la duration ne parlent seules. C'est leur produit qui fait mal. Deux portefeuilles qui n'ont rien en commun peuvent perdre le même euro, le même matin.
:::

:::estompe ref=K18 kp=FIN-203.C3:dv01 montrer=1 parties=b,c titre="La limite de Blandine"
Cette fois, c'est la perte qui est fixée d'avance, et la taille que l'on cherche. Un comité des risques raisonne souvent dans ce sens-là.
--- etape but="Ce que risque un million" ---
$7{,}5 \times 1\,000\,000 \times 0{,}0001 = 750$ € par point de base.
--- etape but="Combien de millions sous la limite" ---
$18\,000/750 = 24$ M€.
--- etape but="Et pour trente points de base ?" ---
$30 \times 18\,000 = 540\,000$ €.
--- apres ---
Une fois le DV01 connu, plus de pour cent, plus de décimales : on multiplie par le nombre de points de base. De tête, au téléphone.
:::

:::predire ref=K19 kp=FIN-203.C3:portefeuille titre="Deux tiroirs"
Le fonds range ses titres en deux tiroirs : les courts, les longs. Le client, lui, ne veut qu'un seul nombre pour l'ensemble. Ruben fait la moyenne sur ses doigts.
--- apres ---
Encore une balance : le tiroir de $30$ M€ pèse trois fois plus que l'autre, il attire la moyenne vers lui.
:::

:::carte ref=K20 kp=FIN-203.C3:portefeuille lire=prop-portefeuille figure=aires titre="Ce sont les euros qui s'additionnent"
$30$ M€ à $4$ de duration : $12\,000$ € par point de base. $10$ M€ à $9$ : $9\,000$ €. Ensemble : $21\,000$ €. **Les DV01 s'additionnent.** La duration du portefeuille est la moyenne pesée par les **valeurs**. Une condition : tous les taux bougent du même pas.
:::

:::carte ref=K21 kp=FIN-203.C3:portefeuille titre="À toi : quatre lignes, une seule fait peur"
Le classement du soir. Blandine veut les lignes de la plus tranquille à la plus dangereuse, et elle n'a pas demandé la plus grosse.
--- apres ---
La ligne de $90$ M€ dort au fond de la classe. Un gros montant très court ne craint presque rien.
:::

:::piege ref=K22 kp=FIN-203.C3:portefeuille confiance=oui titre="La courbe se tord"
Dix-sept heures. Les taux à deux ans baissent, ceux à dix ans montent. « En moyenne, plus cinq points de base », annonce Ruben. Il multiplie, il soupire, il prépare ses excuses.
--- apres ---
Annoncer $105\,000$ € aurait été faux de presque du double. Un seul nombre suppose que **toute la courbe monte ou descend d'un bloc**. Quand elle se tord, on compte tiroir par tiroir.
:::

:::recap refs=K16,P3,P4 titre="Sans regarder"
:::

## La courbe se penche {#S4}

:::predire ref=K23 kp=FIN-203.C3:convexite confiance=oui titre="Ruben rêve"
« Imagine que les taux tombent à zéro. » Il a déjà fait le calcul avec la duration : $3$ points, fois $8{,}53$. Il annonce un gain de $25{,}59$ %. Pour une fois, il n'est pas assez optimiste.
--- apres ---
$30$ % au lieu de $25{,}59$ %. Personne ne s'est trompé dans les multiplications. Alors où se cachaient les quatre points qui manquent ?
:::

:::manipuler ref=K24 kp=FIN-203.C3:convexite modele=secante f="3/(1+x/100)+3/(1+x/100)^2+3/(1+x/100)^3+3/(1+x/100)^4+3/(1+x/100)^5+3/(1+x/100)^6+3/(1+x/100)^7+3/(1+x/100)^8+3/(1+x/100)^9+103/(1+x/100)^10" a=3 h=0.5 h_crans=-3,-2.5,-2,-1.5,-1,-0.5,0.5,1,1.5,2,2.5,3 x_min=0 x_max=6 y_min=70 y_max=135 approximation=oui masquer=erreur sans=formule nom_x="taux en %" nom_y="prix en €" titre="La droite décolle"
$h$ est la hausse du taux, en points. $f(a+h)$ est le vrai prix : la courbe. $f(a) + f'(a) \times h$ est celui que promet la duration : la droite en pointillés. À $1$ point, l'écart entre les deux est de $0{,}42$ €. Augmente $h$ et fais la soustraction.
--- apres ---
Le choc double, l'écart quadruple, ou presque : $0{,}42$ €, puis $1{,}62$ €. C'est la signature d'un **carré**. Reste à savoir ce qui, dans l'obligation, fabrique ce carré.
:::

:::predire ref=K25 kp=FIN-203.C3:convexite titre="Le doigt a glissé"
Retour à la règle. Les taux montent, les piles fondent, et tu te rappelles que les plus lointaines fondent le plus. La règle, elle, est toujours sur ton doigt. Plus pour longtemps.
--- apres ---
Voilà le coupable. Notre titre à dix ans a $8{,}53$ de duration modifiée à $3$ %, mais $8{,}25$ à $5$ %. Plus les taux montent, moins il est fragile. La droite, elle, garde la pente du départ.
:::

:::exemple ref=K26 kp=FIN-203.C3:convexite pourquoi_apres=2 titre="Mesurer la courbure à la main"
Le titre à dix ans, coupon $3$ %, à $100$ €. On mesure ce qui manque à la droite.
--- etape but="Relever deux écarts" ---
À $+1$ point : $0{,}419$ €. À $-1$ point : $0{,}452$ €.
--- etape but="Prendre le milieu" ---
$(0{,}419 + 0{,}452)/2 \approx 0{,}436$ €.
--- etape but="Écrire l'écart comme un carré" ---
Écart $= \frac{1}{2} \times C \times (\Delta y)^2 \times P$, où $C$ est le nombre cherché.
--- etape but="Isoler" ---
$C = \dfrac{2 \times 0{,}436}{0{,}01^2 \times 100} \approx 87$.
:::

:::carte ref=K27 kp=FIN-203.C3:convexite lire=def-convexite figure=trois-courbes titre="Pente, puis courbure"
La **convexité** $C = \dfrac{P''}{P}$ dit à quelle vitesse la pente change. $P''$ est la dérivée de la dérivée. Avec elle, la droite devient une parabole :
$$\frac{\Delta P}{P} \approx -D_{mod}\,\Delta y + \frac{1}{2}\,C\,(\Delta y)^2$$
C'est l'approximation **à l'ordre 2**.
--- apres ---
Pile par pile : $C = \dfrac{1}{P}\sum_t \dfrac{t(t+1)F_t}{(1+y)^{t+2}}$. Dériver une fois fait descendre $t$ ; dériver encore, $t+1$. Un paiement deux fois plus lointain compte donc presque quatre fois plus : d'où la forte courbure des titres longs.
:::

:::estompe ref=K28 kp=FIN-203.C3:ordre2 montrer=1 parties=b,c titre="Deux points, sans recalculer"
Le titre à dix ans, encore. Les taux prennent $200$ points de base. Ruben veut sa perte avant que l'ordinateur ait fini de démarrer.
--- etape but="La pente" ---
$-8{,}53 \times 0{,}02 = -17{,}06$ %.
--- etape but="La courbure" ---
$\frac{1}{2} \times 87 \times 0{,}02^2 = 1{,}74$ %.
--- etape but="L'estimation" ---
$-17{,}06 + 1{,}74 = -15{,}32$ %.
--- apres ---
L'ordinateur a démarré : $-15{,}44$ %. La pente seule se trompait de $1{,}62$ point ; avec la courbure, il reste $0{,}12$.
:::

:::python kp=FIN-203.C3:ordre2 titre="Le même choc, dans les deux sens"
```python
def estime(duration, convexite, pb):
    x = pb / 10000
    pente = -duration * x
    courbure = convexite * x**2 / 2
    total = pente + courbure
    return round(100 * total, 2)

print(estime(6, 40, 100))
print(estime(6, 40, -100))
```
```sortie
-5.8
6.2
```
--- apres ---
$5{,}8$ % de perdus dans un sens, $6{,}2$ % de gagnés dans l'autre, pour le même choc. La convexité penche du bon côté. Un avantage pareil, crois-tu que le marché le laisse traîner gratuitement ? On te posera la question.
:::

:::classer ref=K29 kp=FIN-203.C3:ordre2 titre="Pas de marteau pour une punaise"
Blandine n'aime ni les calculs trop gros, ni les réponses trop courtes. Quatre situations, quatre outils. Choisis à chaque fois le plus simple qui tient la limite d'erreur.
--- apres ---
Cent points de base : la courbure sert. Dix : elle ne se voit pas. Trois cents : même elle ne suffit plus, et une machine recalcule le prix en un instant.
:::

:::carte ref=K30 kp=FIN-203.C3:ordre2 titre="À toi : pente et courbure"
Un titre inconnu, deux nombres sur une fiche, un mouvement de taux. Fais les deux termes séparément. Demande-toi à chaque fois lequel des deux peut changer de signe.
:::

:::recap refs=P5,P6,K27 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K31 kp=FIN-203.C3:ordre2 titre="À toi : sans calculatrice"
Une salle vitrée, deux personnes, aucun ordinateur. La première question sert à voir si les ordres de grandeur te viennent. Annonce la pente, corrige, puis donne des euros.
:::

:::carte ref=K32 kp=FIN-203.C3:ordre2 titre="À toi : l'infini au tableau"
On te tend un feutre. La règle sans bout de Blandine est de retour, et cette fois il faut la démontrer. Bonne nouvelle : le prix d'une rente sans fin tient en quatre signes.
:::

:::carte ref=K33 kp=FIN-203.C3:convexite titre="À toi : trois prix, rien d'autre"
« Je ne vous donne ni le coupon, ni l'échéance. Seulement ce que mon écran affiche. » Il écrit trois nombres et croise les bras.
:::

:::carte ref=K34 kp=FIN-203.C3:dv01 titre="À toi : le DV01 qui grossit tout seul"
« Hier soir, vous étiez sous la limite. Ce matin, vous la dépassez. Vous n'avez rien acheté. » Il a l'air de t'accuser. Trouve ce qui s'est passé pendant la nuit.
:::

:::carte ref=K35 kp=FIN-203.C3:convexite titre="À toi : le cadeau n'existe pas"
Dernière question. Aucun calcul, et c'est la plus difficile. On te propose un titre qui a l'air meilleur dans tous les cas. Cherche qui paie.
:::
