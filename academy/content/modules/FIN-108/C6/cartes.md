## Belle semaine, vraiment ? {#S1}

:::mission ref=K01 kp=FIN-108.C6:valeur retour=S7 titre="Vendredi, 17 h 45"
Basile a un train à prendre. Il veut envoyer le résultat de la semaine avant de partir : « Le titre prend $2$ %, on gagne $91$ €. Belle semaine ! » Il te laisse la souris. Le message partira avec **ton** nom en bas.
--- apres ---
Un gain en dollars n'est pas un gain en euros : il faut deux photos en euros, chacune à son propre cours. Ensuite seulement, on dit d'où vient l'écart : le titre, le dollar, et le petit coin où les deux se croisent.
:::

:::predire ref=K02 kp=FIN-108.C6:valeur confiance=oui titre="Et s'il fallait tout vendre ce soir ?"
Oublie Basile un instant. L'acheteur est américain, il te paie en dollars. Ton loyer, lui, est en euros.
--- apres ---
Une position ne vaut pas ce que dit l'écran de New York. Elle vaut ce que tu aurais **en main**, dans ta monnaie, si tu la vendais maintenant.
:::

:::carte ref=K03 kp=FIN-108.C6:valeur lire=def-valeur titre="Une photo, pas un film"
**Valeur en euros** : nombre de titres × prix en dollars, divisé par le cours de l'euro. Tout est relevé au même instant, comme sur une photo. Une **position**, c'est ce que tu détiens, ou ce que tu dois.
:::

:::estompe ref=K04 kp=FIN-108.C6:valeur montrer=1 parties=b,c titre="Deux photos, une soustraction"
On reprend le message de Basile. La photo de ce soir est faite. Fais l'autre, puis dis-lui combien il a vraiment gagné.
--- etape but="Ce soir : le prix de ce soir, le cours de ce soir" ---
$5\,100 / 1{,}12 = 4\,553{,}57$ €.
--- etape but="Vendredi dernier : l'ancien prix, l'ancien cours" ---
$5\,000 / 1{,}10 = 4\,545{,}45$ €.
--- etape but="Arrivée moins départ" ---
$4\,553{,}57 - 4\,545{,}45 = 8{,}12$ €.
:::

:::piege ref=K05 kp=FIN-108.C6:valeur confiance=oui titre="Six heures d'écart"
Basile proteste : « $8$ €, c'est mieux que rien. » Puis tu vois d'où vient son cours de l'euro : relevé à $16$ h. Le titre, lui, a coté à New York jusqu'à $22$ h.
--- apres ---
Un prix et un cours relevés à deux heures différentes ne font pas une photo. Dans ton carnet, écris l'heure à côté de chaque nombre. Dans le reste du chapitre, tout est relevé au même instant.
:::

:::recap kp=FIN-108.C6:valeur refs=P1,K03/2 titre="Deux positions, de mémoire"
:::

## Deux moteurs {#S2}

:::predire ref=K06 kp=FIN-108.C6:deux-effets confiance=oui titre="Les dollars qui dorment"
Au fond du portefeuille, il y a aussi un compte en dollars. Personne n'y a touché de la semaine. « Ceux-là, au moins, ils n'ont rien fait », dit Basile.
--- apres ---
Rien n'a bougé sur le compte, et pourtant ces dollars achètent moins d'euros. Une position en dollars a donc **deux moteurs** : le prix du titre, et le dollar lui-même.
:::

:::carte ref=K07 kp=FIN-108.C6:deux-effets lire=def-effets titre="Coupe un moteur, écoute l'autre"
Un mécanicien ne fait pas tourner deux moteurs pour savoir lequel tousse. **Effet du prix** : le prix bouge, le cours reste figé à l'ancien. **Effet du change** : le cours bouge, le prix reste figé à l'ancien. Ici, le hasard a déjà coupé le premier.
:::

:::classer ref=K08 kp=FIN-108.C6:deux-effets titre="Combien de moteurs ?"
Avant de calculer quoi que ce soit, on regarde ce qui peut bouger. Quatre lignes, quatre réponses.
--- apres ---
Compter les moteurs prend cinq secondes et évite la moitié des erreurs. Pas de prix de marché, pas d'effet du prix. Pas de monnaie étrangère, pas d'effet du change.
:::

:::piege ref=K09 kp=FIN-108.C6:deux-effets confiance=oui titre="L'aller et le retour"
« L'euro gagne tant, donc le dollar perd autant. » Tout le monde l'a dit au moins une fois. Prends deux nombres simples et vérifie.
--- apres ---
Une hausse et la baisse qui l'annule n'ont pas le même pourcentage, parce qu'elles ne partent pas de la même base. Sur une semaine, l'écart est minuscule. Sur plusieurs années, il compte.
:::

