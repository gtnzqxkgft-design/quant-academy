## La veille d'une annonce {#S1}

:::mission ref=K01 kp=FIN-301.C5:choc retour=S3 titre="La veille d'une annonce"
Demain, 8 heures. Personne ne connaît le résultat.
--- apres ---
Avec des calls et des puts, on peut parier sur la taille d'un mouvement, sur son absence, ou sur un petit morceau de hausse.
:::

:::predire ref=K02 kp=FIN-301.C5:ecart titre="Réduire la facture"
Tu ne crois pas à une hausse sans fin.
--- apres ---
Ce montage s'appelle un **écart haussier**. On paie moins, on gagne moins, mais on sait tout d'avance.
:::

## L'écart {#S2}

:::carte ref=K03/1 kp=FIN-301.C5:ecart lire=def-ecart titre="Payer d'un côté, encaisser de l'autre"
Deux calls, deux sens.
:::

:::estompe ref=K04 kp=FIN-301.C5:ecart montrer=0 titre="Trois fins possibles"
**L'idée** : compter ce que rapporte chaque call, puis retirer le prix payé.
--- etape but="Très haut" ---
$30 - 20 - 4 = 6$ €. C'est le maximum.
--- etape but="Entre les deux" ---
$7 - 4 = 3$ €.
--- etape but="En dessous" ---
Rien ne sert : −4 €. C'est la pire perte.
:::

:::manipuler modele=fonction famille=option k=100 prime=4 x=100 x_min=90 x_max=110 x_pas=1 y_min=-6 y_max=8 nom_x="cours final" nom_y="gain net" unite_x=€ unite_y=€ sans=formule masquer=seuil lettre=s ref=K05 kp=FIN-301.C5:ecart titre="Où commence le gain ?"
Fais monter l'action, euro par euro.
--- apres ---
Le prix payé repousse toujours le point de départ du gain. Avec un écart, il le repousse moins.
:::

:::carte ref=K06/1 kp=FIN-301.C5:ecart figure=profil-ecart titre="Une marche"
Un plancher, une pente, un plafond.
:::

:::classer ref=K07 kp=FIN-301.C5:ecart titre="Qui gagne quand ?"
Trois écarts, sur la même action.
:::

:::recap refs=P1,K06/2 kp=FIN-301.C5:ecart titre="Le gain maximum"
:::

## Parier sur le mouvement {#S3}

:::carte ref=K08/1 kp=FIN-301.C5:choc lire=def-straddle titre="Les deux droits à la fois"
Le pire jour, pour toi, c'est celui où il ne se passe rien.
:::

:::estompe ref=K09 kp=FIN-301.C5:choc montrer=0 titre="En haut, en bas, au milieu"
**L'idée** : un seul des deux droits travaille, mais tu as payé les deux.
--- etape but="Forte hausse" ---
$20 - 9 = 11$ €, grâce au call.
--- etape but="Forte baisse" ---
$15 - 9 = 6$ €, grâce au put.
--- etape but="Rien ne bouge" ---
−9 €.
:::

:::carte ref=K10/1 kp=FIN-301.C5:choc figure=profil-choc titre="Le seuil du haut"
Le profil dessine un V. Où coupe-t-il la ligne du zéro ?
:::

:::piege ref=K11 kp=FIN-301.C5:choc confiance=oui titre="Ça a bougé, et pourtant…"
Tu avais raison : l'annonce a fait bouger l'action.
--- apres ---
Le marché aussi attendait ce mouvement, et il était déjà dans le prix.
:::

:::carte ref=K12/1 kp=FIN-301.C5:choc titre="La version moins chère"
Deux prix d'exercice, un de chaque côté.
:::

:::carte ref=K13 kp=FIN-301.C5:choc titre="Rien n'est donné"
Compare les deux montages.
:::

:::recap refs=P2,K12/2 kp=FIN-301.C5:choc titre="Deux seuils"
:::

## Parier sur le calme {#S4}

:::piege ref=K14 kp=FIN-301.C5:choc confiance=oui titre="Passer de l'autre côté"
Encaisser 9 € et espérer que rien ne bouge : tentant.
--- apres ---
C'est pour cela qu'une banque demande une grosse garantie à celui qui vend des options à découvert.
:::

