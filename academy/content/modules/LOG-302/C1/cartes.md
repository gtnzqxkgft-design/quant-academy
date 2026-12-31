## Une seule punaise {#S1}

:::mission ref=K01 kp=LOG-302.C1:centre retour=S2 titre="Où planter la punaise ?"
Une carte, trois villes, un seul entrepôt. La décision durera des années, et chaque camion la paiera, chaque jour.
--- apres ---
**Un entrepôt se place avec des volumes, pas avec des villes.** Une moyenne célèbre donne une réponse en une minute, et elle suit trop les clients lointains. Le point le moins cher obéit à une autre règle : celle de la moitié. Ensuite viennent la route, le loyer et les gens.
:::

:::predire ref=K02 kp=LOG-302.C1:moinscher titre="Entre le gros et le petit"
Deux clients, une route de 100 km. Tire l'entrepôt avec ton doigt, et arrête-toi où tu veux.
--- apres ---
**Le gros client gagne tout.** Chaque kilomètre qui t'éloigne de lui coûte 50 et n'en rapporte que 20. On n'a donc aucune raison de faire le premier pas. La moyenne, elle, aurait fait 29 pas.
:::

## Peser chaque ville {#S2}

:::estompe ref=K03 kp=LOG-302.C1:centre montrer=0 titre="Trois villes sur une route"
**L'idée** : une moyenne où chaque ville parle aussi fort que son volume.
--- etape but="Le poids total" ---
Toutes les palettes.
--- etape but="La somme pesée" ---
Palettes fois position, ville par ville.
--- etape but="Le centre" ---
La somme, divisée par le poids total.
:::

:::piege ref=K04 kp=LOG-302.C1:centre confiance=oui titre="Diviser par trois"
Trois villes, trois positions, une moyenne. Le calcul tient sur un ticket de caisse.
--- apres ---
**Une moyenne simple suppose des clients égaux.** Avant de moyenner, demande toujours : égaux en quoi ? La même faute existe pour les notes, les prix et les rendements.
:::

:::exemple ref=K05/3 kp=LOG-302.C1:centre pourquoi_apres=1 titre="40 palettes ici, 10 là-bas"
La seconde ville est à 250 km.
--- etape but="La somme pesée" ---
$40 \times 0 + 10 \times 250 = 2\,500$.
--- etape but="Le centre" ---
$2\,500 \div 50 = 50$ km de la première. Elle pèse quatre fois plus, donc le centre est quatre fois plus près d'elle : 50 km d'un côté, 200 km de l'autre. Ce contrôle prend trois secondes.
:::

:::carte ref=K06 kp=LOG-302.C1:centre lire=def-centre titre="Deux directions"
Sur une route, une position est un nombre. Sur une carte, il en faut deux.
:::

:::predire ref=K07 kp=LOG-302.C1:centre titre="Le client qui grossit"
Lundi, un client appelle : il double ses commandes, dès le mois prochain. Regarde ta punaise.
--- apres ---
**Le centre suit les volumes, avec du retard.** Il avance vers le client, et chaque doublement le rapproche moins que le précédent. Refais ce petit calcul à chaque gros contrat : il prévient des années avant que l'entrepôt soit mal placé.
:::

:::carte ref=K08 kp=LOG-302.C1:centre titre="Aube, Brise et Cime"
Trois villes sur une vraie carte. On te demande une seule des deux directions.
:::

:::recap refs=P1,K05/1 kp=LOG-302.C1:centre titre="La moyenne pesée"
:::

## Le point qui coûte le moins {#S3}

:::carte ref=K09 kp=LOG-302.C1:moinscher lire=prop-majorite titre="Plus de la moitié"
Un seul client, 60 % des palettes. Tu n'as pas encore vu la carte.
:::

:::estompe ref=K10 kp=LOG-302.C1:moinscher montrer=0 titre="La moitié des palettes"
**L'idée** : on avance sur la route, et l'on s'arrête quand on a dépassé la moitié.
--- etape but="La moitié" ---
Le total des palettes, divisé par deux.
--- etape but="S'arrêter" ---
On compte, ville après ville.
--- etape but="Le coût" ---
Palettes fois distance, depuis ce point.
:::