:::pont ref=K15 kp=FIN-108.C6:deux-effets domaine=maths titre="Pourquoi l'ancien cours est-il en haut ?"
Voici l'écriture qui règle le piège une fois pour toutes. Elle a l'air à l'envers. Elle ne l'est pas.
--- apres ---
On note $c$ la variation du dollar en euros : $c = \frac{S_0}{S_1} - 1$, avec $S$ le nombre de dollars pour un euro. L'euro monte, $S_1$ grandit, $c$ devient négatif.
:::

:::manipuler modele=fonction famille=affine ref=K10 kp=FIN-108.C6:deux-effets titre="La hausse qui ne rapporte rien" m=0.9756098 p=-2.4390245 x=0 x_min=-2 x_max=6 x_pas=0.5 compare=affine compare_m=1 compare_p=0 nom_a="en euros" nom_b="en dollars" nom_x="hausse du titre" nom_y="rendement" unite_x=% unite_y=% sans=formule masquer=racines nom_zero="gain nul à"
L'euro a monté. Fais grimper le titre, demi-point par demi-point, jusqu'à ce que la droite « en euros » touche zéro.
--- apres ---
La droite en tirets raconte la même semaine, vue de New York. Entre zéro et cette hausse, le journal américain annonce un gain et ton compte en euros affiche une perte. Le titre doit d'abord courir aussi vite que l'euro.
:::

:::recap kp=FIN-108.C6:deux-effets refs=K07/2,K09/2 titre="Un seul moteur à la fois"
:::

## Le petit coin du rectangle {#S3}

:::predire ref=K11 kp=FIN-108.C6:decomposition confiance=oui titre="La formule effacée"
Quelqu'un a effacé une formule dans le classeur de l'équipe. La case « résultat » est vide. Basile, sûr de lui, veut la remplir de tête : « Le titre a baissé, c'est facile. »
--- apres ---
Deux moteurs peuvent tirer dans des sens contraires, et le plus fort gagne. Pour savoir **de combien** chacun a tiré, il faut les séparer.
:::

:::exemple ref=K12 kp=FIN-108.C6:decomposition pourquoi_apres=2 titre="Il manque $1{,}62$ €"
Retour à la semaine du train. Tu sépares proprement les deux moteurs, tu additionnes, et le compte ne tombe pas juste.
--- etape but="Le prix seul : l'euro reste à 1,10" ---
$100 \times (51 - 50) / 1{,}10 = +90{,}91$ €.
--- etape but="Le change seul : le titre reste à 50" ---
$5\,000 / 1{,}12 - 5\,000 / 1{,}10 = -81{,}17$ €.
--- etape but="La somme, contre les deux photos" ---
$90{,}91 - 81{,}17 = 9{,}74$ €. Les photos disent $8{,}12$ €.
:::

:::carte ref=K13 kp=FIN-108.C6:decomposition lire=prop-decomposition figure=rectangle titre="Un rectangle qui pousse de deux côtés"
La valeur en euros d'un titre est une aire : largeur, le prix ; hauteur, la valeur d'un dollar. Si les deux grandissent, il apparaît deux bandes, **et un coin**. En % du départ, le coin est le **produit** des deux variations.
--- apres ---
D'où la règle : rendement en euros $= r + c + r\,c$, avec $r$ pour le prix, $c$ pour le dollar. Si le prix monte pendant que le dollar baisse, la bande du dollar et le coin se retirent au lieu de s'ajouter.
:::

:::carte ref=K14 kp=FIN-108.C6:decomposition titre="La preuve tient en cinq lignes"
Le dessin convainc, la preuve oblige. En entretien, on peut te demander d'où sort le troisième morceau. Remets ces lignes dans l'ordre où tu les écrirais au tableau.
:::

:::estompe ref=K16 kp=FIN-108.C6:decomposition montrer=1 parties=b,c,d titre="Quatre contre quatre"
Le titre prend $4$ %, le dollar perd $4$ %. « Match nul », dit Basile. Tu as les outils pour vérifier.
--- etape but="Le prix seul" ---
$240 \times 1 / 1{,}20 = +200$ €.
--- etape but="Le change seul" ---
$6\,000 / 1{,}25 - 6\,000 / 1{,}20 = -200$ €.
--- etape but="Le petit coin" ---
$240 / 1{,}25 - 240 / 1{,}20 = -8$ €.
--- etape but="Le tout, en % du départ" ---
$-8 / 5\,000 = -0{,}16$ %.
:::

