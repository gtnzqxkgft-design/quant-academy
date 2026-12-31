## Le camion de 15 tonnes {#S1}

:::mission ref=K01 kp=IA-507.C6:dehors retour=S4 titre="Le camion de 15 tonnes"
Le chauffeur attend, moteur en marche. L'écran affiche un nombre et une marge. Tout est inventé, sauf la décision.
--- apres ---
**Une marge ne vaut que là où elle a été vérifiée.** Le réseau connaît le bruit de ses données. Il ne sait pas qu'il en est sorti. C'est à toi de mesurer cette distance, et de prévoir qui décide au-delà.
:::

:::predire ref=K02 kp=IA-507.C6:deux titre="Un dé, une pièce tordue"
Deux jeux de hasard, un carnet pour noter.
--- apres ---
**Deux sortes d'incertitude.** Le **hasard** reste, même quand on connaît la loi : on dit incertitude *aléatoire*. L'**ignorance** recule avec les données : on dit incertitude *épistémique*, du mot grec pour « savoir ».
:::

## Hasard ou ignorance {#S2}

:::exemple ref=K03/3 kp=IA-507.C6:deux pourquoi_apres=1 titre="Deux variances s'ajoutent"
Quatre mesures, chacune de variance 8. Le modèle est leur moyenne.
--- etape but="L'ignorance" ---
La moyenne se trompe un peu : $8 / 4 = 2$.
--- etape but="Le total" ---
La prochaine mesure a son propre bruit : $8 + 2 = 10$. Avec mille mesures, le 2 fond. Le 8 reste.
:::

:::carte ref=K06 kp=IA-507.C6:deux lire=def-sortes titre="La part de l'ignorance"
Quelle part de l'erreur peux-tu encore faire disparaître ?
:::

:::classer ref=K04 kp=IA-507.C6:deux titre="Trois erreurs, trois gestes"
Un étalon est un objet dont on connaît déjà la valeur.
:::

:::carte ref=K05 kp=IA-507.C6:deux titre="Répéter pour séparer"
Le modèle se trompe. Est-ce lui, ou les essais ?
:::

:::manipuler ref=K08 kp=IA-507.C6:deux modele=fonction famille=exponentielle u0=1 taux=1 x=0 x_min=0 x_max=7 x_pas=1 y_min=0 y_max=130 niveau=64 nom_x="jours" nom_y="erreur, en km" sans=formule masquer=antecedent titre="Un kilomètre au départ"
Avance jour par jour. Quand la courbe touche-t-elle 64 km ?
--- apres ---
**Le chaos** : une petite erreur de départ grossit très vite. Ici, un départ deux fois plus précis ne fait gagner qu'un jour. L'ignorance recule, mais elle se paie cher.
:::

:::piege ref=K07 kp=IA-507.C6:deux confiance=oui titre="« La nature tirera au sort »"
Cinq milliards d'années de calcul, et un pourcentage.
--- apres ---
De meilleures mesures aideraient-elles ? **Oui, surtout pour les temps proches.** Plus loin, la moindre erreur restante a le temps de grossir.
:::

:::recap refs=P1,K03/1 kp=IA-507.C6:deux titre="Les deux sortes"
:::

## Plusieurs réseaux, un désaccord {#S3}

:::predire ref=K09 kp=IA-507.C6:ensemble titre="D'accord ici, pas là"
Même recette, cinq départs tirés au hasard.
--- apres ---
**Un ensemble** : plusieurs réseaux entraînés à part. Leur désaccord sert d'indice d'ignorance. Il coûte autant d'entraînements qu'il y a de réseaux.
:::

:::estompe ref=K13 kp=IA-507.C6:ensemble montrer=0 titre="Apprendre son propre bruit"
**L'idée** : une sortie de plus, et une perte qui la règle.
--- etape but="Trop sûr de lui" ---
Remplace $v$ par 1.
--- etape but="Trop prudent" ---
Les deux termes comptent.
--- etape but="Le bon réglage" ---
Une pente nulle.
--- etape but="La limite" ---
Où cette perte est-elle calculée ?
:::

:::exemple ref=K10/3 kp=IA-507.C6:ensemble pourquoi_apres=1 titre="Bruit plus désaccord"
Réponses : 20 et 28. Bruit annoncé : 5.
--- etape but="Le désaccord" ---
La moyenne vaut 24. Chaque réponse en est à 4 : la variance vaut $4^2 = 16$.
--- etape but="Le total" ---
$5 + 16 = 21$. L'essentiel vient de l'ignorance : de nouvelles données aideraient.
:::

:::estompe ref=K12 kp=IA-507.C6:ensemble montrer=0 titre="Pourquoi on les ajoute"
**L'idée** : couper l'écart en deux, puis élever au carré.
--- etape but="Le carré" ---
Une identité que tu connais.
--- etape but="Le double produit" ---
Que devient-il en moyenne ?
--- etape but="Un réseau" ---
On garde ce qui n'est pas nul.
--- etape but="Tous les réseaux" ---
Une dernière moyenne.
:::

:::carte ref=K11 kp=IA-507.C6:ensemble lire=prop-total titre="Le partage, en code"
Une liste de réponses, une liste de bruits.
:::

