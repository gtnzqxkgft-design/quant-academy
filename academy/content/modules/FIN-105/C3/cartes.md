## Le taux caché dans un prix {#S1}

:::mission ref=K01 kp=FIN-105.C3:duration retour=S6 titre="18 heures, une seule vente"
8 h 30, chez l'assureur Brumevent. Demain, la banque centrale parle, et beaucoup attendent une hausse des taux. Ton écran montre deux lignes de même valeur. Ta gérante te laisse en vendre **une seule**, avant $18$ h. Réponds au jugé, même pour le montant.
--- apres ---
L'échéance ne suffit pas à dire le risque. Ce qui compte, c'est l'attente moyenne de l'argent : plus elle est longue, plus le prix recule quand le taux monte.
:::

:::predire ref=K02 kp=FIN-105.C3:rendement confiance=oui titre="9 h : « Et celle-là, elle rapporte combien ? »"
Ta gérante pose une annonce sur ton bureau. Une compagnie de trains rembourse $100$ dans cinq ans et verse $2$ par an en attendant. Prix du jour : $94{,}10$.
--- apres ---
Deux gains se cachent dans ce titre : les $2$ de chaque année, et l'écart entre le prix payé et les $100$ rendus. Le rendement courant ne voit que le premier. Le compter en entier chaque année, c'est le compter cinq fois.
:::

:::carte ref=K03 kp=FIN-105.C3:rendement titre="9 h 05 : « Essaie quatre »"
Personne ne connaît la formule. Un collègue lance un nombre : « Essaie $4$ %. » L'idée est bonne : au bon taux, la valeur d'aujourd'hui des paiements doit tomber pile sur le prix de l'annonce. Une obligation vaut une rente de coupons, plus un remboursement, ramenés à aujourd'hui.
:::

:::carte ref=K04 kp=FIN-105.C3:rendement lire=def-rendement titre="Le taux unique qui explique le prix"
Le **rendement actuariel**, noté $y$ (en anglais *yield to maturity*), est le taux unique qui, appliqué à **tous** les paiements promis, redonne le prix d'aujourd'hui. Écris-le comme une équation : à gauche ce que tu paies, à droite ce que tu reçois, ramené à aujourd'hui.
:::

:::exemple ref=K05 kp=FIN-105.C3:rendement pourquoi_apres=2 titre="Un seul paiement : la formule existe"
Un zéro-coupon à quatre ans coûte $87$ et rend $100$. Quel est son rendement ?
--- etape but="Écrire le prix comme une valeur actuelle" ---
$87 = \dfrac{100}{(1+y)^4}$ : un seul paiement, un seul voyage de quatre ans.
--- etape but="Isoler le voyage" ---
$(1+y)^4 = \dfrac{100}{87} \approx 1{,}1494$.
--- etape but="Défaire la puissance quatre" ---
$1 + y = 1{,}1494^{1/4} \approx 1{,}0354$, donc $y \approx 3{,}54$ %.
:::

:::carte ref=K06/1 kp=FIN-105.C3:rendement titre="À toi : un autre titre sans coupon"
Même geste, sans les étapes. Garde tous les chiffres de ta calculatrice jusqu'à la fin.
:::

:::classer ref=K07 kp=FIN-105.C3:rendement titre="Au-dessus ou en dessous du coupon ?"
Tu peux situer un rendement sans rien calculer. Demande-toi seulement ce que devient l'écart entre le prix payé et les $100$ rendus : un gain, ou une perte ?
--- apres ---
Payer plus que $100$ mange une part des coupons : le rendement passe sous le taux nominal. Payer moins ajoute un gain : il passe au-dessus.
:::

:::piege ref=K08 kp=FIN-105.C3:rendement confiance=oui titre="« 3,5 %, c'est écrit »"
Un ami achète un titre qui affiche $3{,}5$ % de rendement actuariel. Il compte déjà ses gains.
--- apres ---
Le rendement actuariel est un calcul du jour, pas une promesse. Il suppose que tout est payé, que l'on garde jusqu'au bout et, pour que le capital grandisse à ce rythme, que chaque coupon est replacé au même taux.
:::

