## Trois pièces de moins {#S1}

:::mission ref=K01 kp=LOG-103.C3:agir retour=S5 titre="Dix-sept heures, allée 4"
Le vendeur est au téléphone avec le client. Il te fait signe : alors, c'est bon ?
--- apres ---
**Un écart se vérifie avant de se corriger.** On bloque, on recompte sans regarder l'écran, on cherche la cause. On corrige ensuite l'écran avec un motif, même « cause inconnue », et on débloque. Reste à changer le geste.
:::

:::predire ref=K02 kp=LOG-103.C3:ecart titre="Le total tombe pile"
Le directeur sourit et range son stylo.
--- apres ---
**Un total juste peut cacher des étagères fausses.** Les erreurs en plus et en moins s'effacent dans la somme. Le client, lui, commande un article précis.
:::

## Mesurer un écart {#S2}

:::carte ref=K04 kp=LOG-103.C3:ecart titre="Plus ou moins"
Un écart a une taille et un signe.
:::

:::estompe ref=K03 kp=LOG-103.C3:ecart montrer=0 titre="Cinq étagères"
**L'idée** : compare étagère par étagère, jamais les totaux seuls.
--- etape but="La part des étagères justes" ---
Combien ont le même chiffre des deux côtés ?
--- etape but="Les pièces d'écart" ---
Une pièce en trop compte autant qu'une pièce en moins.
--- etape but="Ce que vit le client" ---
Il veut un article, pas un total.
:::

:::exemple ref=K05/3 kp=LOG-103.C3:ecart pourquoi_apres=1 titre="Quatre-vingts étagères comptées"
Vingt sont fausses. Quelle est l'exactitude ?
--- etape but="Les étagères justes" ---
$80 - 20 = 60$.
--- etape but="La part" ---
$60 \div 80 = 75$ % : une étagère sur quatre trompe celui qui lit l'écran.
:::

:::piege ref=K06 kp=LOG-103.C3:ecart confiance=oui titre="Des vis et des moteurs"
Deux lignes en rouge sur la feuille du matin.
--- apres ---
**Le nombre de pièces ne dit pas l'importance de l'écart.** Regarde aussi la valeur, et la part du stock qui manque. Beaucoup d'équipes acceptent un petit écart sur les vis, et aucun sur les moteurs.
:::

:::carte ref=K07 kp=LOG-103.C3:ecart titre="Il y en a trop"
Tu recomptes. Elles sont bien là.
:::

:::recap refs=P1,K05/1 kp=LOG-103.C3:ecart titre="Deux parts à calculer"
:::

## Compter un peu chaque jour {#S3}

:::carte ref=K10 kp=LOG-103.C3:tournant titre="Le grand inventaire"
Une fois par an, on ferme, on commande des pizzas, on compte.
:::

:::predire ref=K13 kp=LOG-103.C3:tournant titre="Lequel surveiller ?"
Tu n'as pas le temps de tout compter aussi souvent.
--- apres ---
**Compte plus souvent ce qui bouge.** On compte quelques étagères chaque jour, et les plus actives reviennent plus vite. Cela s'appelle le comptage tournant. Le prix compte aussi : chaque entrepôt écrit sa règle.
:::

:::estompe ref=K08 kp=LOG-103.C3:tournant montrer=0 titre="Un plan pour 600 articles"
**L'idée** : classe, choisis les passages, puis vérifie que le plan tient dans le temps de l'équipe.
--- etape but="Choisir la classe" ---
Relis les « ou » et les « et » de la règle.
--- etape but="La charge de l'année" ---
Pour chaque classe : les articles, fois les passages. Puis additionne.
--- etape but="Faire tenir le plan" ---
Pars de ce que l'équipe peut faire en un an.
:::

:::manipuler ref=K09 kp=LOG-103.C3:tournant modele=fonction famille=affine m=25 p=0 x=5 x_min=0 x_max=40 x_pas=1 y_min=0 y_max=1000 niveau=500 nom_x="jours" nom_y="étagères comptées" sans=formule masquer=antecedent titre="Jour après jour"
La même petite tâche chaque matin. Avance le curseur.
:::

:::exemple ref=K11/3 kp=LOG-103.C3:tournant pourquoi_apres=1 titre="Deux rythmes de comptage"
120 articles comptés 5 fois, 1 800 comptés une fois, 240 jours.
--- etape but="Les comptages de l'année" ---
$120 \times 5 + 1\,800 = 2\,400$.
--- etape but="Par jour" ---
$2\,400 \div 240 = 10$ comptages par jour.
:::

:::piege ref=K12 kp=LOG-103.C3:tournant confiance=oui titre="Le bon moment"
L'étagère se vide pendant la semaine et se remplit le lundi.
--- apres ---
**Moins il y a de pièces, plus le comptage est rapide et sûr.** Une étagère presque vide se compte en quelques secondes. L'erreur se voit aussi avant la rupture, c'est-à-dire avant qu'il n'y ait plus rien.
:::