:::carte ref=K17 kp=FIN-108.C6:decomposition titre="À partir de quand le coin se voit-il ?"
Un euro soixante-deux, puis huit euros : pas de quoi en faire un chapitre. Le coin est-il toujours aussi discret ? Cherche la taille des mouvements où il pèse un point entier.
:::

:::pont ref=K18 kp=FIN-108.C6:decomposition domaine=finance titre="Une vraie année, cette fois"
Fini la fiction. En 2025, un fonds qui suit les grandes actions américaines a gagné près de $18$ % en dollars. Et pour quelqu'un qui compte en euros ? Cette fois, le petit coin n'est plus petit du tout.
--- apres ---
Oublie le coin, et deux points restent ici sans explication. Ces nombres racontent une année passée. Ils ne disent rien des suivantes.
:::

## Un total, deux tableaux {#S4}

:::piege ref=K19 kp=FIN-108.C6:convention confiance=oui figure=cascade titre="Deux tableaux sur la même table"
Lundi matin. Inès, de l'équipe voisine, a commenté la même semaine que Basile. Leurs lignes « change » sont différentes. Le ton monte.
--- apres ---
Avant de chercher une faute, compare les **totaux**. S'ils sont égaux, demande d'abord où chacun a rangé le produit. Ce chapitre lui donne sa propre ligne.
:::

:::carte ref=K20 kp=FIN-108.C6:convention lire=def-convention figure=quatre-coins titre="Deux chemins, même arrivée"
Basile mesure le change à l'**ancien** prix. Inès fait d'abord monter le titre, puis mesure le change au **nouveau** prix : le petit coin tombe dedans. Aucun n'a tort. Écris sous ton tableau la convention que tu suis.
:::

:::recap refs=P3,K20/2 titre="Le coin, puis son tiroir"
:::

## Cinq prix, un vendredi {#S5}

:::predire ref=K21 kp=FIN-108.C6:sens confiance=oui titre="Le carnet du vendredi soir"
Cinq prix, deux vendredis. Lis la colonne de droite avant de répondre.

| | avant | ce soir |
|---|---|---|
| Indice d'actions | $5\,000$ | $5\,050$ |
| Taux | $2{,}50$ % | $2{,}60$ % |
| Un euro, en dollars | $1{,}10$ | $1{,}12$ |
| Pétrole, en dollars | $70$ | $68$ |
| Obligation | $99{,}0$ | $98{,}6$ |
--- apres ---
L'indice raconte **le marché**. Le portefeuille raconte **ce que tu détiens**. Devant chaque prix, la bonne question n'est pas « ça monte ? », mais « et moi, je gagne quand ça monte ? ».
:::

:::carte ref=K25 kp=FIN-108.C6:sens lire=def-points titre="Les taux « bondissent »"
Basile a commenté la deuxième ligne du carnet. Un prix varie en %. Un taux est déjà un pourcentage : sa variation est une simple différence, en **points**. Rappel : un point vaut $100$ **points de base**.
:::

:::classer ref=K22 kp=FIN-108.C6:sens titre="Cinq lecteurs, le même journal"
Ils ont lu les cinq mêmes prix ce matin. Certains sourient, d'autres moins. Mets-toi à la place de chacun.
--- apres ---
« L'euro monte » n'est ni une bonne ni une mauvaise nouvelle. C'est une bonne nouvelle pour celui qui **doit** des dollars, une mauvaise pour celui qui en **attend**.
:::

:::carte ref=K23 kp=FIN-108.C6:sens lire=def-sens titre="J'ai vendu des euros, qu'est-ce que j'ai ?"
« J'ai vendu des euros » : sur un *desk* (une table d'opérations, dans une banque), la phrase piège les débutants. Vendre des euros contre des dollars, c'est **tenir des dollars**. Une fois que tu l'as traduite, tu connais déjà le sens.
:::

:::estompe ref=K24 kp=FIN-108.C6:sens montrer=1 parties=b,c,d titre="L'indice monte, et toi ?"
Tu avais deviné le signe. Reste le montant. La dernière question est la plus utile : que resterait-il si le dollar n'avait pas bougé ?
--- etape but="Titres et dollars" ---
$8{,}12 - 32{,}47 = -24{,}35$ €.
--- etape but="Les obligations" ---
$10 \times 1\,000 \times (0{,}986 - 0{,}990) = -40$ €.
--- etape but="Tout le portefeuille" ---
$-24{,}35 - 40 = -64{,}35$ €.
--- etape but="La même semaine, avec un euro resté à 1,10" ---
$90{,}91 + 0 - 40 = +50{,}91$ €. Le dollar a donc coûté $115{,}26$ €.
:::

