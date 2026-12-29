## Combien, et quand ? {#S1}

:::mission ref=K01/1 kp=QUANT-404.C3:retour retour=S6 titre="L'écart vaut 10 €. Et demain ?"
Il garde 80 % de sa valeur, plus une secousse imprévisible.
--- apres ---
Un modèle tout simple décrit un écart qui revient : chaque jour, il garde une part de sa distance à la moyenne. Cette part donne la vitesse, donc le temps d'attente.
:::

:::predire ref=K02 kp=QUANT-404.C3:regle titre="Un grand écart, très lent"
Compte aussi ce que coûte l'attente.
--- apres ---
Un écart se juge avec trois nombres : sa taille, sa vitesse, et le coût pour en profiter.
:::

## Prévoir le retour {#S2}

:::predire ref=K03 kp=QUANT-404.C3:retour titre="95 % ou 50 % ?"
Imagine les deux écarts dans deux jours.
--- apres ---
La part gardée s'écrit $\varphi$ (« phi »). Proche de 0 : retour rapide. Proche de 1 : retour très lent.
:::

:::estompe ref=K04 kp=QUANT-404.C3:retour montrer=0 titre="Demain, pas à pas"
**L'idée** : c'est la distance à la moyenne qui rétrécit.
--- etape but="La distance" ---
Écart moins moyenne.
--- etape but="La distance de demain" ---
On n'en garde qu'une part.
--- etape but="L'écart de demain" ---
On rajoute la moyenne.
:::

:::carte ref=K05 kp=QUANT-404.C3:retour titre="Plusieurs jours d'un coup"
La même règle, dans une boucle.
:::

:::carte ref=K06 kp=QUANT-404.C3:retour lire=def-ou titre="Et si on gardait tout ?"
Remplace $\varphi$ par 1 dans la formule.
:::

:::piege ref=K07 kp=QUANT-404.C3:retour confiance=oui titre="Il va baisser, c'est sûr ?"
Compare le retour attendu au hasard d'une journée.
--- apres ---
Combien de fois la baisse a-t-elle lieu ? Un peu plus d'une fois sur deux, souvent. L'avantage est petit : il faut le répéter beaucoup.
:::

:::recap refs=P1,K08/1 kp=QUANT-404.C3:retour titre="Deux prévisions"
:::

## La demi-vie {#S3}

:::predire ref=K09 kp=QUANT-404.C3:demivie figure=demivie titre="Dix jours, puis dix jours"
À chaque palier, une moitié s'en va.
--- apres ---
**Demi-vie** : le temps qu'il faut pour que l'écart perde, en moyenne, la moitié de sa distance.
:::

:::estompe ref=K10 kp=QUANT-404.C3:demivie montrer=0 titre="La moitié de ce qui reste"
**L'idée** : on divise, on ne soustrait pas.
--- etape but="Une demi-vie" ---
Divise par deux.
--- etape but="Trois demi-vies" ---
Divise trois fois.
--- etape but="Le bout du chemin" ---
Peut-on atteindre zéro en divisant ?
:::

:::manipuler ref=K32 kp=QUANT-404.C3:demivie modele=fonction famille=exponentielle u0=40 taux=-0.25 x=0 x_min=0 x_max=14 x_pas=1 niveau=10 y_min=0 y_max=44 nom_x="jours" nom_y="écart" unite_y=€ lettre=t sans=formule masquer=antecedent titre="Passer sous 10 €"
Avance jour par jour.
:::

:::carte ref=K11 kp=QUANT-404.C3:demivie lire=prop-demivie titre="La demi-vie en une ligne"
Deux logarithmes suffisent.
:::

:::piege ref=K12 kp=QUANT-404.C3:demivie confiance=oui titre="7 % par jour, donc 7 jours ?"
La perte rétrécit avec l'écart.
--- apres ---
7 % de quoi ? De ce qui reste. La perte du dixième jour est deux fois plus petite que celle du premier.
:::

:::recap refs=P2,K14/1 kp=QUANT-404.C3:demivie titre="Compter les moitiés"
:::

## Rare, ou ordinaire ? {#S4}

:::predire ref=K15 kp=QUANT-404.C3:score titre="6 €, deux histoires"
Tout dépend de l'agitation habituelle.
--- apres ---
**Score z** : la distance à la moyenne, comptée en écarts-types.
:::

