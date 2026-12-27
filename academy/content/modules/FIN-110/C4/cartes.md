## Première manche : seule sur l'eau {#S1}

:::mission ref=K01 kp=FIN-110.C4:cournot retour=S5 figure=estuaire titre="Une rivale au printemps"
Tu reprends Mouette. Ton prédécesseur a laissé un mot sur le bureau : « Ne baisse jamais le prix, c'est notre marge. » Au printemps, une rivale arrive. Aucun calcul pour l'instant : réponds au jugé, et dis à quel point tu es sûr.
--- apres ---
Il y avait deux erreurs à éviter. Croire qu'une rivale ne change rien, et croire que deux suffisent pour ramener le prix au coût. À deux, chaque place ajoutée abîme encore tes propres billets, mais la moitié du dégât tombe chez l'autre. Alors chacune en met trop pour garder le prix d'avant.
:::

:::predire ref=K02 kp=FIN-110.C4:recette-marginale titre="Le deux cent unième passager"
Commençons sans rivale. Le quai est plein de gens qui trouvent le billet trop cher. Tu veux en faire monter **un** de plus. Un seul prix est affiché, le même pour tous.
--- apres ---
Au chapitre sur les coûts, le prix ne bougeait pas : une unité de plus rapportait son prix. Ici, tu es seule. Pour vendre plus, tu dois baisser **ton** prix, et tous les autres passagers en profitent.
:::

:::carte ref=K03 kp=FIN-110.C4:recette-marginale lire=def-recette-marginale figure=un-passager-de-plus titre="La recette marginale"
**Recette marginale** (*marginal revenue*) : ce qu'une unité de plus ajoute à la recette. Deux morceaux : le prix payé par le nouveau, moins la baisse accordée à tous les autres. Quand cent vendeurs se partagent un marché, un seul ne fait pas bouger le prix : le second morceau disparaît.
:::

:::exemple ref=K04 kp=FIN-110.C4:recette-marginale pourquoi_apres=3 titre="Une formule au lieu de deux cents billets"
Demande de l'estuaire : $Q = 600 - 10P$. Ici, on lit la demande **à l'envers** : quel prix faut-il afficher pour remplir $Q$ places ? Voilà pourquoi, sur les figures, le prix est maintenant à la verticale.
--- etape but="Retourner la demande, car tu choisis combien remplir" ---
$10P = 600 - Q$, donc $P = 60 - 0{,}1Q$.
--- etape but="Écrire la recette : le prix, fois les places" ---
$R(Q) = 60Q - 0{,}1Q^2$. Elle dépend de la quantité $Q$, et non plus du prix.
--- etape but="Dériver, pour savoir ce qu'ajoute une place" ---
$R'(Q) = 60 - 0{,}2Q$. À $200$ places, $60 - 40 = 20$ € : ton résultat de tout à l'heure.
:::

:::predire ref=K05 kp=FIN-110.C4:monopole confiance=oui titre="Le mot du prédécesseur"
« Ne baisse jamais le prix. » Tu as maintenant deux nombres pour vérifier : ce que rapporte le passager suivant, et ce qu'il coûte.
--- apres ---
La marge d'un billet déjà vendu ne dit rien du suivant. Le mot sur le bureau confondait les deux. C'est le réflexe du chapitre sur les coûts, regarder l'unité suivante, avec cette fois un prix qui bouge.
:::

:::manipuler modele=fonction famille=affine ref=K06 kp=FIN-110.C4:monopole titre="Où s'arrêter de baisser ?" m=-0.2 p=60 x=200 x_min=100 x_max=300 x_pas=10 niveau=12 compare=affine compare_m=-0.1 compare_p=60 nom_a="recette marginale" nom_b="prix" nom_x="passagers par jour" nom_y="par passager" unite_y=€ sans=racines,formule masquer=antecedent,image_b trace=complet
Ajoute des passagers, dix par dix. « Recette marginale » : ce que rapporte le dernier. « Prix » : ce qu'ils paient tous. « Niveau » : ce que coûte un passager.
--- apres ---
Tu as baissé le prix de $4$ €, et tu gagnes plus. Le meilleur prix se lit en deux temps : la recette marginale touche la ligne du coût, et tu sais **combien** ; tu remontes à la droite du prix, et tu sais **à quel prix**.
:::

