## Zéro erreur {#S1}

:::mission ref=K01 kp=IA-301.C1:general retour=S2 titre="Zéro erreur"
Mille appartements vus, mille prix justes. Le vendeur du programme sourit.
--- apres ---
**Apprendre, ce n'est pas réciter.** Un modèle se juge sur des cas qu'il n'a jamais vus : on met des exemples de côté, on choisit avec une partie, on juge une seule fois avec l'autre.
:::

:::predire ref=K02 kp=IA-301.C1:general titre="Le corrigé sous les yeux"
Deux élèves, quatre notes. Une seule compte vraiment.
--- apres ---
Une machine passe les deux mêmes examens : un sur les exemples **appris**, un sur des exemples **nouveaux**. Tout ce module tourne autour de l'écart entre les deux.
:::

## Un exemple, une réponse {#S2}

:::exemple ref=K03/3 kp=IA-301.C1:donnees figure=tableau pourquoi_apres=1 titre="Le tableau"
800 mails, 12 mesures chacun : longueur, nombre de liens…
--- etape but="Une ligne par mail" ---
On l'appelle un **exemple**.
--- etape but="Une colonne par mesure" ---
On l'appelle une **caractéristique**. X contient $800 \times 12 = 9600$ nombres. Les réponses sont à part, dans y : ce sont elles que l'on veut deviner.
:::

:::classer ref=K04 kp=IA-301.C1:donnees titre="Un nombre, ou une étiquette ?"
Demande-toi ce que tu veux lire à la sortie.
:::

:::carte ref=K05 kp=IA-301.C1:donnees titre="Sans rien savoir"
Aucune photo, aucune adresse. Il faut quand même répondre.
:::

:::carte ref=K06 kp=IA-301.C1:donnees titre="Couper le tableau"
Une petite étourderie ici, et tout le reste est faux.
:::

:::piege ref=K07 kp=IA-301.C1:donnees confiance=oui titre="La colonne magique"
Une seule colonne de plus, et tout s'éclaire. Trop ?
--- apres ---
Comment la repérer ? **Pour chaque colonne, demande : à quelle date est-elle remplie ?** Avant la décision, on garde. Après, on retire. On appelle cela une **fuite de données**.
:::

:::recap refs=P1,K03/1 kp=IA-301.C1:donnees titre="Les données"
:::

## Mesurer une erreur {#S3}

:::exemple ref=K08/3 kp=IA-301.C1:perte pourquoi_apres=1 titre="Deux prix ratés"
Vrais : 100 et 50. Prédits : 106 et 48.
--- etape but="Les carrés" ---
$6^2 = 36$ et $2^2 = 4$.
--- etape but="La moyenne" ---
$(36 + 4) / 2 = 20$. L'écart de 6 pèse neuf fois plus que l'écart de 2 : le carré s'acharne sur les grosses erreurs.
:::

:::estompe ref=K09 kp=IA-301.C1:perte montrer=2 titre="La perte, en deux lignes"
**L'idée** : comparer, élever au carré, faire la moyenne.
--- etape but="Comparer" ---
Prédit moins vrai, pour chaque exemple.
--- etape but="Élever au carré" ---
Le signe disparaît, les grosses erreurs grossissent.
--- etape but="Faire la moyenne" ---
Pour comparer deux fichiers de tailles différentes.
:::

:::manipuler modele=fonction famille=trinome ref=K10 kp=IA-301.C1:perte titre="Le creux" a=1 b=-8 c=30 x=9 x_min=0 x_max=10 x_pas=0.5 y_min=0 y_max=50 nom_x="ta réponse (jours)" nom_y="erreur moyenne" sans=racines,delta,formule masquer=sommet
Fais glisser ta réponse. La courbe donne l'erreur moyenne sur les trois livraisons.
--- apres ---
Même au creux, il reste une erreur de 14 : une réponse unique ne peut pas convenir à trois livraisons. Pour faire mieux, il faut des **caractéristiques**.
:::

:::carte ref=K11 kp=IA-301.C1:perte lire=prop-moyenne titre="Sans le carré"
Change la façon de compter l'erreur, et la meilleure réponse change.
:::

:::carte ref=K12 kp=IA-301.C1:perte titre="Quand c'est une étiquette"
Juste, ou faux. On compte les ratés.
:::

:::piege ref=K13 kp=IA-301.C1:perte confiance=oui titre="« Total : zéro »"
Quatre lignes dans un tableur, une somme en bas.
--- apres ---
Et si je veux garder l'unité ? **Prends la racine de l'erreur quadratique moyenne** : elle se lit en jours ou en euros, comme ce que tu prédis.
:::

:::recap refs=P2,K08/2 kp=IA-301.C1:perte titre="La perte"
:::

## Les cas jamais vus {#S4}