:::piege ref=K11 kp=LOG-302.C1:moinscher confiance=oui titre="La méthode officielle"
Elle est dans les manuels, dans les logiciels, dans les présentations. Il ne voit pas pourquoi elle serait fausse.
--- apres ---
**Demande à une méthode ce qu'elle rend minimal.** Le centre pondéré réduit les carrés des distances. Ton budget, lui, paie des distances. Tant que les clients sont groupés, l'écart est petit. Avec un client lointain, il devient cher.
:::

:::exemple ref=K12/3 kp=LOG-302.C1:moinscher pourquoi_apres=1 titre="Trente kilomètres de trop"
45 palettes d'un côté, 15 de l'autre.
--- etape but="Celui qui perd" ---
$45 \times 30 = 1\,350$ de plus.
--- etape but="Celui qui gagne" ---
$15 \times 30 = 450$ de moins.
--- etape but="Le bilan" ---
900 palettes-kilomètres de plus, chaque semaine. Compte toujours les deux côtés : celui qui perd parle fort, celui qui gagne se tait.
:::

:::carte ref=K13 kp=LOG-302.C1:moinscher titre="Essayer chaque ville"
Une ligne manque dans le programme. Elle mesure un trajet, dans un sens ou dans l'autre.
:::

:::predire ref=K14 kp=LOG-302.C1:moinscher titre="Deux clients égaux"
Même volume, 100 km entre eux. Fais glisser l'entrepôt, et surveille le total.
--- apres ---
**Parfois, le transport n'a pas d'avis.** C'est une bonne nouvelle : tu peux choisir le site pour d'autres raisons, sans payer un kilomètre de plus. Une étude honnête le dit, au lieu d'inventer une préférence.
:::

:::recap refs=P2,K12/1 kp=LOG-302.C1:moinscher titre="Celui qui perd, celui qui gagne"
:::

## La carte et le terrain {#S4}

:::predire ref=K15 kp=LOG-302.C1:terrain titre="Un entrepôt sous l'eau"
Le calcul est terminé, vérifié deux fois. Tu poses la punaise. Elle flotte.
--- apres ---
**Un calcul de position donne une région, pas une adresse.** Personne ne signe un point sur une carte. On signe un terrain, avec une route, un voisin et un prix.
:::

:::estompe ref=K16 kp=LOG-302.C1:terrain montrer=0 titre="Autour de la montagne"
**L'idée** : passer de la carte au chauffeur.
--- etape but="La route" ---
Plus longue que la ligne droite.
--- etape but="Le temps" ---
Des kilomètres, divisés par une vitesse.
--- etape but="La journée" ---
Il faut livrer, puis rentrer.
:::

:::exemple ref=K17/3 kp=LOG-302.C1:terrain pourquoi_apres=1 titre="Trois livraisons à 250 km"
La route est 1,2 fois plus longue que la ligne droite.
--- etape but="Un aller" ---
$250 \times 1{,}2 = 300$ km.
--- etape but="Un aller-retour" ---
600 km.
--- etape but="La semaine" ---
$600 \times 3 = 1\,800$ km. Sur la carte, on lisait 750. Un budget bâti sur la carte aurait été faux de plus de moitié, et personne n'aurait trouvé d'erreur de calcul.
:::

:::manipuler ref=K18 kp=LOG-302.C1:terrain modele=fonction famille=affine m=1.4 p=10 x=50 x_min=0 x_max=200 x_pas=10 y_min=0 y_max=300 niveau=220 nom_x="ligne droite (km)" nom_y="trajet réel (km)" sans=formule masquer=antecedent titre="Le compas trop optimiste"
Éloigne le client, et regarde ce que dit le compteur du camion.
:::

:::carte ref=K19 kp=LOG-302.C1:terrain titre="De la carte au terrain"
Cinq étapes. L'une demande une minute, une autre demande des bottes.
:::