:::carte ref=K07 kp=FIN-110.C4:monopole lire=def-monopole titre="Le geste du monopole"
**Monopole** : un seul vendeur sur le marché. Il est **faiseur de prix** : ses quantités font bouger le prix. L'entreprise noyée parmi cent autres est **preneuse de prix** : elle le subit. Tu viens de faire tout le calcul sans le savoir ; remets-le dans l'ordre.
:::

:::exemple ref=K08 kp=FIN-110.C4:monopole pourquoi_apres=3 titre="Un atelier d'impression 3D"
Seul dans sa vallée (exemple fictif), il hésite : un tarif bas qui fait tourner les machines, ou un tarif haut ? Il affiche $P = 54 - 0{,}3Q$ pour vendre $Q$ pièces par semaine. Une pièce lui coûte $6$ €.
--- etape but="Trouver ce qu'ajoute une pièce" ---
$R'(Q) = 54 - 0{,}6Q$ : même départ que le prix, pente doublée.
--- etape but="S'arrêter quand elle ne rapporte plus que son coût" ---
$54 - 0{,}6Q = 6$, donc $Q = 80$.
--- etape but="Lire le prix sur la demande" ---
$P = 54 - 24 = 30$ €. Gain : $80 \times 24 = 1\,920$ €.
:::

:::estompe ref=K09 kp=FIN-110.C4:monopole montrer=1 parties=b,c titre="Une école de langue des signes"
La mairie aidera cette école si une heure de cours reste sous $30$ €. Encore faut-il que son meilleur prix passe dessous. La recette marginale est écrite ; la suite est pour toi.
--- etape but="Écrire la recette marginale" ---
$R(Q) = 38Q - 0{,}5Q^2$, donc $R'(Q) = 38 - Q$.
--- etape but="S'arrêter quand une heure ne rapporte plus que son coût" ---
$38 - Q = 10$, donc $Q = 28$.
--- etape but="Lire le prix sur la demande" ---
$38 - 0{,}5 \times 28 = 24$ €.
--- apres ---
La barre des $30$ € ne la gêne pas : son meilleur prix est déjà dessous. Une école seule ne prend donc pas « le plus cher possible » : elle s'arrête quand un prix plus haut vide trop de chaises.
:::

:::carte ref=K10 kp=FIN-110.C4:monopole titre="À toi : des serveurs à louer"
Un laboratoire veut calculer cette nuit et attend ton tarif. Plus aucune étape affichée : ni ton brouillon ni ta courbe ne l'intéressent, il veut un nombre.
:::

:::piege ref=K11 kp=FIN-110.C4:monopole confiance=oui titre="« Tu es seule, tu fais ce que tu veux »"
--- apres ---
Au-dessus d'un certain prix, les gens restent chez eux, font le tour par la route, ou traversent moins souvent. Le premier rival d'une entreprise seule, c'est le client qui renonce.
:::

:::carte ref=K12 kp=FIN-110.C4:monopole titre="Où ce modèle casse"
Notre calcul suppose **un seul prix** pour tous, un passager de plus qui coûte **toujours autant**, et une demande connue. Quatre nouvelles tombent sur ton bureau le même matin. Lesquelles touchent à l'une de ces trois hypothèses ?
--- apres ---
Une grosse marge ne prouve pas non plus un monopole : elle paie peut-être un bateau acheté l'an dernier. Le signe à chercher est ailleurs : que se passe-t-il quand l'entreprise monte son prix ?
:::

:::recap refs=K03,K10 kp=FIN-110.C4:monopole titre="Sans regarder"
:::

## Ce que la ville a perdu {#S2}

:::predire ref=K13 kp=FIN-110.C4:perte-seche titre="Celle qui reste sur le quai"
Le maire te convoque. « Vous gagnez trop. » Tu réponds que tes passagers sont libres. Il te montre alors le quai, et une personne qui n'est pas montée.
--- apres ---
Ton gain vient des autres passagers. Celle-là n'a rien payé, et toi, tu n'as rien reçu d'elle. Cet argent n'est dans aucune poche. Combien y en a-t-il, des personnes comme elle ?
:::