:::exemple ref=K14/3 kp=IA-301.C1:general figure=trois-parts pourquoi_apres=1 titre="Trois paquets"
2 000 exemples. 10 % pour le test, puis 20 % du reste pour la validation.
--- etape but="Après le test" ---
$2000 \times 0{,}9 = 1800$.
--- etape but="Après la validation" ---
$1800 \times 0{,}8 = 1440$ pour apprendre. On apprend avec le premier paquet, on compare avec le deuxième, on juge une fois avec le troisième.
:::

:::estompe ref=K15 kp=IA-301.C1:general montrer=0 titre="Le modèle qui récite"
**L'idée** : tester un perroquet sur du connu, puis sur du nouveau.
--- etape but="Sur du connu" ---
Il retrouve la même ligne.
--- etape but="Sur du nouveau" ---
Il prend la ligne la plus proche.
--- etape but="Ce que dit le zéro" ---
Compare tes deux réponses.
:::

:::carte ref=K16 kp=IA-301.C1:general titre="Le même, en Python"
Une seule ligne de code, deux résultats très différents.
:::

:::carte ref=K17 kp=IA-301.C1:general titre="De 2 à 30"
L'erreur est multipliée par quinze dès qu'on change d'exemples.
:::

:::classer ref=K18 kp=IA-301.C1:general figure=trois-courbes titre="Trois malades"
Deux nombres suffisent pour poser le diagnostic.
:::

:::piege ref=K19 kp=IA-301.C1:general confiance=oui titre="Deux cents essais"
Deux cents modèles, un gagnant, une belle note.
--- apres ---
Alors, comment choisir ? **Avec la validation. Le test reste fermé jusqu'à la fin**, et il ne sert qu'une fois.
:::

:::recap refs=P3,K14/1 kp=IA-301.C1:general titre="Les cas nouveaux"
:::

## Choisir un modèle {#S5}

:::exemple ref=K20/3 kp=IA-301.C1:modele pourquoi_apres=1 titre="Une droite pour les prix"
Prix = 3 × surface + 80. Un 70 m² s'est vendu 286.
--- etape but="La prédiction" ---
$3 \times 70 + 80 = 290$.
--- etape but="L'erreur au carré" ---
$(290 - 286)^2 = 16$. Un modèle, c'est une formule avec des nombres à régler. Ici, deux : 3 et 80.
:::

:::carte ref=K21 kp=IA-301.C1:modele titre="Ce que la machine cherche"
La formule est choisie par toi. Que lui reste-t-il à trouver ?
:::

:::estompe ref=K22 kp=IA-301.C1:modele montrer=2 titre="Apprendre, en quatre lignes"
**L'idée** : essayer plusieurs réglages, garder le moins mauvais.
--- etape but="Prédire" ---
La pente fois x.
--- etape but="Mesurer" ---
L'écart au carré, additionné sur tous les exemples.
--- etape but="Choisir" ---
La plus petite perte gagne.
:::

:::carte ref=K23 kp=IA-301.C1:modele titre="Il colle trop"
Deux remèdes. L'un coûte des données, l'autre de la liberté.
:::

:::carte ref=K24 kp=IA-301.C1:modele titre="Deux fiches identiques"
Même surface, même étage, même rue. Pas le même prix.
:::

:::carte ref=K25 kp=IA-301.C1:modele titre="Lequel garder ?"
Trois modèles, deux erreurs chacun. Le programme choisit.
:::

:::piege ref=K26 kp=IA-301.C1:modele confiance=oui titre="« Dix fois plus gros »"
Plus grand, plus cher, plus récent.
--- apres ---
Existe-t-il un meilleur modèle pour tout ? **Non.** Le meilleur dépend du problème et du nombre d'exemples. C'est pour cela que l'on mesure.
:::

:::recap refs=P4,K20/1 kp=IA-301.C1:modele titre="Le choix"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-301.C1:general titre="« Apprendre, c'est quoi ? »"
La première question, souvent. Elle paraît facile.
--- apres ---
Garde ta définition courte, puis donne un exemple : **« Une droite réglée sur mille ventes, jugée sur deux cents autres. »**
:::

:::predire ref=K28 kp=IA-301.C1:perte titre="« Pourquoi le carré ? »"
Il veut savoir si tu as compris, ou récité.
--- apres ---
S'il insiste : **« Avec des retards extrêmes, je prendrais la valeur absolue. La médiane ne se laisse pas tirer par un seul cas. »**
:::

:::carte ref=K29 kp=IA-301.C1:general titre="« 99 % »"
Le client est très fier de son nombre.
:::

:::carte ref=K30 kp=IA-301.C1:modele titre="« Par où commencer ? »"
Tout le monde attend un mot savant.
:::

:::recap refs=K14/2,K20/2 kp=IA-301.C1:general titre="Avant de partir"
:::
