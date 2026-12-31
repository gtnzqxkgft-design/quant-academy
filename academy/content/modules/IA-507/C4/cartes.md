## Quarante ailes {#S1}

:::mission ref=K01 kp=IA-507.C4:rentable retour=S2 titre="Quarante ailes"
Un bureau d'études inventé. La machine tourne déjà, et le devis du programme appris est sur la table.
--- apres ---
**Un remplaçant se paie d'avance.** Sa vitesse de réponse ne suffit pas à décider. Il faut trois durées : la préparation, le calcul lent, la réponse apprise. Ici, le seuil était d'environ 250 formes.
:::

:::predire ref=K02 kp=IA-507.C4:domaine titre="Vingt mètres par seconde"
La question part. La réponse revient aussitôt.
--- apres ---
**Un remplaçant ne sait pas qu'il ne sait pas.** Il imite un calcul lent sur les cas qu'il a vus. Ailleurs, il prolonge. Son domaine appris doit donc être écrit à côté de lui, et contrôlé à chaque question.
:::

## Rembourser la préparation {#S2}

:::exemple ref=K03/3 kp=IA-507.C4:rentable pourquoi_apres=1 titre="Le seuil, pas à pas"
Préparation : 18 heures. Calcul lent : 32 minutes. Remplaçant : 2 minutes.
--- etape but="La même unité" ---
18 heures font 1 080 minutes.
--- etape but="Le gain d'un usage" ---
$32 - 2 = 30$ minutes.
--- etape but="Le seuil" ---
$1\,080 / 30 = 36$ usages. Avant, on perd du temps. Après, on en gagne.
:::

:::manipuler ref=K04 kp=IA-507.C4:rentable modele=fonction famille=affine m=0.05 p=0 x=200 x_min=0 x_max=1000 x_pas=50 y_min=0 y_max=50 niveau=30 nom_x="usages" nom_y="heures gagnées" sans=formule,racines masquer=antecedent titre="Jusqu'à la ligne"
Ajoute des usages. Quand la droite touche-t-elle la ligne de la préparation ?
--- apres ---
**La pente est le gain par usage.** Si le calcul classique devient plus rapide, la droite se couche, et le croisement s'éloigne.
:::

:::estompe ref=K05 kp=IA-507.C4:rentable montrer=0 titre="Un vrai écoulement"
**L'idée** : un gain par usage, une préparation, une division.
--- etape but="Le gain" ---
Une différence, pas un rapport.
--- etape but="La préparation" ---
Dans la même unité que le gain.
--- etape but="Le seuil" ---
Combien de gains dans la préparation ?
:::

:::carte ref=K06 kp=IA-507.C4:rentable lire=def-seuil titre="Le seuil, en code"
Trois durées entrent, un nombre d'usages sort.
:::

:::classer ref=K07 kp=IA-507.C4:rentable titre="Trois clients"
Le même remplaçant, trois besoins.
:::

:::piege ref=K08 kp=IA-507.C4:rentable confiance=oui titre="« 440 fois plus vite »"
Le rapport est juste. La conclusion ?
--- apres ---
Et avec cent études comme celle-ci ? **Le calcul classique prendrait 61 heures, contre un peu plus de 10.** Le même remplaçant devient rentable, sans avoir changé.
:::

:::recap refs=P1,K03/1 kp=IA-507.C4:rentable titre="Le seuil"
:::

## Apprendre tous les départs {#S3}

:::predire ref=K09 kp=IA-507.C4:famille titre="On déplace la flamme"
La barre est la même. La flamme a changé de place.
--- apres ---
**Un opérateur transforme une fonction en une autre.** Tout le départ entre, toute la solution sort. On n'apprend plus une solution, mais une famille. On appelle « opérateur neuronal » un réseau construit pour cela.
:::

:::exemple ref=K10/3 kp=IA-507.C4:famille pourquoi_apres=1 titre="Deux effets, une somme"
Coefficients appris : 0,6 et 0,4. Départ : 30 à gauche, 80 à droite.
--- etape but="La gauche seule" ---
$0{,}6 \times 30 = 18$.
--- etape but="La droite seule" ---
$0{,}4 \times 80 = 32$.
--- etape but="Ensemble" ---
$18 + 32 = 50$. Deux coefficients suffisent pour tous les départs, car les effets s'additionnent.
:::

:::estompe ref=K12 kp=IA-507.C4:famille montrer=0 titre="De l'équation à l'opérateur"
**L'idée** : un seul degré suivi avec soin répond pour tous.
--- etape but="Un pas" ---
La chaleur va du chaud vers le froid.
--- etape but="Deux pas" ---
L'écart n'est plus le même.
--- etape but="Un autre départ" ---
Chaque case apporte sa part.
--- etape but="Cent départs" ---
Qu'est-ce qui dépend du départ ?
:::

:::carte ref=K11 kp=IA-507.C4:famille lire=prop-somme titre="L'opérateur, en code"
Des réponses apprises, un départ jamais vu.
:::

:::carte ref=K13 kp=IA-507.C4:famille titre="Quand la somme échoue"
Le remplaçant additionne, comme pour la barre.
:::

