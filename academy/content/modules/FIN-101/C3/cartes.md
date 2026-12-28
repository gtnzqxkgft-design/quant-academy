## Rendement simple et rendement total {#S1}

:::mission ref=K01 kp=FIN-101.C3:composition retour=S7 titre="Trois publicités, un seul bon choix"
Tu as $10\,000$ € à placer. Trois fonds affichent leurs quatre dernières années. Aucun chiffre n'est faux. Choisis au jugé, sans calculer, et indique ta confiance.
--- apres ---
Une moyenne, une monnaie, un dividende : trois chiffres exacts, trois questions à poser. Quand une publicité t'éblouit, demande ce que son chiffre ne dit pas.
:::

:::predire ref=K02 kp=FIN-101.C3:rendement confiance=oui titre="L'écran affiche −5 %"
Tu te réveilles, tu ouvres ton application. Ton action a perdu $3$ € dans la nuit, et personne n'en parle aux informations.
--- apres ---
L'argent a changé de poche. Il était dans la société, il est chez toi. Un écran qui n'affiche que le cours raconte la moitié de l'histoire.
:::

:::carte ref=K03 kp=FIN-101.C3:rendement lire=def-rendement-simple titre="Que gagne chaque euro ?"
Le **rendement simple** compare le gain au prix payé : $r = \dfrac{P_1 - P_0}{P_0} = \dfrac{P_1}{P_0} - 1$. $P_0$ est le prix de départ, $P_1$ le prix d'arrivée. Dis toujours sur quelle durée : $5$ % en un mois et $5$ % en un an n'ont rien à voir.
--- apres ---
Compte maintenant les euros gagnés : $2$, $8$, $21$, $40$. L'ordre est exactement l'inverse. Un gain ne veut rien dire tant qu'on ne sait pas combien il a fallu miser.
:::

:::exemple ref=K04 kp=FIN-101.C3:rendement pourquoi_apres=3 titre="Une action, deux sources de gain"
Exemple fictif. Tu achètes une action $80$ €. Elle te verse $2$ € de dividende. Un an après l'achat, tu la revends $86$ €.
--- etape but="Le cours a monté" ---
$\dfrac{86 - 80}{80} = 0{,}075$, soit $7{,}5$ % : le **rendement de prix**.
--- etape but="La société a versé un dividende" ---
$\dfrac{2}{80} = 0{,}025$, soit $2{,}5$ % : le **rendement du dividende**.
--- etape but="On réunit les deux" ---
$7{,}5 + 2{,}5 = 10$ %. Contrôle : $88$ € en main pour $80$ € misés.
:::

:::carte ref=P1 kp=FIN-101.C3:rendement lire=def-rendement-total titre="À toi : tout compter"
Le **rendement total** réunit le cours et le revenu : $r = \dfrac{P_1 + D - P_0}{P_0}$, où $D$ est le dividende reçu. On le compte une fois, sans frais ni impôt.
:::

:::piege ref=K05 kp=FIN-101.C3:rendement confiance=oui titre="Le chiffre du journal télévisé"
Chaque 31 décembre, un seul nombre résume l'année de la Bourse de Paris. Que compte-t-il, au juste ?
--- apres ---
Avant de comparer deux performances, pose toujours la même question : dividendes compris, ou non ? Relis la publicité de Tortue avec cette question en tête.
:::

## Composer des rendements successifs {#S2}

:::predire ref=K06 kp=FIN-101.C3:composition confiance=oui titre="Une année noire, une année en or"
Deux années de suite sur les marchés américains. Réponds de tête, avant de sortir la calculatrice.
--- apres ---
La hausse affiche un plus grand nombre que la baisse, et elle n'a fait que réparer. Elle travaillait sur un indice déjà réduit. Un pourcentage ne pèse que ce que pèse sa base.
:::