:::carte ref=K14 kp=FIN-110.C4:perte-seche lire=def-perte-seche figure=trois-parts titre="Trois parts, dont une pour personne"
**Perte sèche** (*deadweight loss*) : la valeur des échanges utiles qui n'ont pas lieu. Tu l'as croisée avec les taxes, au chapitre sur l'offre et la demande. Un échange est **utile** quand le client accepte de payer au moins ce qu'il coûte.
:::

:::estompe ref=K15 kp=FIN-110.C4:perte-seche montrer=1 parties=b,c titre="Mesurer le triangle"
Le maire veut un montant. Du passager numéro $240$ au numéro $480$, ce que chacun accepterait de payer descend en ligne droite. Le premier perdu valait bien plus que son coût ; le dernier, tout juste. La zone perdue est donc un triangle.
--- etape but="La base : les passagers qui manquent" ---
$480 - 240 = 240$.
--- etape but="La hauteur : l'écart entre le prix et le coût" ---
$36 - 12 = 24$ €.
--- etape but="L'aire" ---
$\dfrac{240 \times 24}{2} = 2\,880$ € par jour.
:::

:::classer ref=K16 kp=FIN-110.C4:perte-seche titre="Volé, ou évaporé ?"
Le maire mélange tout : ce que les clients paient en trop, et ce que personne ne touche. Trie pour lui.
--- apres ---
Un économiste compte les deux à part. L'argent qui change de poche pose une question de **justice** : qui le mérite ? Ce qui disparaît pose une question de **gâchis** : personne n'en profite.
:::

:::exemple ref=K17 kp=FIN-110.C4:perte-seche pourquoi_apres=4 titre="Une fois pour toutes, avec des lettres"
Demande $P = a - bQ$, coût d'une unité $c$, toujours le même et plus petit que $a$. Attention, les lettres ont changé de rôle depuis le chapitre sur l'offre et la demande : $a$ est ici le **prix** où plus personne n'achète.
--- etape but="Trouver la quantité du monopole" ---
$a - 2bQ = c$, donc $Q_m = \dfrac{a - c}{2b}$.
--- etape but="Trouver celle de la concurrence, où le prix vaut le coût" ---
$a - bQ = c$, donc $Q_c = \dfrac{a - c}{b}$ : le double.
--- etape but="Mesurer la hauteur : la marge" ---
$P - c = a - bQ_m - c = \dfrac{a - c}{2}$.
--- etape but="Prendre l'aire du triangle" ---
$\dfrac{1}{2} \times \dfrac{a - c}{2b} \times \dfrac{a - c}{2} = \dfrac{(a - c)^2}{8b}$.
:::

:::carte ref=K18 kp=FIN-110.C4:perte-seche titre="À toi : le parking du festival"
Un festival a confié toutes ses voitures à un seul propriétaire. Combien ce choix gâche-t-il, en euros ? Formule ou dessin, choisis : le dessin s'oublie moins vite.
:::

## Deuxième manche : répondre à l'autre {#S3}

:::predire ref=K19 kp=FIN-110.C4:nash titre="Un matin, cent vingt places en face"
Le printemps est là. Cormoran a amarré ses bateaux de l'autre côté du ponton. Même trajet, mêmes sièges, même coût. Ce matin, tu vois qu'elle ouvre $120$ places.
--- apres ---
Ses places sont là : elles tirent le prix vers le bas avant même que tu bouges. Tu te retrouves seule sur **ce qui reste** de la demande. Le geste est le même que dans la première manche, avec un point de départ plus bas.
:::

:::estompe ref=K20 kp=FIN-110.C4:nash montrer=1 parties=b,c titre="Et si elle en met deux cents ?"
Le lendemain, elle en ouvre $200$. Tes marins attendent ton chiffre avant de larguer les amarres. Le premier geste est fait : retirer ses places du prix.
--- etape but="Retirer du prix l'effet de ses places" ---
$60 - 0{,}1(200 + q) = 40 - 0{,}1q$.
--- etape but="Faire comme si tu étais seule sur le reste" ---
$40 - 0{,}2q = 12$, donc $q = 140$.
--- etape but="Lire le prix, avec toutes les places" ---
$60 - 0{,}1 \times 340 = 26$ €.
:::