:::exemple ref=K20/1 kp=QUANT-404.C3:score pourquoi_apres=1 titre="Un score en deux temps"
Moyenne 7, écart-type 2, écart d'aujourd'hui 13. Quel score ?
--- etape but="La distance" ---
$13 - 7 = 6$.
--- etape but="En écarts-types" ---
$6 \div 2 = 3$.
:::

:::estompe ref=K16 kp=QUANT-404.C3:score montrer=0 titre="À toi de mesurer"
**L'idée** : centrer, réduire, puis décider.
--- etape but="Centrer" ---
Retire la moyenne.
--- etape but="Réduire" ---
Divise par l'écart-type.
--- etape but="Lire" ---
Loin de zéro : rare.
:::

:::carte ref=K17 kp=QUANT-404.C3:score titre="Le score du jour"
Quels jours servent à dire ce qui est habituel ?
:::

:::carte ref=K18 kp=QUANT-404.C3:score lire=prop-longterme titre="Plus agité que sa secousse"
Une secousse ne disparaît pas en un jour.
:::

:::piege ref=K19 kp=QUANT-404.C3:score confiance=oui titre="Un score qui se calme"
La règle du mètre s'allonge avec l'écart.
--- apres ---
Qu'est-ce qui a bougé : l'écart, ou la mesure ? La mesure. Un score peut revenir à zéro pendant que la perte reste entière.
:::

:::recap refs=P3,K20/2 kp=QUANT-404.C3:score titre="Deux scores"
:::

## Entrer, sortir {#S5}

:::predire ref=K21 kp=QUANT-404.C3:regle figure=seuils titre="Score +2 : que fais-tu ?"
La ligne du haut est l'entrée, celle du milieu la sortie.
--- apres ---
On vend ce qui est trop haut, on achète ce qui est trop bas, et on attend le retour.
:::

:::estompe ref=K22 kp=QUANT-404.C3:regle montrer=0 titre="Le gain d'un aller-retour"
**L'idée** : un mouvement en écarts-types, traduit en euros.
--- etape but="Le mouvement" ---
De l'entrée à la sortie.
--- etape but="En euros" ---
Fois l'écart-type.
--- etape but="Après les coûts" ---
Quatre ordres : deux actions, à l'aller et au retour.
:::

:::carte ref=K23 kp=QUANT-404.C3:regle titre="Deux seuils, une mémoire"
La position d'hier compte aussi.
:::

:::piege ref=K24 kp=QUANT-404.C3:regle confiance=oui titre="Doubler quand ça s'écarte"
Le modèle dit oui. Et s'il se trompe ?
--- apres ---
Comment distinguer un écart plus rare d'une relation cassée ? Le score ne le dit pas. D'où une perte maximale et une durée limite, fixées **avant** d'entrer.
:::

:::carte ref=K29 kp=QUANT-404.C3:regle lire=met-regle titre="Le retour se fait attendre"
Compte les demi-vies écoulées.
:::

:::recap refs=P4,K25/1 kp=QUANT-404.C3:regle titre="Deux gains espérés"
:::

## Comme un quant {#S6}

:::carte ref=K26/1 kp=QUANT-404.C3:retour titre="Le gain d'une seule journée"
Petit, face au hasard du jour.
:::

:::carte ref=K13 kp=QUANT-404.C3:demivie titre="Une demi-vie mesurée trop vite"
Combien de retours complets dans les données ?
:::

:::carte ref=K27/1 kp=QUANT-404.C3:demivie titre="Rapide ou lent, même gain"
Compte les occasions d'une année.
:::

:::carte ref=K28 kp=QUANT-404.C3:score titre="Des scores de 4 trop fréquents"
Que devient « presque impossible » ?
:::

:::carte ref=K30/1 kp=QUANT-404.C3:regle titre="Quel seuil rapporte le plus ?"
Beaucoup de petites occasions, ou peu de grandes.
:::

:::carte ref=K31 kp=QUANT-404.C3:regle titre="Le réglage miracle"
Bouge un peu les seuils, et regarde.
:::

:::recap refs=K25/2,K30/2 kp=QUANT-404.C3:regle titre="Deux derniers calculs"
:::