:::recap kp=FIN-108.C6:sens refs=K23/2,P4 titre="Qui gagne, et de combien ?"
:::

## Deux phrases et un risque {#S6}

:::classer ref=K26 kp=FIN-108.C6:commentaire titre="Quatre phrases, quatre tiroirs"
Basile a jeté ses idées en vrac sur une feuille. Le nombre est bon, le calcul aussi. Reste à savoir ce que chaque phrase **fait**.
--- apres ---
Le mot qui sépare un risque d'un pari tient en deux lettres : **si**, écrit ou sous-entendu. Un risque mesure ce qui coûterait. Un pari raconte ce qui arrivera, et personne ne le sait.
:::

:::carte ref=K27 kp=FIN-108.C6:commentaire lire=def-phrases titre="Le message qui part sans correction"
Ta responsable lit ton message entre deux portes. **Fait** : combien, et entre quelles dates. **Cause** : quel moteur, pour combien. **Risque** : ce qui coûterait encore. Le reste, elle ne le lira pas.
:::

:::piege ref=K28 kp=FIN-108.C6:commentaire confiance=oui titre="Le tableau qui sait tout"
Les semaines passent, ton carnet se remplit. Basile feuillette les pages et s'emballe.
--- apres ---
Expliquer hier et annoncer demain sont deux métiers différents. Ta décomposition fait très bien le premier. Pour le second, elle n'a pas un seul nombre à donner.
:::

:::carte ref=K29 kp=FIN-108.C6:commentaire titre="Dernière relecture avant l'envoi"
Basile a réécrit son message du début. Il est bien meilleur. Six lignes, et il reste des erreurs. Prends un brouillon, vérifie chaque ligne, puis barre.
--- apres ---
Relire, ce n'est pas chercher les fautes d'orthographe. C'est refaire chaque nombre et vérifier chaque **sens**.
:::

:::recap refs=P5,K07/3 titre="Trier les faits, isoler le dollar"
:::

:::travail duree=20 titre="Ta première ligne de carnet"
Relève cinq vrais prix sur un site de Bourse : un indice d'actions, un taux, l'euro en dollars, le pétrole, un cinquième à toi. Invente une petite position en dollars, sans rien acheter. Vendredi prochain, reviens dix minutes : refais la photo, sépare prix, change et produit, puis écris tes deux phrases.
--- grille ---
- Chaque prix a sa date, son heure et sa source.
- Le prix du titre et le cours de l'euro sont relevés au même moment.
- La somme des trois effets redonne la différence entre les deux photos.
- La variation du taux est écrite en points, pas en %.
- Les deux phrases donnent un fait, une cause et un risque.
- Aucune phrase ne dit ce qu'un prix va faire.
--- apres ---
Dix minutes par semaine suffisent. Au bout de trois mois, tu auras douze vendredis à raconter, avec des nombres que tu as relevés toi-même.
:::

## Comme en entretien {#S7}

:::carte ref=K30 kp=FIN-108.C6:decomposition titre="« Séparez-moi ça »"
Une feuille blanche, un titre, deux dates. L'examinatrice veut trois réponses, et elle regarde surtout par quoi tu commences.
:::

:::carte ref=K31 kp=FIN-108.C6:sens titre="Vendeur d'euros, et content de l'être ?"
Une phrase courte, un sens caché. Dis d'abord à voix haute ce que la société **détient**. Le calcul vient après.
:::

:::piege ref=K33 kp=FIN-108.C6:deux-effets confiance=oui titre="La ligne rouge"
Aucun dollar dans cette question. L'examinateur pousse l'écran vers toi : la ligne est affichée en rouge.
--- apres ---
L'écran montre le prix. Le résultat comprend aussi tout ce qui a été versé en chemin.
:::

:::carte ref=K32 kp=FIN-108.C6:decomposition titre="Protégé, mais pas tout à fait"
Un contrat à terme fixe aujourd'hui le cours d'un échange futur. L'euro monte, mais tu avais signé : tu devrais donc toucher tout l'effet du prix. Compte, puis cherche ce qui manque.
:::

:::carte ref=K34 kp=FIN-108.C6:commentaire titre="Vingt secondes"
Ta responsable est debout devant ton bureau, le manteau sur le bras. Dis ta réponse à voix haute **avant** de lire les quatre propositions.
--- apres ---
Il reste un message, celui de Basile. Le train est parti, la souris est toujours dans ta main.
:::
