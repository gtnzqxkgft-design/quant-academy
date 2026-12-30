## Combien pour jouer ? {#S1}

:::mission ref=K01 kp=REC-301.C3:valeur retour=S2 figure=guichet titre="Quatre euros la partie"
Le dé est normal. Le vendeur sourit.
--- apres ---
Un jeu a un **prix juste**. Tout ce chapitre tourne autour de lui : le calculer, l'améliorer, et miser sans se ruiner.
:::

:::predire ref=K02 kp=REC-301.C3:arret titre="Relancer un 4 ?"
Une question d'entretien très classique.
--- apres ---
On ne compare pas avec le mieux possible, mais avec la **moyenne** de la suite.
:::

## Le juste prix {#S2}

:::estompe ref=K03 kp=REC-301.C3:valeur montrer=0 titre="Un jeu dans le jeu"
**L'idée** : commencer par la fin.
--- etape but="Le côté face" ---
Un dé tout simple.
--- etape but="Le jeu entier" ---
Une moitié de chaque côté.
--- etape but="Le bilan" ---
Et le prix payé ?
:::

:::carte ref=K04 kp=REC-301.C3:valeur titre="Un prix en trois lignes"
Un gain, une probabilité.
:::

:::exemple ref=K05/1 kp=REC-301.C3:valeur pourquoi_apres=1 titre="Gagner 20 €, ou perdre 5 €"
Tu gagnes 20 € la moitié du temps. Sinon, tu perds 5 €.
--- etape but="Quand tu gagnes" ---
$0{,}5 \times 20 = 10$ €.
--- etape but="Quand tu perds" ---
$0{,}5 \times 5 = 2{,}50$ €.
--- etape but="La valeur" ---
$10 - 2{,}50 = 7{,}50$ €.
:::

:::piege ref=K06 kp=REC-301.C3:valeur confiance=oui titre="J'ai gagné, donc…"
6 € dans la poche.
--- apres ---
Un bon résultat prouve-t-il un bon choix ? Non : on juge une décision sur la **moyenne**, pas sur une partie.
:::

:::recap refs=P1,K07/1 kp=REC-301.C3:valeur titre="Le prix juste"
:::

## Continuer, ou s'arrêter ? {#S3}

:::estompe ref=K08 kp=REC-301.C3:arret montrer=0 figure=relance titre="Ce que vaut une relance"
**L'idée** : on garde quand c'est mieux que la suite.
--- etape but="La suite" ---
Un seul dé.
--- etape but="Garder" ---
Seulement les bonnes faces.
--- etape but="Le tout" ---
Une moitié, et une moitié.
:::

:::carte ref=K09 kp=REC-301.C3:arret titre="Deux relances"
La suite vaut plus cher, maintenant.
:::

:::carte ref=K10 kp=REC-301.C3:arret titre="Autant de relances que tu veux"
Garder, ou continuer : le meilleur des deux.
:::

:::carte ref=K25 kp=REC-301.C3:arret lire=def-recul titre="Partir de la fin"
La méthode marche aussi pour valoriser des options.
:::

:::piege ref=K13 kp=REC-301.C3:arret confiance=oui titre="Trois chances sur quatre"
Ça se tente, non ?
--- apres ---
Suffit-il d'avoir de bonnes chances ? Non : il faut aussi regarder ce que l'on **met en jeu**.
:::

:::recap refs=P2,K27/1 kp=REC-301.C3:arret titre="Continuer vaut combien ?"
:::

## Lire une cote {#S4}

:::predire ref=K14 kp=REC-301.C3:cotes titre="Perdre souvent, et gagner"
Six fois sur dix, tu repars sans rien.
--- apres ---
Une **cote** dit combien on te rend pour 1 € misé. Elle cache une chance d'équilibre.
:::

:::estompe ref=K15 kp=REC-301.C3:cotes montrer=0 titre="Une cote de 2,5"
**L'idée** : comparer la chance de la cote avec la tienne.
--- etape but="L'équilibre" ---
Pour récupérer 1 € en moyenne.
--- etape but="Ta moyenne" ---
Ta chance, fois la cote.
--- etape but="L'avantage" ---
Retire l'euro misé.
:::

:::carte ref=K16 kp=REC-301.C3:cotes titre="L'avantage en code"
Ce qui revient, moins ce qui part.
:::

:::classer ref=K18 kp=REC-301.C3:cotes titre="Trois paris"
Une multiplication suffit.
:::

:::piege ref=K19 kp=REC-301.C3:cotes confiance=oui titre="Miser sur les deux"
L'un des deux va forcément gagner.
--- apres ---
Est-ce sans risque ? Oui, mais la perte est **certaine** : les cotes contiennent une marge.
:::

:::recap refs=P3,K17/1 kp=REC-301.C3:cotes titre="La chance cachée"
:::

## Miser, mais combien ? {#S5}

:::predire ref=K20 kp=REC-301.C3:mise titre="Une pièce qui t'aime bien"
Un avantage réel, et cent essais.
--- apres ---
Avoir un avantage ne suffit pas. Il faut choisir une **taille de mise** qui te laisse en jeu.
:::

:::estompe ref=K21 kp=REC-301.C3:mise montrer=0 titre="Gagner, puis perdre"
**L'idée** : chaque mise dépend de ta fortune du moment.
--- etape but="Le gain" ---
La moitié de 100 €, en plus.
--- etape but="La perte" ---
La moitié de ce que tu as **maintenant**.
--- etape but="Le bilan" ---
Compare avec 100 €.
:::

:::carte ref=K22 kp=REC-301.C3:mise titre="Une suite de paris"
On multiplie, encore et encore.
:::

:::manipuler ref=K11 kp=REC-301.C3:mise modele=fonction famille=trinome a=-0.005 b=0.2 c=0 x=0 x_min=0 x_max=50 x_pas=5 y_min=-3 y_max=3 nom_x="part misée (%)" nom_y="croissance (%)" sans=racines,delta,sommet,formule titre="Le sommet de la mise"
Courbe approchée, pour des mises raisonnables.
:::

:::piege ref=K29 kp=REC-301.C3:mise confiance=oui titre="Deux fois plus vite"
Ton ami sort sa calculatrice.
--- apres ---
Plus de mise, plus de gains ? Seulement jusqu'au **sommet**. Après, chaque euro de plus te freine.
:::

:::recap refs=P4,K23/1 kp=REC-301.C3:mise titre="Deux fois ta chance"
:::

## Comme en entretien {#S6}

:::carte ref=K26 kp=REC-301.C3:valeur titre="« Combien paies-tu ? »"
Deux nombres différents.
:::

:::carte ref=K24 kp=REC-301.C3:mise titre="Et si tu te trompes ?"
Tes 60 % sortent d'un petit échantillon.
:::

:::carte ref=K28 kp=REC-301.C3:cotes titre="La perte certaine"
Le même montant des deux côtés.
:::

:::carte ref=K12 kp=REC-301.C3:arret titre="Un montant au hasard"
Plus de dé : toutes les valeurs sont possibles.
:::

:::recap refs=K30/1,K30/2 kp=REC-301.C3:mise titre="Une mauvaise série"
:::
