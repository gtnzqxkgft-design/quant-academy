## Provoquer l'accident {#S1}

:::mission ref=K01 kp=PROB-403.C3:poids retour=S6 titre="Tester un airbag"
Attendre peut prendre dix ans.
--- apres ---
En simulation aussi, on provoque les cas rares. Il reste à corriger leur fréquence : c'est l'**échantillonnage préférentiel**.
:::

:::predire ref=K02 kp=PROB-403.C3:poids titre="Le dé truqué"
Compare les deux fréquences du 6.
--- apres ---
Ce coefficient est un **poids** : la vraie probabilité, sur la probabilité simulée.
:::

## Trop rare pour être vu {#S2}

:::predire ref=K03 kp=PROB-403.C3:rare titre="Un sur mille"
Combien de tirages servent vraiment ?
--- apres ---
Presque tout le calcul est dépensé loin de ce qu'on cherche.
:::

:::estompe ref=K04 kp=PROB-403.C3:rare montrer=0 titre="Le prix de la rareté"
**L'idée** : c'est le nombre de cas vus qui fait la précision.
--- etape but="Les cas à voir" ---
Pars de l'erreur voulue.
--- etape but="Les tirages" ---
Un cas tous les 10 000.
--- etape but="Encore plus précis" ---
Toujours un carré.
:::

:::piege ref=K06 kp=PROB-403.C3:rare confiance=oui titre="Deux faillites"
Refais le calcul avec trois.
--- apres ---
10 000 tirages, est-ce beaucoup ? Pour deux cas vus, non. Regarde toujours le nombre de cas.
:::

:::exemple ref=K05/1 kp=PROB-403.C3:rare pourquoi_apres=1 titre="Prévoir le nombre de tirages"
Probabilité proche de 0,001. Erreur relative voulue : 25 %.
--- etape but="Les cas à voir" ---
$1 \div 0{,}25 = 4$, et $4^2 = 16$ cas.
--- etape but="Les tirages" ---
$16 \div 0{,}001 = 16\,000$.
--- etape but="Le constat" ---
Pour une probabilité 100 fois plus petite, il en faudrait 100 fois plus.
:::

:::recap refs=P1,K30/1 kp=PROB-403.C3:rare titre="Tirages et cas"
:::

## Le poids d'un tirage {#S3}

:::predire ref=K07 kp=PROB-403.C3:poids titre="Vingt fois trop souvent"
Que faut-il rétablir ?
--- apres ---
Poids = probabilité réelle ÷ probabilité simulée.
:::

:::classer ref=K10 kp=PROB-403.C3:poids titre="Plus que 1, moins que 1"
Trop fréquent, ou trop rare ?
:::

:::estompe ref=K08 kp=PROB-403.C3:poids montrer=0 titre="Crise et calme"
**L'idée** : un poids par cas.
--- etape but="La crise" ---
Le vrai, sur le simulé.
--- etape but="Le calme" ---
Même calcul.
--- etape but="Le contrôle" ---
Fais la moyenne des deux.
:::

:::piege ref=K12 kp=PROB-403.C3:poids confiance=oui titre="40 % de risque ?"
De quel marché parle ce nombre ?
--- apres ---
Un poids unique suffirait-il ? Non. Chaque tirage a le sien, selon l'endroit où il tombe.
:::

:::carte ref=K21 kp=PROB-403.C3:poids titre="Sans les poids"
Dans quel monde vivent tes tirages ?
:::

:::carte ref=K11 kp=PROB-403.C3:poids titre="Compter avec des poids"
Chaque défaut ne compte plus pour 1.
:::

:::recap refs=P2,K09/1 kp=PROB-403.C3:poids titre="Deux poids"
:::

## Où tirer ? {#S4}

:::predire ref=K13 kp=PROB-403.C3:loi figure=seuil titre="Au-delà de 3"
La zone cherchée est tout à droite.
--- apres ---
On déplace la cloche jusqu'au seuil : la moitié des tirages tombe dans la zone.
:::

