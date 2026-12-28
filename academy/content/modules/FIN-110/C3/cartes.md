## Quatre coûts pour une tonne {#S1}

:::mission ref=K01 kp=FIN-110.C3:arret retour=S6 titre="Lundi, 7 h : 175 € la tonne"
Tu remplaces Solène une semaine à la tête de Boisclair, une usine de granulés de bois (exemple fictif). Chaque matin, un prix s'affiche, le même pour toutes les usines du pays : le **cours**. Ce lundi, il s'est effondré. Octave, le propriétaire, appelle : « À ce prix, on vend à perte. Ferme tout. » Il attend ta réponse.
--- apres ---
Perdre $790$ € peut être la bonne décision, quand l'autre choix en coûte $1\,280$. On reste ouvert tant que chaque tonne rapporte plus que le bois et le courant qu'elle demande. Les coûts fixes sont dus dans les deux cas.
:::

:::predire ref=K02 kp=FIN-110.C3:couts confiance=oui titre="Et si on n'en faisait qu'une ?"
Octave tente un compromis : ne faire qu'une seule tonne, « pour limiter les dégâts ». Parie sur son prix de revient, tous coûts compris.
--- apres ---
Cinq fois plus chère que la tonne d'un jour ordinaire, sans le moindre gaspillage. Elle est simplement seule à payer les presses, le terrain et les contrats.
:::

:::carte ref=K03 kp=FIN-110.C3:couts lire=def-couts figure=bloc-fixe titre="Le bloc qui ne bouge pas"
Les **coûts fixes** ne dépendent pas de la production du jour. Les **coûts variables** la suivent. Ensemble, ils font le **coût total**, noté $C(q)$ pour $q$ tonnes. Divisé par $q$, il devient le **coût moyen total**. La partie variable, divisée par $q$, donne le **coût variable moyen**.
:::

:::classer ref=K04 kp=FIN-110.C3:couts titre="Et si on baisse le rideau ?"
Octave a déjà la main sur l'interrupteur. Imagine la journée fermée, et passe les factures une par une.
--- apres ---
Le chariot est le piège : il ne suit pas les tonnes, et pourtant il disparaît. Pour décider de fermer, la bonne question est donc : « que vais-je payer quand même ? »
:::

:::exemple ref=K05 kp=FIN-110.C3:couts pourquoi_apres=3 titre="Où sont passés 152 € ?"
À quatre tonnes, la tonne coûte $440$ €. À sept, elle n'en coûte plus que $288$. Démonte d'abord la journée à quatre tonnes.
--- etape but="La part du bloc fixe, par tonne" ---
$1\,280 / 4 = 320$ €.
--- etape but="La part du bois et du courant, par tonne" ---
$480 / 4 = 120$ €.
--- etape but="Le coût moyen total" ---
$320 + 120 = 440$ €.
:::

:::estompe ref=K06 kp=FIN-110.C3:couts montrer=1 parties=b,c titre="Dix tonnes : encore moins cher ?"
Partager semble magique. Alors pourquoi s'arrêter à sept ? À dix tonnes, les presses tournent la nuit, l'équipe fait des heures supplémentaires, et une machine finit par casser.
--- etape but="La part du bloc fixe, par tonne" ---
$1\,280 / 10 = 128$ €. Elle a bien fondu.
--- etape but="La part variable, par tonne" ---
$1\,800 / 10 = 180$ €. Elle a gonflé.
--- etape but="Le coût moyen total" ---
$128 + 180 = 308$ €. Plus cher qu'à sept tonnes.
:::

:::recap kp=FIN-110.C3:couts refs=K03/2,P1 titre="Deux coûts moyens, sans regarder"
:::

## Encore une ? {#S2}

:::predire ref=K07 kp=FIN-110.C3:marginal confiance=oui titre="L'éleveur au portail"
Lundi, 11 h. Sept tonnes sont prêtes. Un éleveur arrive au portail avec sa remorque : il en veut une huitième, pour la litière de ses chevaux, et il fixe son prix. « Trop bas », souffle Octave.
--- apres ---
Octave pensait au coût moyen. Cette moyenne mélange la huitième tonne avec sept autres, déjà faites. La bonne question est plus étroite : que change **celle-ci** ?
:::