:::manipuler ref=K07 kp=FIN-101.C3:composition modele=fonction famille=trinome a=-0.01 b=0 c=100 x=0 x_min=0 x_max=100 x_pas=5 y_min=0 y_max=100 niveau=64 nom_x=ampleur nom_y="reste de 100 €" unite_x=% unite_y=€ sans=racines,delta,sommet,formule masquer=antecedent titre="Les montagnes russes"
Une année monte, la suivante descend, du **même** pourcentage. Augmente cette ampleur et regarde fondre $100$ €. Arrête-toi à $64$ €.
--- apres ---
Une petite secousse ne coûte presque rien. Une grosse coûte très cher : quand l'ampleur double, la perte est multipliée par quatre. L'agitation, à elle seule, mange de l'argent. La figure trouve aussi $-60$ : baisser d'abord, monter ensuite, donne le même reste.
:::

:::carte ref=K08 kp=FIN-101.C3:composition lire=prop-composition titre="Le rendement du rendement"
$1 + r$ dit par combien ton argent est multiplié : c'est le **rendement brut** (*gross return*). Sur deux périodes de suite, ces nombres se multiplient : $1 + R = (1 + r_1)(1 + r_2)$. En développant, $R = r_1 + r_2 + r_1 r_2$. Le dernier morceau est ce que le premier gain rapporte à son tour. Il devient négatif quand un gain et une perte se suivent.
:::

:::estompe ref=K09 kp=FIN-101.C3:composition montrer=1 parties=b,c titre="Sauver l'objectif"
Suis $100$ € année par année. À la fin, le problème se retourne : tu connais l'arrivée, tu cherches la dernière étape.
--- etape but="Après la première année" ---
$100 \times 1{,}50 = 150$ €.
--- etape but="Après la deuxième" ---
$150 \times 0{,}60 = 90$ €.
--- etape but="Ce que doit faire la troisième" ---
L'objectif est $108$ €. Il faut multiplier par $\dfrac{108}{90} = 1{,}20$ : un rendement de $20$ %.
:::

:::carte ref=P3 kp=FIN-101.C3:composition lire=prop-effacer titre="Remonter du fond de la crise"
Après une baisse $d$, la hausse qui ramène au départ vaut $h = \dfrac{d}{1 - d}$. Données réelles : l'indice américain S&P 500 clôture à $1\,565{,}15$ points le 9 octobre 2007, son plus haut, puis à $676{,}53$ le 9 mars 2009, au pire de la crise.
:::

:::piege ref=K10 kp=FIN-101.C3:composition confiance=oui titre="Le fonds qui double tout"
Un fonds « à levier » (*leveraged fund*) promet deux fois la variation de l'indice, chaque jour. Il tient parole.
--- apres ---
Ces fonds existent vraiment. Doubler chaque jour, ce n'est pas doubler sur la durée : quand un marché s'agite sans aller nulle part, le fonds s'use tout seul. Ce sont tes montagnes russes, en plus hautes.
:::

:::recap refs=P2,K08 kp=FIN-101.C3:composition titre="Sans regarder"
:::

## Annualiser un rendement {#S3}

:::predire ref=K11 kp=FIN-101.C3:annualiser confiance=oui titre="« 10 % par mois, je te montre »"
Un message privé sur un réseau social. Une voiture de sport en photo. Et ce chiffre, présenté comme modeste. Ne juge pas encore : calcule où il mène.
--- apres ---
Au bout de cinq ans, ces $1\,000$ € dépasseraient $300\,000$ €. Personne ne peut promettre cela. Convertir une promesse en taux annuel est un moyen rapide de repérer une arnaque.
:::

:::manipuler ref=K12 kp=FIN-101.C3:annualiser modele=fonction famille=exponentielle u0=100 taux=0.02 taux_min=0.01 taux_max=0.16 taux_pas=0.01 x=4 x_min=0 x_max=4 niveau=136.05 nom_x=durée nom_y="valeur de 100 €" unite_x=ans unite_y=€ sans=formule titre="Quel taux mène là ?"
Un fonds a fini à $136{,}05$ €, la ligne pointillée. Monte le taux annuel jusqu'à ce que la courbe y arrive pile au bout de quatre ans.
--- apres ---
Une seule valeur convient, et ce n'est pas le gain divisé par quatre. Les gains de chaque année travaillent les années suivantes : un taux plus petit suffit donc à arriver au même endroit.
:::

