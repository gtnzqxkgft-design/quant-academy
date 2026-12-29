## Une dérive empruntée {#S1}

:::mission ref=K01 kp=QUANT-408.C4:monde retour=S6 titre="Dix pour cent, ou trois ?"
Rappelle-toi ce que la couverture fait disparaître.
--- apres ---
Le prix ne dépend pas de la vraie dérive : on prend la plus commode, le **taux sans risque**.
:::

:::predire ref=K02 kp=QUANT-408.C4:monde figure=arbre titre="La probabilité qui équilibre"
Une chance sur deux ferait 110 €.
--- apres ---
Cette probabilité s'appelle **risque-neutre**. Avec elle, l'action rapporte le taux.
:::

## Deux mondes {#S2}

:::estompe ref=K03 kp=QUANT-408.C4:monde montrer=0 titre="Deux prix, un gagnant"
**L'idée** : si l'on sait copier, seul le coût de la copie compte.
--- etape but="Le prix juste" ---
Probabilité 0,25.
--- etape but="Le prix de l'optimiste" ---
Probabilité 0,6.
--- etape but="Le gain de l'autre" ---
Vends cher, copie pour moins.
:::

:::piege ref=K04 kp=QUANT-408.C4:monde confiance=oui titre="Une vraie probabilité ?"
D'où sort ce 0,25 ?
--- apres ---
Dit-elle ce qui va arriver ? Non : elle dit ce que coûte la copie.
:::

:::carte ref=K06 kp=QUANT-408.C4:monde titre="Une étape, en Python"
Cherche la probabilité pour que l'action rapporte r.
:::

:::recap refs=P1,K05/1 kp=QUANT-408.C4:monde titre="Une probabilité, un prix du risque"
:::

## Un prix est une moyenne {#S3}

:::predire ref=K07 kp=QUANT-408.C4:moyenne titre="Quatre fins possibles"
D'abord les paiements, ensuite la moyenne.
--- apres ---
Prix = **moyenne des paiements**, actualisée. C'est la formule de Feynman-Kac.
:::

:::estompe ref=K08 kp=QUANT-408.C4:moyenne montrer=0 titre="Un put, en trois pas"
**L'idée** : payer, moyenner, ramener à aujourd'hui.
--- etape but="Les paiements" ---
Le put paie sous le strike.
--- etape but="La moyenne" ---
Sur les quatre fins.
--- etape but="Le prix" ---
Actualise.
:::

:::manipuler ref=K11 kp=QUANT-408.C4:moyenne modele=fonction famille=exponentielle u0=100 taux=-0.04 x=0 x_min=0 x_max=10 x_pas=1 y_min=60 y_max=105 niveau=80 nom_x="années" nom_y="prix aujourd'hui" unite_y=€ sans=formule masquer=antecedent lettre=t titre="L'attente coûte"
Repousse l'échéance, année par année.
:::

:::carte ref=K12 kp=QUANT-408.C4:moyenne titre="Dérivées, ou trajectoires ?"
Cherche ce qui vaut zéro des deux côtés.
:::

:::carte ref=K24 kp=QUANT-408.C4:moyenne titre="L'action, livrée plus tard"
Comment la copier, tout simplement ?
:::

:::recap refs=P2,K09/2 kp=QUANT-408.C4:moyenne titre="Deux prix"
:::

## La formule du call {#S4}

:::predire ref=K13 kp=QUANT-408.C4:formule titre="Que cache N(d₂) ?"
Quand paies-tu le strike ?
--- apres ---
$N(d_2)$ : la chance d'exercer, dans le monde du calcul. $N(d_1)$ : le delta.
:::

:::estompe ref=K14 kp=QUANT-408.C4:formule montrer=0 titre="Un call à la monnaie"
**L'idée** : des actions, moins une dette.
--- etape but="d₂" ---
Le logarithme de 1 est nul.
--- etape but="Les actions" ---
Avec $d_1$.
--- etape but="Le prix" ---
Moins la dette.
:::

:::classer ref=K15 kp=QUANT-408.C4:formule titre="Trois briques"
Condition, ou pas ? Euro, ou action ?
:::

:::carte ref=K18 kp=QUANT-408.C4:formule titre="La formule, en Python"
Deux fois la loi normale, à deux endroits différents.
:::

:::exemple ref=K16/2 kp=QUANT-408.C4:formule pourquoi_apres=1 titre="Un pari sur la hausse"
Il paie 400 € au-dessus du strike. $N(d_2) = 0{,}35$, un euro futur vaut 0,96 €.
--- etape but="La moyenne" ---
$0{,}35 \times 400 = 140$ €.
--- etape but="Aujourd'hui" ---
$140 \times 0{,}96 = 134{,}4$ €.
:::

:::recap refs=P3,K17/1 kp=QUANT-408.C4:formule titre="Un pari, un call"
:::

## Vérifier par simulation {#S5}

:::predire ref=K20 kp=QUANT-408.C4:simulation titre="Dix mille fins"
La moyenne est bien plus sûre qu'un seul tirage.
--- apres ---
Erreur type = écart type ÷ racine du nombre de tirages.
:::

:::estompe ref=K21 kp=QUANT-408.C4:simulation montrer=0 titre="Trente centimes d'écart"
**L'idée** : comparer un écart à ce que le hasard peut créer.
--- etape but="L'erreur type" ---
La racine de 2 500.
--- etape but="L'écart" ---
En erreurs types.
--- etape but="Le verdict" ---
Plus, ou moins de deux ?
:::

:::piege ref=K23 kp=QUANT-408.C4:simulation confiance=oui titre="La vraie dérive"
Où finissent les cours ?
--- apres ---
La dérive ne compte pas, donc on peut mettre n'importe laquelle ? Non : la moyenne n'est juste qu'avec le taux.
:::

:::carte ref=K25 kp=QUANT-408.C4:simulation titre="Un contrôle d'une ligne"
Que coûte l'action, livrée plus tard ?
:::

:::recap refs=P4,K22/1 kp=QUANT-408.C4:simulation titre="Deux erreurs types"
:::

## Comme un quant {#S6}

:::carte ref=K26 kp=QUANT-408.C4:simulation lire=prop-fk titre="Quatre étapes"
La dérive vient en premier.
:::

:::carte ref=K19 kp=QUANT-408.C4:formule titre="Delta et chance d'exercer"
Deux nombres voisins, deux sens.
:::

:::piege ref=K28 kp=QUANT-408.C4:monde confiance=oui titre="La vraie chance"
Prix, ou prévision ?
--- apres ---
$N(d_2)$ prévoit-il l'exercice ? Seulement dans un monde où l'action rapporte le taux.
:::

:::carte ref=K29 kp=QUANT-408.C4:monde titre="Un prix, ou un risque ?"
Deux métiers, deux dérives.
:::

:::carte ref=K27 kp=QUANT-408.C4:simulation titre="Formule, ou simulation ?"
Que faut-il savoir du chemin ?
:::

:::recap refs=K30/1,K30/2 kp=QUANT-408.C4:monde titre="Deux moyennes risque-neutres"
:::