:::carte ref=K08 kp=FIN-110.C3:marginal figure=carnet-cumul titre="Le carnet de Solène"
Dans un tiroir, tu trouves le carnet de Solène. Elle y note le bois et le courant dépensés **depuis le matin**, après chaque tonne. Ce que coûte **chaque** tonne, personne ne l'a écrit. À toi de le retrouver.
--- apres ---
La première chauffe les presses. Les suivantes en profitent. Les dernières fatiguent les machines et l'équipe. Le coût d'une tonne descend, puis remonte.
:::

:::manipuler modele=secante ref=K09 kp=FIN-110.C3:marginal titre="La tonne d'avant, la tonne d'après" f="5x^3 - 60x^2 + 280x + 1280" a=7 h=1 h_crans=-1,-0.5,-0.1,-0.01,0.01,0.1,0.5,1 x_min=5 x_max=9 nom_x="tonnes par jour" nom_y="coût total" unite_y=€ sans=formule y_min=1600 y_max=2600 masquer=derivee
La 7e tonne a coûté $135$ €, la 8e en coûterait $225$. Et un seul sac de plus ? Rapproche l'écart $h$ de zéro, des deux côtés.
--- apres ---
Tu viens de calculer une dérivée. Les économistes l'appellent **coût marginal** : ce que coûte un petit peu plus.
:::

:::carte ref=K10 kp=FIN-110.C3:marginal lire=def-marginal titre="Un vieil ami, sous un autre nom"
Le **coût marginal** (*marginal cost*) est la dérivée du coût total, notée $C'(q)$. Il se lit en euros par tonne ajoutée. Le carnet de Solène en donnait une version en marches d'escalier, une tonne à la fois.
--- apres ---
Les coûts fixes ont disparu en route. Le loyer ne dit rien de la tonne suivante. Retiens-le : le propriétaire du terrain va bientôt téléphoner.
:::

## Où s'arrêter {#S3}

:::predire ref=K11 kp=FIN-110.C3:prix-marginal confiance=oui titre="La première tonne perd de l'argent"
Reprends lundi à zéro, une tonne après l'autre. La toute première coûte $225$ € et se vend $175$ €. Octave triomphe : « Tu vois, on perd dès le départ ! »
--- apres ---
La première tonne est un ticket d'entrée. On le paie pour atteindre les suivantes, qui coûtent moins qu'elles ne rapportent.
:::

:::manipuler modele=fonction famille=trinome ref=K12 kp=FIN-110.C3:prix-marginal titre="Mardi, 7 h : 280 €" a=15 b=-120 c=280 x=2 x_min=0 x_max=10 x_pas=0.5 y_min=0 y_max=450 compare=affine compare_m=0 compare_p=280 nom_a="coût marginal" nom_b="cours" nom_x="tonnes par jour" nom_y="par tonne" unite_y=€ sans=delta,racines,sommet,formule trace=complet
Le cours rebondit. Avance vers la droite : la courbe dit ce que coûte un peu plus de production, la ligne ce que cela rapporte. Arrête-toi au bon endroit.
--- apres ---
Les deux lignes se touchaient aussi tout à gauche, à zéro. Deux égalités, un seul bon choix. La suite dit comment le reconnaître.
:::

:::carte ref=K13 kp=FIN-110.C3:prix-marginal lire=prop-prix-marginal titre="Avancer tant que ça rapporte"
Boisclair est trop petite pour faire bouger le cours $P$ : elle est **preneuse de prix**. Un peu plus de production rapporte $P$ et coûte $C'(q)$, par tonne. Si elle ouvre, elle avance donc jusqu'à $P = C'(q)$, là où le coût marginal **monte**. Faut-il ouvrir ? C'est l'affaire de vendredi.
:::