:::carte ref=K14 kp=IA-507.C4:famille lire=def-fourier titre="Une couche de Fourier"
Un signal est une somme d'ondes, lentes ou rapides. L'opérateur neuronal de Fourier règle les ondes au lieu de régler chaque case.
:::

:::carte ref=K15 kp=IA-507.C4:famille titre="Tout essayer ?"
Un collègue veut remplir le tableau complet.
:::

:::recap refs=P2,K10/1 kp=IA-507.C4:famille titre="La famille"
:::

## Où il se trompe {#S4}

:::exemple ref=K16/3 kp=IA-507.C4:domaine pourquoi_apres=1 titre="Prolonger une droite"
Exemples : x = 1 et x = 5. La vraie loi est le carré. Question : x = 7.
--- etape but="La droite" ---
De 1 à 25 en 4 unités : la pente vaut 6. En 7, elle donne $25 + 12 = 37$.
--- etape but="L'écart" ---
La vraie valeur est 49, l'écart 12. Au milieu des exemples, en 3, il n'était que de 4.
:::

:::estompe ref=K17 kp=IA-507.C4:domaine montrer=0 titre="Une masse impossible"
**L'idée** : la même droite, dedans puis dehors.
--- etape but="Au milieu" ---
À égale distance des deux exemples.
--- etape but="L'erreur dedans" ---
La réponse moins la vraie valeur.
--- etape but="Dehors" ---
La droite continue avec la même pente.
--- etape but="L'alerte" ---
Que sait-on d'une masse ?
:::

:::carte ref=K20 kp=IA-507.C4:domaine titre="Un seul cas raté"
Le centième cas était l'orage.
:::

:::carte ref=K21 kp=IA-507.C4:domaine titre="Dix calculs de plus"
Le budget est maigre. L'emplacement compte.
:::

:::piege ref=K19 kp=IA-507.C4:domaine confiance=oui titre="« 1 % par pas »"
Chaque pas, pris seul, a passé le contrôle.
--- apres ---
Comment contrôler, alors ? **Sur la durée où il servira.** Compare la trajectoire enchaînée au calcul lent, sur quelques cas, jusqu'au dernier pas.
:::

:::carte ref=K18 kp=IA-507.C4:domaine lire=prop-enchaine titre="L'erreur qui se transmet"
L'équation peut gonfler un écart, ou l'effacer.
:::

:::recap refs=P3,K16/1 kp=IA-507.C4:domaine titre="Les erreurs"
:::

## Comparer honnêtement {#S5}

:::predire ref=K22 kp=IA-507.C4:reference titre="« Mille fois »"
Les deux durées sont exactes. L'annonce est imprimée en gras.
--- apres ---
**On compare à précision égale.** Un calcul classique a des réglages : la taille des cases, la longueur des pas. L'adversaire honnête est le réglage le plus rapide qui suffit au besoin.
:::

:::exemple ref=K23/3 kp=IA-507.C4:reference pourquoi_apres=1 titre="Régler l'adversaire"
Calcul très fin : 128 s. Remplaçant : 0,4 s. On divise trois nombres par 4.
--- etape but="Le travail épargné" ---
$4 \times 4 \times 4 = 64$ fois moins d'opérations.
--- etape but="Le calcul réglé" ---
$128 / 64 = 2$ s.
--- etape but="Le gain honnête" ---
$2 / 0{,}4 = 5$. L'annonce aurait dit 320.
:::

:::carte ref=K24 kp=IA-507.C4:reference titre="Le seuil recule"
Tu connaissais un seuil d'environ 16 400 usages.
:::

:::carte ref=K25 kp=IA-507.C4:reference titre="Le bon adversaire, en code"
Une liste de réglages, un seul à retenir.
:::

:::piege ref=K26 kp=IA-507.C4:reference confiance=oui titre="« Ils ne servent à rien »"
L'étude, publiée en 2024, circule dans l'équipe.
--- apres ---
D'où venaient ces 76 articles ? **Tous disaient battre une méthode classique.** Ce ne sont pas tous les travaux du domaine. La part de 79 % ne vaut que pour ceux-là.
:::

:::recap refs=P4,K23/1 kp=IA-507.C4:reference titre="La comparaison"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-507.C4:rentable titre="« À partir de quand ? »"
Elle a ouvert un tableur vide.
--- apres ---
Ajoute la limite : **« Le temps total ne décide pas de tout. Si la réponse doit arriver en un centième de seconde, le seuil ne compte plus. »**
:::

:::carte ref=K28 kp=IA-507.C4:famille titre="« Quelle différence ? »"
Deux noms proches, deux entrées différentes.
:::

:::predire ref=K29 kp=IA-507.C4:domaine titre="« Où se trompe-t-il ? »"
Il attend un endroit, pas un pourcentage.
--- apres ---
Termine par ce que tu fais dehors : **« Si la question sort du domaine, je relance le calcul lent. »** Le remplaçant et l'original travaillent ensemble.
:::

:::carte ref=K30 kp=IA-507.C4:reference titre="« Vous signez ? »"
Le contrat est prêt, le stylo aussi.
:::

:::recap refs=K03/2,K16/2 kp=IA-507.C4:rentable titre="Avant de partir"
:::
