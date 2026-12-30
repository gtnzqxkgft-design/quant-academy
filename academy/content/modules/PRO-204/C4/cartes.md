## À un dixième près {#S1}

:::mission ref=K01 kp=PRO-204.C4:tolerance retour=S2 titre="Un trou de vingt"
Le client ne demande pas 20 tout juste. Il demande un trou qui va.
--- apres ---
**Deux largeurs se font face : celle que le client accepte, et celle que la machine prend.** Tout le reste est une comparaison.
:::

:::predire ref=K02 kp=PRO-204.C4:cpk titre="Deux archers"
Aucun des deux n'a gagné aujourd'hui. Leurs erreurs ne se ressemblent pas.
--- apres ---
**Viser à côté et trembler sont deux défauts différents.** Le premier se règle. Le second se travaille.
:::

## Ce que le client accepte {#S2}

:::estompe ref=K03 kp=PRO-204.C4:tolerance montrer=0 titre="Plus ou moins un dixième"
**L'idée** : deux limites, puis la distance entre elles.
--- etape but="En bas" ---
Retire un dixième.
--- etape but="En haut" ---
Ajoute un dixième.
--- etape but="La largeur" ---
Du bas jusqu'au haut.
:::

:::exemple ref=K04/3 kp=PRO-204.C4:tolerance pourquoi_apres=1 titre="80 ± 1, et une pièce à 80,4"
La pièce est au-dessus du centre.
--- etape but="La limite de son côté" ---
$80 + 1 = 81$.
--- etape but="Ce qui reste" ---
$81 - 80{,}4 = 0{,}6$.
:::

:::carte ref=K05 kp=PRO-204.C4:tolerance titre="Un millième de trop"
La pièce brille. L'écran affiche 20,101.
:::

:::carte ref=K06 kp=PRO-204.C4:tolerance titre="Trop petites, trop grandes"
Un trou trop petit se reperce. Un trou trop grand se jette. Les deux comptent.
:::

:::piege ref=K07 kp=PRO-204.C4:tolerance confiance=oui titre="Vingt sur vingt"
Le camion attend. La signature aussi.
--- apres ---
Vingt pièces disent quelque chose, mais pas tout. **Regarde aussi où elles tombent** : au milieu de la tolérance, ou collées au bord ? C'est le sujet de la suite.
:::

:::recap refs=P1,K04/1 kp=PRO-204.C4:tolerance titre="La largeur du client"
:::

## La place disponible {#S3}

:::estompe ref=K08 kp=PRO-204.C4:cp montrer=0 titre="Six écarts-types"
**L'idée** : mesurer la tolérance en écarts-types.
--- etape but="Toute la largeur" ---
Combien de fois 0,02 dedans ?
--- etape but="L'indice" ---
La machine en occupe six.
:::

:::exemple ref=K09/3 kp=PRO-204.C4:cp pourquoi_apres=1 titre="0,9 de large"
Tolérance large de 0,9. Écart-type 0,1.
--- etape but="La place prise" ---
$6 \times 0{,}1 = 0{,}6$.
--- etape but="Cp" ---
$0{,}9 \div 0{,}6 = 1{,}5$.
:::

:::manipuler ref=K10 kp=PRO-204.C4:cp modele=fonction famille=affine m=6 p=0 niveau=24 x=1 x_min=0 x_max=6 x_pas=0.5 y_min=0 y_max=36 nom_x="écart-type" nom_y="place prise" sans=formule,racines masquer=antecedent titre="Jusqu'à ce que ça coince"
En centièmes de millimètre. Le trait marque ce que le client laisse.
:::

:::carte ref=K11 kp=PRO-204.C4:cp titre="Zéro virgule huit"
Ce nombre ressemble à un pourcentage. Méfie-toi.
:::

:::carte ref=K12 kp=PRO-204.C4:cp titre="Choisir une machine"
Le vendeur annonce un écart-type. Toi, tu connais la tolérance.
:::

:::piege ref=K13 kp=PRO-204.C4:cp confiance=oui titre="Un beau deux"
Le chiffre est entouré en vert sur le rapport.
--- apres ---
Une voiture étroite passe facilement dans un garage large. **Encore faut-il viser la porte.** Cp ne parle que des deux largeurs.
:::

:::recap refs=P2,K09/1 kp=PRO-204.C4:cp titre="Offerte sur prise"
:::

## La place du côté étroit {#S4}

:::estompe ref=K14 kp=PRO-204.C4:cpk montrer=0 titre="Un peu trop haut"
**L'idée** : mesurer les deux côtés, garder le pire.
--- etape but="Vers le haut" ---
De la moyenne à 20,1.
--- etape but="Vers le bas" ---
De la moyenne à 19,9.
--- etape but="L'indice" ---
Un seul côté, donc trois écarts-types.
:::