:::exemple ref=K14 kp=FIN-110.C3:prix-marginal pourquoi_apres=3 titre="Lundi, au kilo près"
Au carnet, tu avais compté en tonnes entières. L'équation permet de viser au kilo. Donne-t-elle la même réponse, à $175$ € ?
--- etape but="Écrire : cours = coût marginal" ---
$15q^2 - 120q + 280 = 175$, donc $15q^2 - 120q + 105 = 0$.
--- etape but="Diviser par 15" ---
$q^2 - 8q + 7 = 0$.
--- etape but="Résoudre" ---
Discriminant : $64 - 28 = 36$. Donc $q = \dfrac{8 - 6}{2} = 1$ ou $q = \dfrac{8 + 6}{2} = 7$.
:::

:::estompe ref=K15 kp=FIN-110.C3:prix-marginal montrer=1 parties=b,c titre="Mercredi : le grand froid"
On annonce moins douze, et tous les poêles du pays s'allument. Cours du matin : $415$ €. Octave ne téléphone plus, il attend.
--- etape but="L'équation, puis son discriminant" ---
$15q^2 - 120q + 280 = 415$. On range et on divise par $15$ : $q^2 - 8q - 9 = 0$. Discriminant : $64 + 36 = 100$.
--- etape but="La bonne solution" ---
$\dfrac{8 + 10}{2} = 9$ tonnes.
--- etape but="Le résultat du jour" ---
$3\,735 - 2\,585 = 1\,150$ €. Premier bénéfice de la semaine.
:::

:::manipuler modele=secante ref=K16 kp=FIN-110.C3:prix-marginal titre="L'équation peut mentir" f="1280 + (5x^3 - 60x^2 + 280x) - 175x" a=5 a_min=0 a_max=9 a_pas=1 h=1 h_crans=-1,1 x_min=-1 x_max=10 y_min=600 y_max=1500 sans=derivee,formule nom_x="tonnes par jour" nom_y="perte du jour" unite_y=€
Retour à lundi, $175$ €. La courbe montre la **perte** du jour : plus elle est basse, mieux c'est. L'écart $h = 1$, c'est une tonne de plus. Promène le point de zéro à neuf tonnes, puis arrête-le sur une.
--- apres ---
À une tonne, tu es en haut d'une bosse ; à sept, au fond du creux. La pente est nulle aux deux endroits. L'égalité trouve les deux ; le coût marginal qui **monte** désigne le bon.
:::

:::carte ref=K17 kp=FIN-110.C3:prix-marginal titre="Deviner l'usine d'en face"
Sapinette, l'usine concurrente, a d'autres machines, donc un autre coût marginal. Octave voudrait deviner combien elle produira la semaine prochaine. Cette fois, personne n'écrit la première ligne pour toi.
:::

:::recap kp=FIN-110.C3:prix-marginal refs=K07/2,K13/2,P2 titre="Moyenne ou marginal ? Sans regarder"
:::

## Fermer ou continuer {#S4}

:::predire ref=K18 kp=FIN-110.C3:arret confiance=oui titre="Vendredi : 90 €"
Le redoux est arrivé d'un coup : $100$ € jeudi, $90$ € ce matin. Octave ne crie plus. Il demande, tout bas : « Et là, on fait quoi ? »
--- apres ---
Fermer peut donc être le moins mauvais choix. Reste à trouver la frontière : en dessous de quel cours, exactement ?
:::

:::carte ref=K19 kp=FIN-110.C3:arret titre="Deux boutons, un même loyer"
Deux boutons : ouvrir, fermer. Le crédit et le terrain sont payés dans les deux cas, donc ils ne départagent rien. Regarde seulement ce que l'ouverture **ajoute** : l'argent des ventes, moins le bois et le courant.
:::

:::manipuler modele=fonction famille=trinome ref=K20 kp=FIN-110.C3:arret titre="Fais descendre le cours" a=5 b=-60 c=280 niveau=180 niveau_min=60 niveau_max=200 niveau_pas=10 x_min=0 x_max=12 y_min=0 y_max=300 nom_x="tonnes par jour" nom_y="coût variable moyen" unite_y=€ sans=delta,racines,sommet,formule
La courbe : le bois et le courant, par tonne. La ligne « niveau » : le cours. À $180$ €, de deux à dix tonnes, les ventes les paient. Baisse le cours jusqu'à ce qu'aucune quantité n'y arrive plus.
--- apres ---
Ce prix s'appelle le **seuil d'arrêt**. Boisclair le touche à six tonnes par jour. C'était le cours de jeudi, justement : ce jour-là, ouvrir ou fermer revenait au même.
:::