:::carte ref=K13 kp=FIN-101.C3:annualiser lire=def-taux-annuel titre="Le taux annuel moyen"
C'est le taux constant qui mène au même endroit : $r_a = (1 + R)^{1/T} - 1$. $R$ est le rendement sur toute la durée, $T$ le nombre d'années. À la calculatrice, élève $1 + R$ à la puissance $1/T$. En entretien, on dit souvent **CAGR** (*compound annual growth rate*). Essaie sur quatre vraies années.
--- apres ---
Aucune de ces quatre années n'a fait $9{,}47$ % : la première a perdu près de $20$ %, la suivante en a gagné plus de $24$. Le taux annuel moyen résume un trajet. Il ne raconte pas la route, et ne prédit rien.
:::

:::carte ref=P4 kp=FIN-101.C3:annualiser titre="À toi, dans l'autre sens"
Un vendeur te parle en mois, un autre en semestres. Pour les comparer, traduis le premier dans la langue du second.
:::

:::piege ref=K14 kp=FIN-101.C3:annualiser confiance=oui titre="Même moyenne, même argent ?"
Deux fonds affichent la même ligne en gras : « moyenne : $+10$ % par an ».
--- apres ---
À moyenne égale, le fonds régulier finit devant. La moyenne additionne ; ton argent, lui, se multiplie. Face à une « moyenne », comme celle de Volcan, demande la suite : année par année, ça donne quoi ?
:::

## La base 100 et la lecture d'un graphique {#S4}

:::predire ref=K15 kp=FIN-101.C3:base-100 confiance=oui titre="Deux courbes sur le même écran"
Tu veux voir qui a été le meilleur. Tu superposes les deux courbes, telles quelles.
--- apres ---
L'écran compare des prix, alors que tu veux comparer des parcours. Il faut d'abord donner à tout le monde la même ligne de départ.
:::

:::carte ref=K16 kp=FIN-101.C3:base-100 lire=def-base-100 figure=base-100 titre="Tout le monde part de 100"
On divise chaque valeur par la première, puis on multiplie par $100$ : $B_t = 100 \times \dfrac{V_t}{V_0}$. C'est la **base 100**. Une courbe à $130$ a gagné $30$ % depuis le départ. Le prix d'une part, lui, a disparu du graphique.
:::

:::carte ref=P5 kp=FIN-101.C3:base-100 lire=prop-base-100 titre="Entre deux dates quelconques"
Entre deux dates $u$ et $t$, le rendement vaut $\dfrac{B_t}{B_u} - 1$, comme avec des prix. La date où la courbe valait $100$ n'y change rien : ce facteur commun se simplifie.
:::

:::classer ref=K17 kp=FIN-101.C3:base-100 figure=trois-pubs titre="Le graphique du magazine"
Voici tes trois fonds, tracés sans erreur de calcul. Tu vis en euros. Chaque courbe montre-t-elle ce que tu aurais vraiment gagné ?
--- apres ---
Un graphique en base 100 a deux petites lignes à lire avant les courbes : dividendes compris ou non, et dans quelle monnaie. Il te reste à savoir de combien corriger la monnaie. C'est la section suivante.
:::

## L'effet de la devise {#S5}

:::predire ref=K18 kp=FIN-101.C3:devise confiance=oui titre="Un compte qui dort"
Tu rentres d'un stage aux États-Unis et tu laisses tes dollars là-bas. Aucun mouvement sur le compte. Es-tu plus riche, plus pauvre, ou ni l'un ni l'autre ?
--- apres ---
Les dollars dorment, leur valeur en euros bouge. Acheter une action américaine, c'est donc faire deux placements d'un coup : l'action, et le dollar.
:::