:::recap refs=P2,K11/1 kp=LOG-103.C3:tournant titre="Combien par jour ?"
:::

## Remonter à la cause {#S4}

:::carte ref=K14 kp=LOG-103.C3:cause titre="Douze d'un coup"
Avant de fouiller, regarde le nombre.
:::

:::classer ref=K15 kp=LOG-103.C3:cause titre="Trois écarts, trois histoires"
Chaque écart laisse un indice : sa taille, son signe, son voisin.
:::

:::carte ref=K16 kp=LOG-103.C3:cause titre="L'enquête"
Quatre gestes, un seul ordre qui tient debout.
:::

:::exemple ref=K18/3 kp=LOG-103.C3:cause pourquoi_apres=1 titre="Refaire l'histoire de l'étagère"
120 au dernier comptage juste, 60 reçues, 84 sorties, 88 comptées.
--- etape but="Ce qu'il devrait y avoir" ---
$120 + 60 - 84 = 96$.
--- etape but="Ce qui manque" ---
$96 - 88 = 8$ pièces, perdues entre ces deux dates.
:::

:::piege ref=K17 kp=LOG-103.C3:cause confiance=oui titre="Le matin où Nadia compte"
Tout le monde regarde Nadia.
--- apres ---
**Celui qui trouve un écart n'est pas celui qui l'a fait.** Si compter attire des ennuis, plus personne ne signalera rien, et l'écran restera faux.
:::

:::carte ref=K19 kp=LOG-103.C3:cause titre="Cinquante écarts, une liste"
Chaque écart a été noté avec sa cause.
:::

:::recap refs=P3,K18/1 kp=LOG-103.C3:cause titre="Entrées et sorties"
:::

## Bloquer, recompter, corriger {#S5}

:::carte ref=K23 kp=LOG-103.C3:agir titre="Stop, on ne vend plus"
Bloquer protège les clients, et gêne tout le monde.
:::

:::carte ref=K20 kp=LOG-103.C3:agir titre="La fiche du collègue"
Il va compter la même étagère, après toi.
:::

:::carte ref=K26 kp=LOG-103.C3:agir titre="À deux sur l'étagère"
Tu en es à vingt-deux. Une main passe devant toi.
:::

:::estompe ref=K21 kp=LOG-103.C3:agir montrer=0 titre="Retour dans l'allée 4"
**L'idée** : chercher la cause, corriger l'écran, débloquer, puis changer le geste.
--- etape but="Ce que l'on pourra promettre" ---
Pars du chiffre vérifié, retire ce qui n'est plus libre.
--- etape but="L'écran, après l'enquête" ---
Pense à celui qui relira cette ligne dans un mois.
--- etape but="Le prochain écart" ---
À quel moment précis l'erreur est-elle née ?
:::

:::piege ref=K22 kp=LOG-103.C3:agir confiance=oui titre="Les deux chiffres sont d'accord"
La ligne rouge a disparu de l'écran.
--- apres ---
**Corriger le chiffre n'est pas corriger la cause.** Un article que l'on ajuste chaque mois raconte un geste à changer. Regarde ceux qui reviennent.
:::

:::exemple ref=K24/3 kp=LOG-103.C3:agir pourquoi_apres=1 titre="Le prix d'un stock faux"
500 commandes, 4 % d'échecs, 12 € par échec.
--- etape but="Les commandes ratées" ---
4 % de 500 : 20 commandes.
--- etape but="Le coût" ---
$20 \times 12 = 240$ € par mois, sans compter les clients qui ne reviennent pas.
:::

:::carte ref=K25 kp=LOG-103.C3:agir titre="Tout en haut"
Il ne reste qu'une étagère sur ta liste.
:::

:::recap refs=P4,K24/1 kp=LOG-103.C3:agir titre="Promettre, chiffrer"
:::

## Comme en entretien {#S6}

:::carte ref=K27 kp=LOG-103.C3:ecart titre="Un très beau chiffre"
Le recruteur l'annonce avec fierté et attend ta réaction.
:::

:::predire ref=K28 kp=LOG-103.C3:cause titre="Trente pièces en moins"
La question est posée d'un ton léger. Elle ne l'est pas.
--- apres ---
**Garde les causes ouvertes tant que tu n'as pas lu les traces.** On écoute ta méthode, et la façon dont tu parles d'une équipe absente.
:::

:::carte ref=K30 kp=LOG-103.C3:tournant titre="Une personne, trois mille articles"
On te tend une feuille et un crayon.
:::

:::predire ref=K29 kp=LOG-103.C3:agir titre="Votre premier mois"
Tu ne connais encore ni l'équipe, ni les étagères.
--- apres ---
**Mesurer, classer les causes, régler la première.** Donne un ordre et une date. Un plan modeste que l'on peut tenir rassure plus qu'un grand nettoyage.
:::

:::recap refs=K18/2 kp=LOG-103.C3:cause titre="Avant de partir"
:::