:::piege ref=K14 kp=IA-507.C6:ensemble confiance=oui titre="« Cinq témoins »"
Cinq réponses identiques, sur cinq écrans.
--- apres ---
Comment rendre les témoins plus indépendants ? **Changer la forme du réseau, les données, ou la méthode.** Un calcul classique fait un bon sixième témoin.
:::

:::carte ref=K15 kp=IA-507.C6:ensemble titre="Quand la règle échoue"
Ils étaient d'accord à 0,2 près.
:::

:::recap refs=P2,K10/1 kp=IA-507.C6:ensemble titre="L'ensemble"
:::

## Hors du domaine {#S4}

:::predire ref=K17 kp=IA-507.C6:dehors titre="Lourd et rapide"
Deux nombres ordinaires, un couple étrange.
--- apres ---
**Le domaine appris** est la région où le modèle a vu des exemples. Il ne se résume pas à un minimum et un maximum : il peut avoir des trous et des coins vides.
:::

:::exemple ref=K16/3 kp=IA-507.C6:dehors pourquoi_apres=1 titre="Une première alerte"
Moyenne 10, écart-type 2. Question à 19.
--- etape but="L'écart" ---
$19 - 10 = 9$.
--- etape but="En écarts-types" ---
$9 / 2 = 4{,}5$. C'est très loin de ce qu'il a vu. L'alerte est simple, et elle rate les trous.
:::

:::estompe ref=K18 kp=IA-507.C6:dehors montrer=0 titre="Deux lois, trois mesures"
**L'idée** : fabriquer une rivale que les mesures ne voient pas.
--- etape but="Sur une mesure" ---
Regarde les facteurs.
--- etape but="Un peu plus loin" ---
Trois soustractions, un produit.
--- etape but="Très loin" ---
Le même calcul.
--- etape but="La leçon" ---
Que savent vraiment les trois mesures ?
:::

:::carte ref=K19 kp=IA-507.C6:dehors lire=def-domaine titre="L'exemple le plus proche"
Une alerte qui voit aussi les trous.
:::

:::carte ref=K20 kp=IA-507.C6:dehors titre="Le pendule trop écarté"
Aux petits angles, la règle marchait très bien.
:::

:::piege ref=K21 kp=IA-507.C6:dehors confiance=oui titre="« 1 mm près »"
Le camion de 15 tonnes est toujours là.
--- apres ---
Et un ensemble de réseaux ? **Il aide, s'il se contredit.** S'il est d'accord loin des données, tu n'as encore rien vérifié. Garde l'alerte de distance.
:::

:::recap refs=P3,K16/1 kp=IA-507.C6:dehors titre="Le domaine"
:::

## Valider avant de croire {#S5}

:::predire ref=K25 kp=IA-507.C6:valider titre="Ce que tu ne lis pas"
Une pile d'articles, presque tous heureux.
--- apres ---
**Les échecs absents faussent l'estimation.** Une étude de 2024 sur les équations de fluides dit avoir des indices de ce biais, pas une preuve. Avant un cas nouveau, demande aux auteurs ce qui n'a pas marché.
:::

:::exemple ref=K22/3 kp=IA-507.C6:valider pourquoi_apres=1 titre="La promesse et le compte"
300 mesures neuves et indépendantes, 225 dans les intervalles à 90 %.
--- etape but="Dehors" ---
$300 - 225 = 75$.
--- etape but="Prévu" ---
Une sur dix : 30, avec un écart-type d'environ 5. Il y en a 45 de trop : le hasard ne suffit pas à l'expliquer. Les intervalles sont trop étroits.
:::

:::carte ref=K23 kp=IA-507.C6:valider lire=def-couverture titre="La couverture, en code"
Compter ce qui tombe dans l'intervalle.
:::

:::carte ref=K24 kp=IA-507.C6:valider titre="La règle avant le résultat"
Le jury se réunit vendredi.
:::

:::piege ref=K26 kp=IA-507.C6:valider confiance=oui titre="« 1 % d'erreur »"
Huit machines, des milliers de mesures.
--- apres ---
Comment choisir ce que l'on met de côté ? **Comme l'usage futur.** Nouvelle machine : une machine entière. Année prochaine : la dernière année. Nouvelle température : toute une plage.
:::

:::recap refs=P4,K22/1 kp=IA-507.C6:valider titre="La validation"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-507.C6:deux titre="« Plus de données ? »"
Le budget de mesures est sur la table.
--- apres ---
Ajoute une limite : **« Répéter ne montre pas un appareil décalé. »** Pour cela, il faut un étalon ou un second instrument.
:::

:::predire ref=K28 kp=IA-507.C6:ensemble titre="« Pourquoi cinq ? »"
Chaque entraînement a un prix.
--- apres ---
En deux phrases : **le désaccord est une alerte utile ; son absence n'est pas un certificat.** Donne ensuite un exemple de défaut commun.
:::

:::carte ref=K29 kp=IA-507.C6:dehors titre="« Et au-dehors ? »"
Elle pense à la nuit où personne ne surveille.
:::

:::carte ref=K30 kp=IA-507.C6:valider titre="« Mieux que promis »"
Il attend un oui.
:::

:::recap refs=K10/2,K16/2 kp=IA-507.C6:ensemble titre="Avant de partir"
:::
