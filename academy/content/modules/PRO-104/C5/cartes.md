## Un nombre, un seul endroit {#S1}

:::mission ref=K01 kp=PRO-104.C5:tresorerie retour=S5 titre="La brûlerie peut-elle embaucher ?"
La gérante d'une brûlerie de café veut recruter pour 1 800 € par mois. Sa caisse est annoncée à 2 190 € fin juin, sans ce salaire. Elle te demande oui ou non.
--- apres ---
Avec le salaire, la caisse passe sous zéro **dès le deuxième mois**, et elle finit juin bien plus bas. La réponse est non, en l'état. Tu sais maintenant construire le classeur qui le montre, et chercher ce qu'il faudrait changer.
:::

:::predire ref=K02 kp=PRO-104.C5:hypotheses confiance=oui titre="Le prix a changé"
Voici un classeur ordinaire : le prix est tapé dans chaque formule.
--- apres ---
Chaque copie d'un nombre est une occasion d'oublier. La suite : écrire ce prix à un seul endroit.
:::

:::carte ref=K03 kp=PRO-104.C5:hypotheses lire=def-hypothese figure=trois-zones titre="Trois zones"
Une **hypothèse** se choisit, un **calcul** est une formule, un **résultat** sert à décider. Le modèle les range dans cet ordre, souvent sur trois feuilles. Un nombre tapé dans une formule est **écrit en dur**.
:::

:::classer ref=K04 kp=PRO-104.C5:hypotheses titre="Chacun à sa place"
Pour chaque ligne, demande-toi : est-ce qu'on le choisit, le calcule ou le lit pour décider ?
--- apres ---
Les hypothèses se mettent souvent sur fond coloré : on voit ce qu'on a le droit de changer.
:::

:::piege ref=K05 kp=PRO-104.C5:hypotheses confiance=oui titre="La formule qui a l'air juste"
--- apres ---
Un résultat juste ne prouve pas une formule juste. Change une hypothèse et regarde qui ne bouge pas.
:::

:::recap refs=K30,P1 kp=PRO-104.C5:hypotheses titre="Sans regarder"
:::

## Le dollar tient la cellule {#S2}

:::predire ref=K06 kp=PRO-104.C5:references confiance=oui titre="On copie vers le bas"
Une formule juste à la première ligne. Que devient-elle plus bas ?
--- apres ---
La référence a glissé d'une ligne, comme le reste. Il manque de quoi la retenir.
:::

:::carte ref=K07 kp=PRO-104.C5:references lire=def-absolue titre="Ce qui glisse et ce qui reste"
`B2` glisse en ligne et en colonne. `$B$2` reste. Le dollar retient ce qu'il précède : `B$2` retient la ligne 2, `$B2` retient la colonne B.
:::

:::exemple ref=K08 kp=PRO-104.C5:references pourquoi_apres=1 titre="Prévoir une copie"
On copie une formule d'une case vers une autre. On la réécrit sans toucher au clavier.
--- etape but="Mesurer le déplacement" ---
De C3 à E6 : deux colonnes vers la droite, trois lignes vers le bas.
--- etape but="Déplacer ce qui est libre" ---
Chaque lettre sans dollar avance de deux, chaque numéro sans dollar de trois.
--- etape but="Laisser ce qui est tenu" ---
Ce qui suit un dollar ne change pas.
:::

:::classer ref=K09 kp=PRO-104.C5:references titre="Où mettre le dollar ?"
La formule doit être copiée sur toute une grille.
--- apres ---
La question à se poser avant de copier : qu'est-ce qui doit avancer, qu'est-ce qui doit rester ?
:::

:::recap refs=K10 kp=PRO-104.C5:references titre="Sans regarder"
:::

## Six mois de caisse {#S3}

:::predire ref=K11 kp=PRO-104.C5:tresorerie confiance=oui titre="Il a vendu, a-t-il l'argent ?"
La brûlerie livre des restaurants, qui ne paient pas tous tout de suite.
--- apres ---
Vendre et encaisser sont deux dates. La caisse ne connaît que la seconde.
:::

:::carte ref=K12/1 kp=PRO-104.C5:tresorerie lire=def-treso titre="La caisse se chaîne"
**Fin = début + encaissé − payé.** La fin d'un mois devient le début du suivant : c'est cette référence qui relie les colonnes. Ici, 60 % des ventes sont encaissées dans le mois, le reste le mois d'après.
:::

:::estompe ref=K13 kp=PRO-104.C5:tresorerie montrer=1 parties=b,c titre="Deux mois, avec des trous"
Départ : 4 000 €. Ventes : 3 000 € puis 3 600 €, payées à moitié dans le mois. Paiements : 3 200 € par mois.
--- etape but="Fin du premier mois" ---
Encaissé 1 500 € : $4\,000 + 1\,500 - 3\,200 = 2\,300$ €.
--- etape but="Encaissé du second mois" ---
La moitié des ventes du mois, plus la moitié des précédentes.
--- etape but="Fin du second mois" ---
Repars de la fin du premier.
:::