:::carte ref=K21 kp=FIN-110.C4:nash lire=def-meilleure-reponse titre="La meilleure réponse"
**Meilleure réponse** : ce que tu as de mieux à faire, une fois connu le choix de l'autre. Face à $120$ places, c'était $180$ ; face à $200$, $140$. Quand elle en ajoute deux, tu en retires une : $q_1 = 240 - \dfrac{q_2}{2}$. Mais elle aussi te regarde. Que se passe-t-il, matin après matin ?
:::

:::manipuler modele=fonction famille=affine ref=K22 kp=FIN-110.C4:nash titre="Le point où plus personne ne bouge" m=-0.5 p=240 x=40 x_min=0 x_max=240 x_pas=20 y_min=0 y_max=480 compare=affine compare_m=-2 compare_p=480 nom_a="ta réponse" nom_b="ce qu'elle attend" nom_x="places de Cormoran" nom_y="places de Mouette" sans=racines,formule trace=complet
Règle les places de Cormoran. **Ta réponse** : ce que tu mets en face. **Ce qu'elle attend** : ce que tu devrais mettre pour qu'elle garde ce nombre sans regret. Cherche où les deux tombent d'accord.
--- apres ---
À gauche du croisement, elle voudrait en mettre plus. À droite, moins. Au croisement, chacune fait déjà ce qu'elle a de mieux à faire, **vu ce que fait l'autre**.
:::

:::carte ref=K23 kp=FIN-110.C4:nash lire=def-nash titre="Le test de Nash"
**Équilibre de Nash** : une situation où personne ne gagnerait davantage en changeant **seul**. Pour tester une situation, pose la même question à chaque joueur : « si l'autre ne bouge pas, est-ce que tu bouges ? » Un seul oui suffit pour la faire tomber.
:::

:::estompe ref=K24 kp=FIN-110.C4:cournot montrer=1 parties=b,c titre="La deuxième manche, en chiffres"
Deux entreprises qui vendent la même chose et choisissent leurs **quantités** en même temps : c'est le **duopole de Cournot**, du nom d'un mathématicien français. L'heure de vérité pour ta réponse du début : à quel prix t'arrêtes-tu ?
--- etape but="Trouver la quantité qui est sa propre réponse" ---
$q = 240 - \dfrac{q}{2}$, donc $q = 160$ chacune.
--- etape but="Lire le prix, avec les places des deux" ---
$60 - 0{,}1 \times 320 = 28$ €.
--- etape but="Compter le gain de chacune" ---
$(28 - 12) \times 160 = 2\,560$ €.
--- apres ---
Seule, tu affichais $36$ € et tu gagnais $5\,760$ €. À deux, le prix perd $8$ € et vous gagnez $5\,120$ € **ensemble**. Garde ces deux nombres en tête : ils vont donner une mauvaise idée à quelqu'un.
:::

:::carte ref=K25 kp=FIN-110.C4:cournot titre="À toi : deux loueurs de capteurs"
Les droites de Mouette ne servent plus : à toi de poser l'égalité. Une seule aide. Dans la recette marginale d'une société, la quantité de l'autre compte **une fois**, la sienne **deux fois**.
:::

:::piege ref=K26 kp=FIN-110.C4:cournot confiance=oui titre="Et si on affichait des prix ?"
--- apres ---
Mêmes bateaux, mêmes coûts, une règle changée, et le gain s'évapore. Quand les places sont fixées d'avance, personne ne vole tous les clients d'un coup. Deux stations d'essence face à face affichent un prix ; deux compagnies aériennes décident d'abord d'un nombre de sièges. Demande quel jeu on joue avant de compter les joueurs.
:::

:::pont ref=K27 kp=FIN-110.C4:nash domaine=finance titre="Deux clients et une banque"
Le même test marche sans aucune droite. Tu as de l'argent dans une banque, un inconnu aussi. Le soir, une rumeur court.
--- apres ---
Une **panique bancaire** : tout le monde court retirer, et chacun a raison de courir, puisque les autres courent. Rien n'a changé dans la banque, sauf ce que chacun croit des autres. C'est pourquoi beaucoup de pays garantissent les dépôts jusqu'à un plafond : en dessous, attendre n'est plus dangereux.
:::