:::manipuler ref=K14 kp=PROB-403.C3:loi modele=fonction famille=trinome a=0.5 b=-3 c=10 x=0 x_min=0 x_max=6 x_pas=0.5 y_min=0 y_max=12 nom_x="centre" nom_y="indice" sans=racines,delta,sommet,formule titre="Ni trop peu, ni trop loin"
Déplace le centre pas à pas.
:::

:::estompe ref=K15 kp=PROB-403.C3:loi montrer=0 figure=decale titre="Le poids d'un tirage normal"
**L'idée** : le rapport des hauteurs des deux cloches.
--- etape but="La partie fixe" ---
Elle ne dépend que du décalage.
--- etape but="Au centre des tirages" ---
Remplace $x$ par 2.
--- etape but="Loin du centre" ---
Remplace $x$ par 0.
:::

:::piege ref=K17 kp=PROB-403.C3:loi confiance=oui titre="Le cas jamais tiré"
Quel tirage porterait ce poids ?
--- apres ---
Un poids peut-il créer un cas ? Non. La nouvelle loi doit couvrir toute la zone qui compte.
:::

:::carte ref=K18 kp=PROB-403.C3:loi titre="Trop loin"
Où sont les vrais dépassements ?
:::

:::recap refs=P3,K16/1 kp=PROB-403.C3:loi titre="Deux exposants"
:::

## Contrôler les poids {#S5}

:::predire ref=K19 kp=PROB-403.C3:controle titre="La moyenne des poids"
Repense à la crise et au calme.
--- apres ---
C'est le premier contrôle. S'il échoue, le reste ne vaut rien.
:::

:::carte ref=K26 kp=PROB-403.C3:controle lire=met-is titre="La méthode"
Quatre gestes, dans l'ordre.
:::

:::exemple ref=K20/1 kp=PROB-403.C3:controle pourquoi_apres=1 titre="Combien de tirages utiles ?"
Trois poids : 3, 3 et 0.
--- etape but="La somme" ---
6, dont le carré est 36.
--- etape but="La somme des carrés" ---
$9 + 9 + 0 = 18$.
--- etape but="Le nombre utile" ---
$36 \div 18 = 2$ : le troisième tirage ne sert à rien.
:::

:::estompe ref=K22 kp=PROB-403.C3:controle montrer=0 titre="Perdre plus de 7 millions"
**L'idée** : la même recette, en millions d'euros.
--- etape but="La distance" ---
Compte en écarts-types.
--- etape but="Le nouveau centre" ---
Où commence la zone cherchée ?
--- etape but="Les dépassements" ---
Pense à la symétrie.
:::

:::piege ref=K23 kp=PROB-403.C3:controle confiance=oui titre="Un tirage qui pèse trop"
Combien de tirages utiles ici ?
--- apres ---
Une fourchette étroite suffit-elle ? Non. Regarde aussi le plus gros poids.
:::

:::recap refs=P4,K20/2 kp=PROB-403.C3:controle titre="Deux nombres utiles"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=PROB-403.C3:loi titre="La queue d'une loi normale"
Le poids dépend de chaque tirage.
:::

:::carte ref=K29/1 kp=PROB-403.C3:poids titre="Du compte au risque"
Une part, fois un poids moyen.
:::

:::carte ref=K24/1 kp=PROB-403.C3:rare titre="Le temps gagné"
Moins de tirages, mais plus lents.
:::

:::carte ref=K27 kp=PROB-403.C3:loi titre="Cinquante facteurs"
Qu'est-ce qui fait vraiment perdre ce portefeuille ?
:::

:::carte ref=K28 kp=PROB-403.C3:loi titre="La loi idéale"
Que contiendrait son poids ?
:::

:::recap refs=K05/2,K05/3 kp=PROB-403.C3:rare titre="Sans décalage, combien ?"
:::