:::predire ref=K15 kp=FIN-301.C5:papillon titre="Le calme, sans la catastrophe"
Tu veux le même pari, avec un filet.
--- apres ---
Tu connais déjà ce montage : au chapitre d'avant, il prouvait qu'un prix était trop haut.
:::

:::exemple ref=K16 kp=FIN-301.C5:papillon pourquoi_apres=1 titre="Construire un papillon"
Exemple fictif : calls à 50, 55 et 60 €, qui valent 8, 5 et 3 €.
--- etape but="Le prix" ---
$8 + 3 - 2 \times 5 = 1$ €.
--- etape but="Au centre" ---
À 55 €, le premier call rapporte 5 € : gain net de 4 €.
--- etape but="Au bord" ---
À 60 € : $10 - 2 \times 5 = 0$, donc −1 €.
:::

:::carte ref=K17/1 kp=FIN-301.C5:papillon lire=def-papillon figure=profil-papillon titre="Une tente"
Le sommet est au centre. À quelle hauteur ?
:::

:::carte ref=K18/1 kp=FIN-301.C5:papillon titre="L'entrée de la tente"
Cherche le premier cours qui te fait gagner.
:::

:::carte ref=K19 kp=FIN-301.C5:papillon titre="Deux écarts collés"
Une autre façon de le construire.
:::

:::recap refs=P3,K18/2 kp=FIN-301.C5:papillon titre="Le sommet et le bord"
:::

## Protéger sans payer {#S5}

:::estompe ref=K20 kp=FIN-301.C5:tunnel montrer=0 titre="Un plancher et un plafond"
**L'idée** : la vente du call paie l'achat du put.
--- etape but="Le prix" ---
$3 - 3 = 0$ €.
--- etape but="En cas de chute" ---
Le put garantit 90 €.
--- etape but="En cas d'envolée" ---
Le call vendu arrête le gain à 115 €.
:::

:::carte ref=K21 kp=FIN-301.C5:tunnel lire=def-tunnel titre="Le prix caché"
Rien n'est sorti de ta poche. Mais tu as donné quelque chose.
:::

:::carte ref=K22/1 kp=FIN-301.C5:tunnel titre="La pire fin"
Cette fois, le montage n'est pas tout à fait gratuit.
:::

:::piege ref=K23 kp=FIN-301.C5:tunnel confiance=oui titre="Gratuit, vraiment ?"
Un vendeur souriant te présente ce contrat.
--- apres ---
Devant un montage « gratuit », pose une seule question : dans quel cas est-ce que je le regrette ?
:::

:::recap refs=P4,K22/2 kp=FIN-301.C5:tunnel titre="La perte maximum"
:::

## Choisir son montage {#S6}

:::classer ref=K24 kp=FIN-301.C5:choisir figure=trois-profils titre="Reconnaître une forme"
Chaque dessin montre le gain net, selon le cours final.
:::

:::carte ref=K26/1 kp=FIN-301.C5:choisir lire=prop-agitation titre="Lire un prix comme une prévision"
Un straddle dit combien le marché s'attend à être secoué.
:::

:::predire ref=K25 kp=FIN-301.C5:choisir titre="Le lendemain matin"
Le suspense est fini.
--- apres ---
On peut donc avoir raison sur l'action, et perdre quand même sur l'option.
:::

:::recap refs=P5,K26/2 kp=FIN-301.C5:choisir titre="Le mouvement attendu"
:::

## Comme un quant {#S7}

:::carte ref=K28/1 kp=FIN-301.C5:ecart titre="Un prix, une probabilité"
Un écart se lit aussi comme un pari à deux issues.
:::

:::carte ref=K27/1 kp=FIN-301.C5:ecart titre="Une boîte sans risque"
Deux écarts, et le cours ne compte plus.
:::

:::carte ref=K29 kp=FIN-301.C5:choisir titre="Un cadeau empoisonné ?"
Compte les calls vendus, puis les calls achetés.
:::

:::carte ref=K30/1 kp=FIN-301.C5:choisir titre="Le point de bascule"
Le même montage. À partir d'où fait-il mal ?
:::

:::recap refs=K30/2,K27/2,K28/2 kp=FIN-301.C5:choisir titre="Trois réflexes de trader"
:::