## Le cerner de moitié en moitié {#S2}

:::predire ref=K09 kp=FIN-105.C3:dichotomie confiance=oui titre="10 h : quatre cents essais ?"
Retour aux trains. Avec cinq paiements, aucune formule simple n'isole $y$. On tâtonne donc. Ton stagiaire propose d'essayer tous les taux de $2$ à $6$ %, centième par centième. Tu le regardes avec tendresse.
--- apres ---
Un essai au milieu élimine la moitié de ce qui reste. $400$ centièmes deviennent $200$, puis $100$, puis $50$. À la neuvième coupe, il en reste moins d'un.
:::

:::manipuler modele=secante lettre=r f="2/(1+r/100)+2/(1+r/100)^2+2/(1+r/100)^3+2/(1+r/100)^4+102/(1+r/100)^5" a=2 a_min=2 a_max=5.5 a_pas=0.5 h=4 h_crans=0.5,1,2,4 x_min=0 x_max=10 y_min=60 y_max=120 sans=derivee,formule masquer=taux nom_x="taux essayé en %" nom_y="prix" ref=K10 kp=FIN-105.C3:dichotomie titre="10 h 10 : coince le taux"
$a$ est le bord bas de ta recherche, $a + h$ le bord haut ; $f(a)$ et $f(a + h)$ sont les prix à ces deux taux. Resserre l'intervalle jusqu'à un demi-point, en gardant $94{,}10$ **entre** les deux prix affichés.
--- apres ---
Tu n'as pas trouvé le taux, tu l'as **enfermé**. C'est assez pour continuer : il suffit de resserrer. (Sur la figure, « taux d'accroissement » : ce que le prix change, en moyenne, par point de taux.)
:::

:::carte ref=K11 kp=FIN-105.C3:dichotomie lire=def-dichotomie figure=moities titre="Couper, garder, recommencer"
La **dichotomie** : enferme le taux entre deux bords, essaie le milieu, compare le prix obtenu au prix du marché, garde la moitié où le taux se cache, recommence. Tout se joue sur un mot : quelle moitié ?
--- apres ---
Prix calculé trop **haut** : le taux essayé est trop **bas**, on garde la moitié du haut. Le prix et le taux tirent toujours en sens contraire.
:::

:::estompe ref=K12 kp=FIN-105.C3:dichotomie montrer=1 titre="Encore deux tours, et l'arrivée"
Le titre cote toujours $94{,}10$. On repart de l'intervalle de $3{,}25$ à $3{,}5$ %.
--- etape but="Essayer le milieu" ---
À $3{,}375$ %, le prix vaut $93{,}77$ : trop bas. On garde de $3{,}25$ à $3{,}375$ %.
--- etape but="Trouver le milieu suivant" ---
$\dfrac{3{,}25 + 3{,}375}{2} = 3{,}3125$ %.
--- etape but="Choisir la moitié" ---
À ce taux, le prix vaut $94{,}04$ : encore trop bas, donc taux encore trop haut. On garde le bas.
--- etape but="S'arrêter" ---
Au neuvième tour, il reste de $3{,}297$ à $3{,}305$ % : le rendement est de $3{,}30$ %.
:::

:::python kp=FIN-105.C3:dichotomie titre="La machine refait tes trois premiers tours"
```python
# p(r) : le prix au taux r
def p(r):
    q = 1 / (1 + r / 100)
    s = q + q**2 + q**3
    s = s + q**4 + q**5
    return 2 * s + 100 * q**5

# déjà vu : p(4) = 91.10
# p(3) = 95.42, p(3.5) = 93.23
cote = 94.10
bas, haut = 2.0, 6.0

# trois tours
for tour in range(3):
    m = (bas + haut) / 2
    # prix calculé trop haut ?
    if p(m) > cote:
        bas = m
    else:
        haut = m
    print(bas, haut)
```
```sortie
2.0 4.0
3.0 4.0
3.0 3.5
```
--- apres ---
Remplace `range(3)` par `range(9)` : la boucle s'arrête entre $3{,}297$ et $3{,}305$ %. Un logiciel qui affiche un rendement fait cela, ou une variante plus rapide.
:::