:::recap refs=K28,K18 kp=FIN-110.C4:nash titre="Sans regarder"
:::

## Troisième manche : le pacte {#S4}

:::predire ref=K29 kp=FIN-110.C4:prisonnier titre="Un café avec Cormoran"
La directrice de Cormoran t'invite. « Seule, tu gagnais $5\,760$ €. À nous deux, on n'en fait plus que $5\,120$. Remettons $240$ places en tout, moitié-moitié. » Tu souris. Et sur le chemin du retour, tu comptes autre chose.
--- apres ---
Dans sa voiture, elle fait exactement le même calcul que toi.
:::

:::estompe ref=K30 kp=FIN-110.C4:prisonnier montrer=1 parties=b,c titre="Remplir les cases"
Tiens parole, ou trahis. Elle a les mêmes choix. Quatre cases, donc, et le prix change dans chacune. Première case : le prix est calculé.
--- etape but="Tu trahis, elle tient : le prix" ---
$280$ places en tout, donc $60 - 28 = 32$ €.
--- etape but="Ce qu'il lui reste, à elle" ---
$(32 - 12) \times 120 = 2\,400$ €.
--- etape but="Vous trahissez toutes les deux" ---
$320$ places, prix $28$ €, donc $16 \times 160 = 2\,560$ € chacune.
:::

:::predire ref=K31 kp=FIN-110.C4:prisonnier titre="Ce soir, chacune chez soi"
Le tableau est complet. Vous vous êtes serré la main, mais rien n'est signé. Et personne ne verra combien de places l'autre a ouvertes avant demain matin.
--- apres ---
C'est un **dilemme du prisonnier** : trahir est la meilleure réponse à tout, et pourtant, si les deux trahissent, les deux gagnent moins que s'ils avaient tenu parole. Le nom vient de deux suspects interrogés à part : chacun gagne à dénoncer l'autre.
:::

:::piege ref=K32 kp=FIN-110.C4:prisonnier confiance=oui titre="Deux stands, deux affiches"
--- apres ---
Les deux affiches s'annulent, et c'est l'imprimeur qui sourit. « Mettez-vous d'accord ! » Attention : entre concurrents, s'entendre sur un **prix** ou sur des **quantités** est interdit dans de nombreux pays, même autour d'un café, même sans rien signer.
:::

:::classer ref=K33 kp=FIN-110.C4:prisonnier titre="Trois jeux, quatre histoires"
Tous les jeux ne sont pas des pièges. Avant de parler de dilemme, regarde combien de cases tiennent debout.
:::

:::recap refs=K32,K13,K25 kp=FIN-110.C4:prisonnier titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::piege ref=K34 kp=FIN-110.C4:monopole confiance=oui titre="Un seul nombre sur la table"
:::

:::carte ref=K35 kp=FIN-110.C4:cournot titre="Le carburant monte : qui paie ?"
Une question classique sur l'inflation : quand un coût monte de $6$ €, le prix monte-t-il de $6$ € ? Écris ce que tu répondrais au jugé, puis calcule.
:::

:::carte ref=K36 kp=FIN-110.C4:monopole titre="La fusion qui promet une baisse"
Un banquier d'affaires défend la fusion devant le maire : « Moins de coûts, donc un billet moins cher. » Le maire se tourne vers toi. Donne-lui un prix, pas une opinion.
:::

:::carte ref=K37 kp=FIN-110.C4:cournot titre="Un rival moins bien armé"
Jusqu'ici, les deux étaient jumelles, et cela simplifiait tout. Si l'une des deux coûte plus cher, disparaît-elle ? Réponds au jugé, puis pose une égalité par compagnie.
:::

:::carte ref=K38 kp=FIN-110.C4:prisonnier titre="Combien de temps tient un pacte ?"
Le dilemme se jouait en un soir. Dans la vraie vie, on rejoue le lendemain. Combien de jours faut-il pour regretter une trahison ?
:::
