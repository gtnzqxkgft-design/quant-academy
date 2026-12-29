## Une fois tous les 14 000 ans {#S1}

:::mission ref=K01 kp=PORT-501.C5:epais retour=S6 titre="La chute impossible"
Fais confiance à ton intuition, puis regarde.
--- apres ---
Les marchés connaissent bien plus de chutes extrêmes que la loi normale n'en prévoit. On dit que leurs **queues** sont épaisses.
:::

:::predire ref=K02 kp=PORT-501.C5:crise titre="Deux inconnus dans la tempête"
Pense à qui vend, ce jour-là.
--- apres ---
Deux problèmes arrivent ensemble : des chutes plus fortes, et des actifs qui chutent en même temps.
:::

## Trop de jours extrêmes {#S2}

:::predire ref=K03 kp=PORT-501.C5:epais titre="Ce que prévoit la loi normale"
Une simple proportion.
--- apres ---
On compare ensuite ce nombre avec les jours vraiment observés.
:::

:::estompe ref=K04 kp=PORT-501.C5:epais montrer=0 titre="Compter les surprises"
**L'idée** : prévu d'un côté, observé de l'autre.
--- etape but="Prévu" ---
3 pour 1 000.
--- etape but="Le rapport" ---
Observé, divisé par prévu.
--- etape but="La part" ---
Sur tous les jours suivis.
:::

:::piege ref=K06 kp=PORT-501.C5:epais figure=queues confiance=oui titre="Le calme apparent"
Regarde le centre des deux courbes.
--- apres ---
Un placement calme au quotidien est-il peu risqué ? Pas si son risque tient dans quelques jours.
:::

:::carte ref=K07 kp=PORT-501.C5:epais lire=def-queue titre="Compter en Python"
Hausse ou baisse, l'écart compte de la même façon.
:::

:::recap refs=P1,K05/1 kp=PORT-501.C5:epais titre="Deux rapports"
:::

## La loi de Student {#S3}

:::predire ref=K08 kp=PORT-501.C5:student titre="Plus loin, ou au même endroit ?"
Même écart type, autre queue.
--- apres ---
La **loi de Student** ressemble à la loi normale, avec un réglage de plus : l'épaisseur de ses queues.
:::

:::estompe ref=K09 kp=PORT-501.C5:student montrer=0 titre="La perte oubliée"
**L'idée** : le même calcul, avec deux quantiles.
--- etape but="Loi normale" ---
Montant, écart type, quantile.
--- etape but="Student" ---
Change le quantile.
--- etape but="L'écart" ---
Ce que le premier modèle ne voyait pas.
:::

:::piege ref=K11 kp=PORT-501.C5:student confiance=oui titre="Le nombre de la table"
Vérifie l'écart type de la loi.
--- apres ---
Une loi de Student a-t-elle un écart type de 1 ? Non : sa variance vaut $\nu/(\nu - 2)$. Il faut la ramener à 1 avant de s'en servir.
:::

:::exemple ref=K12/1 kp=PORT-501.C5:student pourquoi_apres=1 titre="Une table, un marché"
Loi de Student à 5 degrés. La table donne 3,4 pour 1 jour sur 100. Écart type du marché : 2 %.
--- etape but="La variance de la loi" ---
$5 \div 3 \approx 1{,}67$, donc un écart type de 1,29.
--- etape but="Le quantile ramené à 1" ---
$3{,}4 \div 1{,}29 \approx 2{,}6$.
--- etape but="La perte" ---
$2{,}6 \times 2 = 5{,}2$ %.
:::

:::carte ref=K13 kp=PORT-501.C5:student titre="Beaucoup de degrés"
Regarde ce que devient $\nu/(\nu - 2)$.
:::

:::recap refs=P2,K10/1 kp=PORT-501.C5:student titre="Deux pertes rares"
:::

## Encore plus loin {#S4}

:::manipuler ref=K15 kp=PORT-501.C5:puissance modele=fonction famille=exponentielle u0=80 taux=-0.5 x=0 x_min=0 x_max=7 x_pas=1 niveau=10 y_min=0 y_max=90 nom_x="points en plus" nom_y="jours" lettre=t sans=formule masquer=antecedent titre="Monter le seuil"
Un point à la fois.
:::

:::predire ref=K16 kp=PORT-501.C5:puissance titre="Doubler le seuil"
Attention à la puissance.
--- apres ---
Avec une loi normale, le nombre de jours chuterait bien plus vite. Une loi puissance garde toujours quelques monstres.
:::

:::estompe ref=K17 kp=PORT-501.C5:puissance montrer=0 titre="De 2 % à 12 %"
**L'idée** : par combien le seuil est-il multiplié ?
--- etape but="Trois fois plus loin" ---
$3^3$.
--- etape but="Encore deux fois" ---
Repars du résultat précédent.
--- etape but="Une queue plus lourde" ---
L'exposant change.
:::

:::piege ref=K19 kp=PORT-501.C5:puissance confiance=oui titre="Jamais vu"
Mille jours, c'est environ quatre ans.
--- apres ---
Un accident jamais vu est-il impossible ? Non : on sait seulement qu'il est assez rare.
:::

:::recap refs=P3,K18/1 kp=PORT-501.C5:puissance titre="Deux seuils lointains"
:::

## Tout tombe ensemble {#S5}

:::predire ref=K21 kp=PORT-501.C5:crise titre="Vingt-cinq positions"
La racine vient de l'indépendance.
--- apres ---
Un modèle qui garde les corrélations des jours calmes se trompe le jour où il compte.
:::

:::estompe ref=K22 kp=PORT-501.C5:crise montrer=0 titre="Le même mélange, trois climats"
**L'idée** : la corrélation se glisse sous la racine.
--- etape but="Corrélation négative" ---
Calcule d'abord sous la racine.
--- etape but="Corrélation positive" ---
Même formule.
--- etape but="En crise" ---
Deux nombres changent.
:::

:::classer ref=K26 kp=PORT-501.C5:crise titre="Trois rôles"
Imagine le journal du soir.
:::

:::carte ref=K25 kp=PORT-501.C5:crise lire=prop-melange titre="Corréler les mauvais jours"
Quel actif décide du tri ?
:::

:::recap refs=P4,K23/1 kp=PORT-501.C5:crise titre="Deux mélanges"
:::

## Comme un quant {#S6}

:::carte ref=K29 kp=PORT-501.C5:student titre="Du passé à demain"
La volatilité entre deux fois en jeu.
:::

:::carte ref=K14/1 kp=PORT-501.C5:student titre="Choisir les degrés"
Remonte la formule.
:::

:::carte ref=K27 kp=PORT-501.C5:student titre="Au-delà du seuil"
Que se passe-t-il le centième jour ?
:::

:::carte ref=K28/1 kp=PORT-501.C5:puissance titre="La perte moyenne au-delà"
Elle dépasse forcément le seuil.
:::

:::carte ref=K24 kp=PORT-501.C5:crise titre="Un tri qui trompe"
D'où vient ce 0,6 ?
:::

:::carte ref=K30 kp=PORT-501.C5:epais titre="Un Sharpe de 4"
Que vend ce fonds, au juste ?
:::

:::recap refs=K20/1,K20/2 kp=PORT-501.C5:puissance titre="Deux accidents jamais vus"
:::