:::piege ref=K13 kp=FIN-105.C3:dichotomie confiance=oui titre="10 h 40 : le stagiaire trouve 6 %"
Il a recopié le programme à la main, avec neuf tours. Il annonce un rendement entre $5{,}99$ et $6$ %, très fier de sa précision.
--- apres ---
Un résultat collé à un bord de départ est suspect : la moitié gardée était la mauvaise à chaque tour. Le contrôle prend dix secondes : à $6$ %, ce titre vaudrait $83{,}15$, pas $94{,}10$.
:::

:::recap kp=FIN-105.C3:dichotomie refs=K06,K37,P2 titre="Avant de déjeuner, sans regarder"
:::

## Pourquoi la courbe descend, et se creuse {#S3}

:::predire ref=K14 kp=FIN-105.C3:relation confiance=oui titre="14 h : l'écran passe au rouge"
Une rumeur court avant l'annonce de demain. En dix minutes, le taux exigé monte de $0{,}2$ point sur les vingt obligations de ton écran.
--- apres ---
Vingt titres, vingt baisses, aucune exception. Quand un fait n'a pas d'exception, c'est qu'il a une preuve. La tienne tient en cinq maillons.
:::

:::carte ref=K15 kp=FIN-105.C3:relation lire=prop-relation titre="La preuve est en morceaux"
Quand le taux exigé monte, le prix d'une obligation **descend**. Voici la preuve, dans le désordre. $F_t$ est le paiement promis dans $t$ années : il est positif et ne change pas.
--- apres ---
Le dernier maillon rassure pour ce matin : un prix ne vient que d'**un seul** taux. La recherche par moitiés ne pouvait pas tomber sur un autre.
:::

:::predire ref=K16 kp=FIN-105.C3:relation confiance=oui titre="14 h 20 : le plus long du portefeuille"
Trente ans, coupon de $4$ %, au pair. Deux points de hausse lui coûteraient $27{,}53$. Ta gérante préfère rêver : « Et si les taux baissaient de deux points ? »
--- apres ---
La hausse et la baisse ne se répondent pas. Reste à mesurer de combien.
:::

:::manipuler modele=secante lettre=r f="4*(1-(1+r/100)^(-30))/(r/100)+100*(1+r/100)^(-30)" a=4 h=1 h_crans=-3,-2,-1,1,2,3 x_min=0.5 x_max=8 sans=derivee,formule masquer=taux nom_x="taux exigé en %" nom_y="prix" ref=K17 kp=FIN-105.C3:relation titre="De combien, exactement ?"
Le titre à trente ans, au pair à $4$ %. $h$ est l'écart de taux, $f(a + h)$ le prix obtenu. Descends de deux points, note le prix, puis monte de deux points.
--- apres ---
La courbe est plus raide à gauche qu'à droite : elle se **creuse**. (« Taux d'accroissement », sur la figure : ce que le prix change, en moyenne, par point de taux.)
:::

:::carte ref=K18 kp=FIN-105.C3:relation lire=def-courbure figure=courbes-courte-longue titre="Pile ou face sur les taux"
Cette forme creusée s'appelle la **courbure**. Elle se voit bien sur un titre long, à peine sur un court. Elle joue pour celui qui détient le titre : c'est le moment de le vérifier, avec une pièce de monnaie.
--- apres ---
Le taux moyen n'a pas bougé, et le prix moyen dépasse pourtant $100$. Ce cadeau n'est pas gratuit : les acheteurs connaissent la courbure, et ils la paient déjà en partie dans le prix.
:::

:::recap kp=FIN-105.C3:relation refs=P1,P3 titre="Prix et taux, sans regarder"
:::

## Combien perd-on demain ? {#S4}

:::predire ref=K19 kp=FIN-105.C3:recalcul confiance=oui titre="16 h : « Un point de plus, un pour cent de moins ? »"
Le directeur financier passe la tête par la porte. Il a deux minutes et il veut un ordre de grandeur.
--- apres ---
Un taux se paie **chaque année**. Le remboursement de la dixième année est divisé dix fois par $1{,}05$ au lieu de $1{,}04$ : il encaisse la hausse dix fois.
:::