:::carte ref=K14 kp=PRO-104.C5:tresorerie titre="À toi : le geste suivant"
Avant d'ouvrir le tableur, pense à l'ordre des gestes.
:::

:::fichier nom=tresorerie-a-construire.xlsx ref=K15 kp=PRO-104.C5:tresorerie titre="À toi de construire la caisse" corrige=tresorerie-corrige.xlsx
Sur ordinateur, 30 à 40 minutes. La feuille Hypothèses est remplie. Écris les formules de la feuille Calculs, mois 1 puis mois 2, copie jusqu'au mois 6, puis relie la feuille Résultats. Aucun nombre dans les formules, sauf 1. La première quantité vient des hypothèses ; les suivantes croissent.
--- apres ---
Compare tes formules du mois 2 avec le corrigé : les hypothèses doivent porter des dollars.
:::

:::carte ref=K16 kp=PRO-104.C5:tresorerie titre="À toi : et avec l'embauche ?"
Dans ton classeur, une seule saisie suffit : la ligne du salaire ajouté.
:::

:::carte ref=K17 kp=PRO-104.C5:hypotheses titre="À toi : le contrôle par zéro"
Avant de croire un modèle, donne-lui un cas dont tu connais la réponse.
:::

:::recap refs=K12/2,P2 kp=PRO-104.C5:tresorerie titre="Sans regarder"
:::

## Bousculer le modèle {#S4}

:::manipuler modele=fonction famille=affine m=0.8 p=-10.5 x=11 x_min=10 x_max=16 x_pas=0.25 nom_x="prix du kg" nom_y="résultat du mois" unite_x=€ unite_y=k€ masquer=racines sans=formule ref=K18 kp=PRO-104.C5:sensibilite titre="Quel prix pour ne plus perdre ?"
Premier mois : 800 kg, 5 € de coût par kg, 6 500 € de charges fixes. Règle le prix.
:::

:::carte ref=K19 kp=PRO-104.C5:sensibilite lire=def-sensibilite titre="Une à la fois, ou deux en table"
Pour comparer des hypothèses, on les bouge **une à la fois**, de la **même proportion**. Pour voir deux hypothèses ensemble, on dresse une table : l'une en lignes, l'autre en colonnes.
:::

:::carte ref=K20 kp=PRO-104.C5:sensibilite titre="À toi : une case de la table"
Le résultat d'un mois vaut quantité × (prix − coût) − charges fixes.
:::

:::carte ref=K21 kp=PRO-104.C5:references titre="À toi : la formule de toute la table"
Une seule formule, écrite une fois, copiée partout.
:::

:::predire ref=K22 kp=PRO-104.C5:levier confiance=oui titre="Quel levier ?"
Chaque hypothèse s'améliore de 10 %, seule. Parie avant de calculer.
--- apres ---
Le prix touche toutes les ventes sans ajouter un centime de coût. Vérifie-le sur ton classeur.
:::

:::carte ref=K23 kp=PRO-104.C5:levier titre="À toi : mesurer le levier prix"
Sur ordinateur : reprends ta caisse, sans le salaire. Change seulement le prix, puis remets-le.
:::

:::piege ref=K24 kp=PRO-104.C5:levier confiance=oui titre="10 % de quoi ?"
--- apres ---
Un levier fort n'est pas toujours facile à bouger. Le modèle dit l'effet, pas si les clients accepteront.
:::

:::fichier nom=campagne-a-construire.xlsx ref=K25 kp=PRO-104.C5:sensibilite titre="Second cas : lancer une campagne"
Sur ordinateur, 20 minutes. La brûlerie lance une boutique en ligne. Calcule les clics, les commandes puis le gain dans la feuille Calculs, sans écrire un nombre.
--- apres ---
Clics = budget ÷ coût par clic. Commandes = clics × taux. Gain = commandes × marge − budget − frais.
:::

:::travail duree=30 titre="La table de la campagne" fichier=campagne-a-construire.xlsx
Ajoute une table à deux entrées : coût par clic en lignes (0,50 € ; 0,80 € ; 1,10 €), taux d'achat en colonnes (1 %, 2 %, 3 %). Écris deux phrases pour la gérante.
--- grille ---
- Aucune formule ne contient un nombre tapé à la place d'une hypothèse.
- Une seule formule, copiée, remplit toute la table.
- Les cases qui perdent de l'argent sont repérées.
- Les deux phrases disent ce qu'il faut vérifier en premier.
:::

:::recap refs=K31 kp=PRO-104.C5:sensibilite titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K26 kp=PRO-104.C5:levier titre="À toi : de tête, quel levier ?"
Moins d'une minute, sans tableur.
:::

:::carte ref=K27 kp=PRO-104.C5:tresorerie confiance=oui titre="À toi : la croissance qui assèche"
Les ventes doublent. La gérante se réjouit.
:::

:::carte ref=K28 kp=PRO-104.C5:sensibilite titre="À toi : le point mort de la campagne"
La question que posera toute personne qui paie la publicité.
:::

:::carte ref=K29 kp=PRO-104.C5:hypotheses titre="À toi : le classeur d'un autre"
On te transmet un modèle la veille d'une réunion.
:::