:::manipuler ref=K19 kp=FIN-101.C3:devise modele=fonction famille=affine m=1600 p=0 niveau=1000 x=0.5 x_min=0.5 x_max=1.1 x_pas=0.025 nom_x="valeur d'un dollar" nom_y="ton placement" unite_x=€ unite_y=€ sans=racines,formule masquer=antecedent titre="Jusqu'où le dollar peut-il tomber ?"
Un dollar valait $1$ €. Tu as échangé $1\,000$ € contre $1\,000$ dollars, et ton placement en vaut $1\,600$ aujourd'hui. Mais le dollar est tombé à $0{,}50$ €. Fais-le remonter jusqu'à retrouver ta mise.
--- apres ---
Un gain de $60$ % en dollars, effacé par un dollar qui perd $37{,}5$ %. C'est la règle de la crise de 2008, à l'envers : tout se multiplie, même les monnaies.
:::

:::carte ref=P6 kp=FIN-101.C3:devise lire=prop-devise titre="Deux placements, une formule"
$1 + r_{\text{EUR}} = \dfrac{1 + r_{\text{USD}}}{1 + s}$. $r_{\text{USD}}$ : le rendement en dollars. $s$ : la variation du cours EUR/USD, c'est-à-dire du nombre de dollars pour **un euro**. Quand l'euro monte, il faut plus de dollars pour en racheter un.
:::

:::estompe ref=K20 kp=FIN-101.C3:devise montrer=1 parties=b,c titre="L'année 2025, vue d'Europe"
L'actif monte, l'euro aussi. Suis $1\,000$ € à l'aller, puis au retour. La première conversion est faite.
--- etape but="Acheter des dollars" ---
$1\,000 \times 1{,}0406 = 1\,040{,}60$ dollars.
--- etape but="Laisser le fonds travailler" ---
$1\,040{,}60 \times 1{,}1772 \approx 1\,225$ dollars.
--- etape but="Revenir en euros" ---
$\dfrac{1\,225}{1{,}1747} \approx 1\,042{,}8$ € : un rendement de $4{,}28$ %. La hausse de l'euro a mangé les trois quarts du gain.
:::

:::piege ref=K21 kp=FIN-101.C3:devise confiance=oui titre="Coté à Paris, donc sans risque de change ?"
Un ami achète un fonds d'actions américaines à la Bourse de Paris. L'étiquette est en euros. Il se croit à l'abri du dollar.
--- apres ---
La monnaie de l'étiquette ne compte pas ; celle de ce que le fonds possède, oui. Certains fonds se protègent du change : on parle de **couverture de change** (*currency hedging*). Elle a en général un coût.
:::

:::recap refs=E02,K12,K18 kp=FIN-101.C3:devise titre="Trois sections, trois calculs"
:::

## Moyenne et écart-type d'une série de rendements {#S6}

:::predire ref=K22 kp=FIN-101.C3:dispersion confiance=oui titre="Mesurer l'agitation, premier essai"
Tu sais maintenant que l'agitation coûte de l'argent. Reste à la mesurer. Un étudiant a une idée simple : additionner les écarts à la moyenne. Essaie-la.
--- apres ---
L'outil est cassé, et il le serait pour n'importe quel fonds : au-dessus et au-dessous de la moyenne, les écarts se compensent toujours. Il faut empêcher les signes de s'annuler.
:::

:::carte ref=K23 kp=FIN-101.C3:dispersion lire=def-ecart-type figure=ecarts titre="Mettre les écarts au carré"
Un carré n'est jamais négatif. On additionne donc les **carrés** des écarts, on divise par $n - 1$, on prend la racine : $s = \sqrt{\dfrac{1}{n - 1} \displaystyle\sum_{i=1}^{n} (r_i - \bar r)^2}$. C'est l'**écart-type**, dit « empirique » car il sort de données observées. $\bar r$ est la moyenne, $\sum$ veut dire « additionne ».
--- apres ---
L'écart-type mesure l'agitation, pas la performance : un fonds qui perd $1$ % chaque mois, sans exception, a un écart-type nul.

Pourquoi $n - 1$ ? Les écarts s'annulent. Sur cinq mois, dès que tu en connais quatre, le dernier est forcé : seuls $n - 1$ écarts t'apprennent quelque chose.
:::