:::exemple ref=K20 kp=FIN-105.C3:recalcul pourquoi_apres=1 titre="Recalculer, tout simplement"
Un titre à cinq ans, coupon de $4$ %, au pair. Le taux exigé passe de $4$ à $5$ %. De combien baisse-t-il ?
--- etape but="Reprendre les mêmes paiements" ---
$4$ par an pendant cinq ans, puis $100$ : ils ne bougent pas.
--- etape but="Les ramener à aujourd'hui, au nouveau taux" ---
$4 \times 4{,}3295 + 100 \times 0{,}78353 \approx 95{,}67$.
--- etape but="Comparer au prix de départ" ---
$\dfrac{95{,}67}{100} - 1 = -4{,}33$ %.
:::

:::carte ref=K21 kp=FIN-105.C3:recalcul titre="À toi : un titre qui n'est pas au pair"
Attention à la dernière étape. Le titre ne vaut pas $100$ au départ, et ta gérante veut un pourcentage de **ce qu'elle a** aujourd'hui.
:::

:::carte ref=K22 kp=FIN-105.C3:recalcul lire=def-point-de-base titre="L'unité de la salle"
Au bureau, personne ne dit « zéro virgule vingt-cinq point ». On dit « vingt-cinq **points de base** » (en anglais, *basis points*). Un point de base vaut $0{,}01$ point de pourcentage. On calcule la perte d'une ligne pour **un** point de base, puis on multiplie, tant que le choc reste petit.
:::

:::piege ref=K23 kp=FIN-105.C3:recalcul confiance=oui titre="Trois fois plus loin, trois fois plus mal ?"
Le directeur a noté ton chiffre pour dix ans. Il le multiplie par trois pour la ligne à trente ans, et te demande si c'est bon.
--- apres ---
Un paiement lointain est très sensible, mais il pèse peu. À $4$ %, les $100$ de la trentième année ne valent que $30{,}83$ aujourd'hui.
:::

:::carte ref=K24 kp=FIN-105.C3:recalcul titre="16 h 40 : le podium des fragiles"
Le taux exigé de cinq titres passera de $4$ à $5$ %. Classe-les de tête, avant tout calcul. Une seule information ne suffit pas : regarde la date de fin, puis ce qui arrive avant.
--- apres ---
À dix ans, le coupon départage. Celui qui reçoit beaucoup avant la fin perd moins. Recevoir **tôt** protège : reste à mesurer ce « tôt ».
:::

## La date moyenne de ton argent {#S5}

:::predire ref=K25 kp=FIN-105.C3:duration confiance=oui titre="17 h : quand es-tu payé, en moyenne ?"
Un titre à trois ans verse $6$, puis $6$, puis $106$. L'argent arrive à trois dates. S'il fallait n'en garder qu'une ?
--- apres ---
Le milieu du calendrier ne dit rien : presque tout l'argent arrive à la fin. Il faut peser chaque date par ce qu'elle apporte.
:::

:::pont ref=K26/1 kp=FIN-105.C3:duration domaine=physique titre="Où poser le doigt sous la règle ?"
Tu as déjà fait ce calcul, avec des kilos. Une règle légère porte trois poids. Tu cherches le point où elle tient en équilibre sur un doigt.
--- apres ---
Poids fois position, additionnés, puis divisés par le poids total. Remplace les graduations par des années et les kilos par des euros d'aujourd'hui : tu tiens la mesure qui manquait.
:::

:::carte ref=K27 kp=FIN-105.C3:duration lire=def-duration figure=balance-duration titre="La duration de Macaulay"
La **duration**, notée $D$, est la date moyenne des paiements, chaque date étant pesée par la **valeur actuelle** de ce qu'elle apporte. Elle se compte en années. Voici le titre à trois ans, au taux exigé de $4$ %. Quel poids a la dernière date ?
:::