:::exemple ref=K15/3 kp=PRO-204.C4:cpk pourquoi_apres=1 titre="Il reste 0,6"
Limite haute 81, moyenne 80,4, écart-type 0,25.
--- etape but="Le côté étroit" ---
$81 - 80{,}4 = 0{,}6$.
--- etape but="Cpk" ---
$0{,}6 \div 0{,}75 = 0{,}8$ : trop peu.
:::

:::carte ref=K16 kp=PRO-204.C4:cpk figure=cloches titre="Deux machines, deux traits"
Entre les deux traits, le client accepte. Dehors, il refuse.
:::

:::classer ref=K17 kp=PRO-204.C4:cpk titre="Lis les deux nombres"
L'un des deux ne connaît pas la moyenne.
:::

:::carte ref=K18 kp=PRO-204.C4:cpk titre="Après le réglage"
On a tourné le bouton. La moyenne tombe au milieu.
:::

:::piege ref=K19 kp=PRO-204.C4:cpk confiance=oui titre="Un virgule trois, en moyenne"
Le tableau est rempli. Il ne manque que ta signature.
--- apres ---
Un frein bon en moyenne, cela ne rassure personne. **Le client reçoit des pièces, pas une moyenne.** Donne-lui les deux mois, et ce qui s'est passé en février.
:::

:::recap refs=P3,K15/1 kp=PRO-204.C4:cpk titre="Le pire des deux côtés"
:::

## Avant de croire le nombre {#S5}

:::estompe ref=K20 kp=PRO-204.C4:conditions montrer=0 titre="Un tiers de variation en moins"
**L'idée** : compter en écarts-types, puis lire la part qui sort.
--- etape but="Où est la limite ?" ---
Combien de fois 0,06 dans 0,12 ?
--- etape but="Les pièces dehors" ---
Une part de 50 000.
--- etape but="Avec 0,04" ---
Recommence les deux premières étapes.
:::

:::exemple ref=K21/3 kp=PRO-204.C4:conditions pourquoi_apres=1 titre="Presque une sur trois"
32 % des pièces sortent. 500 pièces, à 2 € l'une.
--- etape but="Les pièces jetées" ---
$500 \times 0{,}32 = 160$.
--- etape but="La perte" ---
$160 \times 2 = 320$ €.
:::

:::carte ref=K22 kp=PRO-204.C4:conditions titre="Avant la calculatrice"
Une question passe avant toutes les autres.
:::

:::carte ref=K23 kp=PRO-204.C4:conditions titre="Ce que rapporte un réglage"
Deux heures de travail, puis des mois de pièces.
:::

:::carte ref=K24 kp=PRO-204.C4:conditions titre="Une courbe qui traîne"
Personne ne livre avant d'avoir reçu la commande.
:::

:::carte ref=K25 kp=PRO-204.C4:conditions titre="Il manque deux dixièmes"
Le contrat part vendredi.
:::

:::piege ref=K26 kp=PRO-204.C4:conditions confiance=oui titre="Déplacer les poteaux"
Le but est deux fois plus large. On marque deux fois plus.
--- apres ---
Demande au client à quoi sert la pièce. **Parfois, il dit oui, et tout le monde y gagne.** Parfois, un dixième de trop fait fuir de l'huile à 300 degrés.
:::

:::recap refs=P4,K21/2 kp=PRO-204.C4:conditions titre="Stable d'abord"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=PRO-204.C4:cp titre="« Cp et Cpk ? »"
On veut une phrase, pas une formule.
--- apres ---
Dessine deux traits et une cloche. **Écarte la cloche du centre** : Cp ne bouge pas, Cpk tombe.
:::

:::predire ref=K28 kp=PRO-204.C4:cpk titre="« Deux, et un demi »"
Les deux nombres sont très loin l'un de l'autre.
--- apres ---
Ajoute ce que tu feras ensuite : **mesurer de nouveau, et chercher pourquoi elle s'était décalée.**
:::

:::carte ref=K29 kp=PRO-204.C4:tolerance titre="« Plus serré, pour être sûrs »"
L'envie vient souvent de quelqu'un qui ne paie pas les pièces.
:::

:::carte ref=K30 kp=PRO-204.C4:conditions titre="« Vingt pièces ? »"
La question est simple. Elle mérite une réponse honnête.
:::

:::recap refs=K12/2,K23/2 kp=PRO-204.C4:conditions titre="Avant de partir"
:::