:::exemple ref=K24 kp=FIN-101.C3:dispersion pourquoi_apres=4 titre="Cinq mois, quatre gestes"
Exemple fictif. Les cinq mois de la figure précédente, en % : $-2$ ; $4$ ; $1$ ; $4$ ; $-2$.
--- etape but="La moyenne" ---
$\dfrac{-2 + 4 + 1 + 4 - 2}{5} = 1$.
--- etape but="Les écarts" ---
$-3$ ; $3$ ; $0$ ; $3$ ; $-3$. Leur somme est nulle : le calcul est bien parti.
--- etape but="Les carrés, additionnés" ---
$9 + 9 + 0 + 9 + 9 = 36$.
--- etape but="Diviser, puis la racine" ---
$\dfrac{36}{5 - 1} = 9$, et $\sqrt{9} = 3$ : un mois ordinaire s'écarte d'environ $3$ points. La moyenne, tirée de ces mêmes mois, leur colle un peu trop : diviser par $4$ compense.
:::

:::carte ref=P7 kp=FIN-101.C3:dispersion titre="À toi, sur trois mois"
Même recette, sans aide. Vérifie que tes écarts s'annulent avant de les mettre au carré : c'est un contrôle gratuit.
:::

:::carte ref=K25 kp=FIN-101.C3:dispersion lire=def-volatilite titre="De la séance à l'année"
En finance, l'écart-type des rendements s'appelle la **volatilité**. D'une séance à une année, on multiplie par $\sqrt{252}$ : environ $252$ séances par an. Pourquoi la racine ? Parce que des hausses et des baisses se compensent en route. La règle suppose des séances indépendantes : c'est un usage commode, pas une loi.
--- apres ---
De tête, remplace $\sqrt{252} \approx 15{,}87$ par $16$. Ce raccourci te servira face à un recruteur, dans un sens comme dans l'autre.
:::

:::piege ref=K26 kp=FIN-101.C3:dispersion confiance=oui titre="Le jour où tout a explosé"
« L'écart-type est d'environ $1{,}2$ % par séance. Une séance à $+10$ %, c'est impossible. » Compare cette phrase à une vraie journée.
--- apres ---
Quelques jours plus tôt, le 4 avril, le même fonds avait perdu $5{,}85$ %. L'écart-type décrit les jours ordinaires. Il se tait sur les autres, et ce sont eux qui ruinent. Tout un métier, la gestion des risques, commence là.
:::

:::recap refs=K07,K16,K19 kp=FIN-101.C3:dispersion titre="Avant l'entretien"
:::

## Comme en entretien {#S7}

:::carte ref=K27 kp=FIN-101.C3:annualiser titre="« Plus dix en moyenne »"
Le gérant sourit. Le recruteur te tend ses trois années et te demande ce qu'a gagné le client.
:::

:::carte ref=K28 kp=FIN-101.C3:dispersion titre="Sans calculatrice, vite"
Question classique d'entretien en salle de marché. On ne juge pas la troisième décimale, mais le chemin.
:::

:::carte ref=K29 kp=FIN-101.C3:base-100 titre="« Nous avons doublé »"
Un graphique exact, une date de départ bien choisie. Déplace le point de départ et regarde ce que devient la promesse.
:::

:::carte ref=K30 kp=FIN-101.C3:composition titre="Un pari qui a l'air gagnant"
Une bonne année rapporte plus qu'une mauvaise ne coûte, en pourcentage. Alors, on joue ?
:::

:::carte ref=K31 kp=FIN-101.C3:composition titre="Le fonds gagne, ses clients perdent"
Le gérant montre une hausse. Ses clients, eux, comptent leurs pertes. Personne ne ment : explique au recruteur comment c'est possible.
--- apres ---
Tu sais maintenant interroger un chiffre exact : dividendes compris ? sur quelle durée ? dans quelle monnaie ? depuis quelle date ? avec quelle agitation ? Reprends les trois publicités du début avec ces cinq questions.
:::