:::estompe ref=K28 kp=FIN-105.C3:duration montrer=1 titre="Trouver le point d'équilibre"
Le même titre à trois ans. Les poids sont prêts.
--- etape but="Peser chaque date" ---
Valeurs actuelles : $5{,}77$ dans un an ; $5{,}55$ dans deux ans ; $94{,}23$ dans trois ans. En tout : $105{,}55$, le prix.
--- etape but="Multiplier chaque date par son poids" ---
$1 \times 5{,}77 + 2 \times 5{,}55 + 3 \times 94{,}23 = 299{,}56$.
--- etape but="Diviser par le poids total" ---
$D = \dfrac{299{,}56}{105{,}55} \approx 2{,}84$ ans : un peu avant la fin, à cause des coupons.
:::

:::classer ref=K29 kp=FIN-105.C3:duration titre="Avant, après, ou au même endroit ?"
Pense à la règle et à ses poids. Quand on change une chose, où va le point d'équilibre ?
--- apres ---
Un zéro-coupon n'a qu'un poids : l'équilibre est dessous, quel que soit le taux. C'est le seul titre dont la duration égale l'échéance.
:::

:::estompe ref=K30 kp=FIN-105.C3:approximation montrer=0 titre="17 h 20 : de la date à la perte"
**L'idée** : une hausse de taux frappe chaque paiement autant de fois qu'il y a d'années à attendre. Suis $1 + r$, qui passe de $1{,}04$ à $1{,}05$.
--- etape but="Mesurer le coup d'une année" ---
$\dfrac{1{,}05}{1{,}04} - 1 \approx 0{,}96$ %. C'est $\dfrac{0{,}01}{1{,}04}$, la hausse rapportée à $1 + r$.
--- etape but="Compter les coups d'un paiement" ---
Dans deux ans, deux coups : environ $2 \times 0{,}96 = 1{,}92$ %.
--- etape but="Passer à la moyenne" ---
Les paiements sont à $8{,}44$ ans en moyenne : environ $8{,}44 \times 0{,}96 = 8{,}1$ %. Le recalcul donnait $7{,}72$ %.
:::

:::carte ref=K31 kp=FIN-105.C3:approximation lire=prop-approx titre="Une ligne, et tu as la perte"
$$\frac{\Delta P}{P} \approx -D \times \frac{\Delta r}{1+r}$$
$\frac{\Delta P}{P}$ est la variation du prix, en proportion. $\Delta r$ est le choc de taux, en **décimal** : un point s'écrit $0{,}01$. Le signe moins rappelle que prix et taux vont en sens contraire.
:::

:::piege ref=K32 kp=FIN-105.C3:approximation confiance=oui titre="Perdre cent quatre pour cent"
Le stagiaire teste un scénario catastrophe : six points de hausse d'un coup. Sa formule répond que le titre à trente ans perd $104$ % de sa valeur.
--- apres ---
La formule remplace une courbe par une droite. Tout près, on ne voit pas la différence. Loin, la droite passe sous zéro, et la courbe jamais. Petit choc : estime. Grand choc : recalcule.
:::

:::recap kp=FIN-105.C3:duration refs=P4,P5,P6 titre="Trois chiffres pour la gérante"
:::

## Comme en entretien {#S6}

:::carte ref=K33 kp=FIN-105.C3:approximation titre="17 h 40 : de tête"
Le téléphone sonne. Pas de calculatrice, dix secondes. On te donne une taille, une duration, un choc.
:::

:::carte ref=K34 kp=FIN-105.C3:approximation titre="Un titre qui ne finit jamais"
Certains titres versent un coupon sans date de fin. Combien d'années faut-il attendre son argent, en moyenne, quand il n'y a pas de fin ?
:::

:::carte ref=K35 kp=FIN-105.C3:rendement confiance=oui titre="Les coupons dans un tiroir"
Un client a tenu son titre jusqu'au bout. Tout a été payé, à l'heure. Il jure pourtant qu'on lui a menti sur le rendement.
:::

:::carte ref=K36 kp=FIN-105.C3:duration confiance=oui titre="17 h 50 : deux portefeuilles, une duration"
Même valeur, même duration, même taux exigé partout. L'un attend tout au même jour, l'autre est écartelé entre bientôt et très tard. Le recruteur sourit : « Alors, c'est pareil ? »
:::