:::carte ref=K21 kp=FIN-110.C3:arret lire=def-seuils figure=deux-seuils titre="Perdre de l'argent, porte ouverte"
**Seuil d'arrêt** : le coût variable moyen le plus bas. En dessous, on ferme. **Seuil de rentabilité** : le coût moyen total le plus bas. Au-dessus, on gagne de l'argent. Entre les deux, on en perd, et on ouvre quand même. À toi, loin de la forêt.
:::

:::pont ref=K22 kp=FIN-110.C3:marginal domaine=maths titre="Ta moyenne connaît déjà la règle"
Une bonne note tire ta moyenne vers le haut, une mauvaise vers le bas. La **note suivante** joue le rôle du coût marginal ; la moyenne, celui du coût moyen.
--- apres ---
Et si la note suivante égale la moyenne ? La moyenne ne bouge plus. Garde cette idée pour la carte d'après.
:::

:::estompe ref=K23 kp=FIN-110.C3:marginal montrer=1 parties=b,c figure=trois-courbes titre="Deux coïncidences ?"
Le coût marginal coupe les deux coûts moyens exactement à leur point le plus bas : $100$ € à six tonnes, $280$ € à huit. Hasard ?
--- etape but="Dériver le coût moyen" ---
$\left(\dfrac{C(q)}{q}\right)' = \dfrac{q\,C'(q) - C(q)}{q^2} = \dfrac{1}{q}\left(C'(q) - \dfrac{C(q)}{q}\right)$.
--- etape but="Lire le signe" ---
Marginal sous la moyenne : la moyenne descend. Au-dessus : elle monte.
--- etape but="Trouver le point le plus bas" ---
Les deux sont égaux : $4q + 10 = 2q + 10 + \dfrac{72}{q}$, donc $q = 6$.
:::

:::piege ref=K24 kp=FIN-110.C3:arret confiance=oui titre="Le propriétaire du terrain appelle"
Le loyer augmente. Octave veut se rattraper en produisant davantage.
--- apres ---
Un coût fixe change ce que tu **gagnes**, pas ce que tu **fais**. Jusqu'au jour où le bail se termine : ce jour-là, il redevient un choix.
:::

:::carte ref=K25 kp=FIN-110.C3:arret titre="Vendredi soir, les comptes"
Octave compare ta semaine à la vieille habitude de la maison : sept tonnes tous les jours, sans regarder le cours. Il a laissé la case de vendredi en blanc.
--- apres ---
Et le rideau baissé dès lundi, comme il le voulait ? Cinq jours à $-1\,280$ €, soit $-6\,400$ €. Tout finit dans le rouge : un choix se compare à ce que les autres auraient donné, pas à zéro.
:::

:::recap kp=FIN-110.C3:arret refs=K19/2,K10/2,P3 titre="Trois questions avant de rendre les clés"
:::

## Quand d'autres usines arrivent {#S5}

:::predire ref=K26 kp=FIN-110.C3:offre confiance=oui titre="Et les autres, que font-elles ?"
Boisclair n'est pas seule. Toutes les usines du pays lisent le même cours, à la même heure, et chacune fait son calcul dans son coin.
--- apres ---
Personne n'a téléphoné à personne, et une quantité totale est sortie du cours. L'offre d'un marché, c'est cela : beaucoup de calculs comme le tien, additionnés.
:::

:::carte ref=K27 kp=FIN-110.C3:offre lire=def-offre figure=offre-usine titre="Deux euros de moins"
La **courbe d'offre** d'une usine dit, pour chaque cours, la quantité qu'elle choisit. Au-dessus du seuil d'arrêt, elle suit le coût marginal, là où il monte. En dessous : zéro. L'offre du marché additionne toutes les usines.
--- apres ---
La figure met le cours à l'horizontale. Beaucoup de manuels échangent les axes : tu y verrais la courbe du coût marginal, coupée sous $100$ €.
:::

:::predire ref=K28 kp=FIN-110.C3:long-terme confiance=oui titre="Le voisin a lu les comptes"
Imagine que le froid s'installe. Le cours reste à $415$ € pendant des mois. Dans le village d'à côté, quelqu'un additionne les bénéfices de Boisclair, et réfléchit.
--- apres ---
Un profit visible est un aimant. Quand rien n'empêche d'ouvrir ou de partir, on parle de **libre entrée**.
:::

:::manipuler modele=fonction famille=affine ref=K29 kp=FIN-110.C3:long-terme titre="Combien d'usines tiennent dans ce marché ?" m=-1.25 p=640 niveau=280 x=180 x_min=160 x_max=320 x_pas=4 nom_x="tonnes par jour" nom_y="cours" unite_y=€ sans=racines,formule masquer=antecedent
Au départ : vingt usines, neuf tonnes chacune, un cours de $415$ €. Fais entrer des tonnes jusqu'à la ligne « niveau », le seuil de rentabilité : là, plus personne n'a intérêt à venir.
--- apres ---
De vingt à trente-six usines, et plus aucun profit. Où est passé l'argent ? Chez les acheteurs, surtout : ils paient la tonne $135$ € de moins.
:::

:::carte ref=K30 kp=FIN-110.C3:long-terme lire=def-long-terme titre="« Alors je travaille pour rien ? »"
À **long terme**, tout peut changer : on construit, on vend, on s'en va. Des usines entrent tant qu'il reste un profit, d'autres sortent tant qu'il y a une perte. Si toutes ont les mêmes coûts, le cours revient au **coût moyen total le plus bas**. Octave blêmit : « Un profit nul ? »
:::

:::pont ref=K31 kp=FIN-110.C3:arret domaine=finance titre="Le droit de ne pas produire"
Une usine arrêtée garde un pouvoir : attendre. Cours bas ? Sa perte est connue d'avance. Cours haut ? Elle encaisse l'écart. Chaque matin, la même question : quel bouton ?
--- apres ---
Un droit de faire, sans obligation : la finance appelle cela une **option**. On estime de cette façon la valeur d'une centrale électrique que l'on n'allume que certains jours.
:::

:::carte ref=K32 kp=FIN-110.C3:prix-marginal titre="Là où la règle casse"
Toute la semaine reposait sur une phrase : « mon choix ne change pas le prix ». Elle supposait aussi qu'on ne stocke rien, et qu'arrêter est gratuit. Cherche le vendeur chez qui la première phrase est fausse.
--- apres ---
Et si l'entreprise choisit elle-même son prix ? Le calcul change, et le client le sent passer. C'est le prochain chapitre.
:::

## Comme en entretien {#S6}

:::piege ref=K33 kp=FIN-110.C3:marginal confiance=oui titre="« Produisez plus, la moyenne baissera »"
Nouveau décor, vieux conseil. On ne te donne que des moyennes : le nombre qui décide n'est écrit nulle part. Reconstruis-le, puis réponds au consultant en deux phrases.
:::

:::carte ref=K34 kp=FIN-110.C3:arret titre="Le gardien et les chariots"
Même usine, même lundi. Une ligne du contrat change, et peut-être la réponse avec elle.
:::

:::carte ref=K35 kp=FIN-110.C3:arret titre="Tenir, ou fermer ?"
Toute la semaine, arrêter était gratuit. En vrai, il faut rappeler l'équipe, remettre les presses en chauffe, retrouver les clients. Combien de temps vaut-il la peine d'attendre ?
:::

:::piege ref=K36 kp=FIN-110.C3:marginal confiance=oui titre="40 € pour un siège à 120 €"
Le recruteur change de décor, et parle vite. Cherche ce que ce passager change vraiment.
:::

:::carte ref=K37 kp=FIN-110.C3:prix-marginal titre="Un euro de plus"
Question de salle de marché : « le prix bouge d'un euro, combien gagnes-tu ? » Tout le monde commence à redériver. La réponse tient en une ligne.
:::