:::piege ref=K20 kp=LOG-302.C1:terrain confiance=oui titre="Trente kilomètres"
Sur l'écran, les deux villes se touchent presque. Le plan de tournée est superbe.
--- apres ---
**Une donnée fausse ne déclenche aucune alarme.** Ouvre la carte, et suis du doigt deux ou trois trajets choisis au hasard. Cinq minutes de ce contrôle valent mieux qu'un meilleur logiciel.
:::

:::recap refs=P3,K17/1 kp=LOG-302.C1:terrain titre="Aller, retour, par la route"
:::

## Comparer de vrais sites {#S5}

:::predire ref=K21 kp=LOG-302.C1:sites titre="Vingt kilomètres à côté"
Quatre clients en croix. Tu pousses l'entrepôt vers l'est, de 20 km. Avance un chiffre avant de calculer.
--- apres ---
**Autour du meilleur point, presque rien ne change.** Ce que l'on perd d'un côté, on le regagne presque de l'autre. Retiens-le pour toute ta carrière : le fond d'une cuvette est plat. On peut donc écouter d'autres raisons.
:::

:::estompe ref=K22 kp=LOG-302.C1:sites montrer=0 titre="Trois sites, trois totaux"
**L'idée** : un site coûte par la route et par le loyer.
--- etape but="Le site A" ---
Transport et loyer.
--- etape but="Le site B" ---
Le même calcul.
--- etape but="Le site C" ---
Combien lui manque-t-il pour gagner ?
:::

:::carte ref=K23 kp=LOG-302.C1:sites lire=def-sites titre="À égalité"
Deux terrains, le même total. La formule se tait. À toi de parler.
:::

:::exemple ref=K24/3 kp=LOG-302.C1:sites pourquoi_apres=1 titre="Un peu plus loin, moins cher"
A : 75 et 45. B : 80 et 33.
--- etape but="Les totaux" ---
A : 120. B : 113.
--- etape but="L'économie" ---
7 000 € par an. B coûte 5 de plus en transport, et 12 de moins en loyer. Écris toujours ces deux nombres : ce sont eux que l'on te demandera, pas le total.
:::

:::piege ref=K25 kp=LOG-302.C1:sites confiance=oui titre="Neuf ans"
Il a pris les seuls chiffres sûrs : ceux de l'an dernier. Il est prêt à signer.
--- apres ---
**Un entrepôt livre des clients futurs.** On remplace donc des chiffres sûrs et inutiles par des chiffres incertains et utiles. Puis on en essaie plusieurs. C'est le sujet du chapitre 5.
:::

:::carte ref=K26 kp=LOG-302.C1:sites titre="Quand A rattrape B"
B gagne aujourd'hui. Mais B roule plus. Cherche le prix du transport qui change tout.
:::

:::recap refs=P4,K24/1 kp=LOG-302.C1:sites titre="Le total, pas la moitié"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-302.C1:centre titre="« Un centre de gravité »"
La question paraît facile. C'est pour cela qu'on la pose en premier.
--- apres ---
**Donne la définition, puis la limite.** « Une position moyenne, pesée par les volumes. Elle rend minimaux les carrés des distances, donc elle suit trop les clients lointains. » Deux phrases, et l'on sait que tu as déjà réfléchi.
:::

:::carte ref=K28 kp=LOG-302.C1:moinscher titre="« Soixante-dix pour cent »"
Un seul client, presque toute l'activité. Il y a une réponse de calcul, et une réponse de responsable.
:::

:::piege ref=K29 kp=LOG-302.C1:terrain confiance=oui titre="« À vol d'oiseau ? »"
On attend un oui ou un non. Tu peux faire mieux.
--- apres ---
**La bonne précision dépend de la question.** Une distance approchée suffit pour écarter neuf régions sur dix. Elle ne suffit pas pour promettre une heure de livraison.
:::

:::carte ref=K30 kp=LOG-302.C1:sites titre="« Un pour cent de plus »"
On te reproche de ne pas avoir pris le meilleur. Tu l'as fait exprès.
:::

:::recap refs=K24/2 kp=LOG-302.C1:sites titre="Encore deux sites"
:::
