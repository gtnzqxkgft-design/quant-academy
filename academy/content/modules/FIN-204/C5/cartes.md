## Une affaire trop belle {#S1}

:::mission ref=K01 kp=FIN-204.C5:parite-couverte retour=S6 titre="Deux pour cent, sans risque"
Un mardi matin, tu es assis à côté du **cambiste**, celui qui achète et vend des monnaies pour la banque. L'Amérique vient de relever ses taux par surprise. Le téléphone sonne : la patronne d'un chantier de voiliers. Un ami lui a trouvé « $2$ % sans risque ». Elle veut signer avant midi. Réponds au jugé et indique ta confiance.
--- apres ---
« Sans risque » : l'ami a raison. « Deux pour cent » : non. Le cours promis contenait déjà l'écart des deux taux. Une banque qui promettrait mieux se ferait vider les poches avant midi. Ta réponse à la patronne : « Vous ne perdrez rien, vous ne gagnerez rien, et vous aurez signé quatre papiers. »
:::

:::predire ref=K02 kp=FIN-204.C5:cotation confiance=oui titre="Deux guichets, un paquet de dollars"
Même matin, même minute. Un client américain vient de payer un voilier en dollars. La patronne veut des euros. Elle appelle deux banques, une de chaque côté de l'Atlantique, et elle note deux nombres.
--- apres ---
$\frac{1}{1{,}25} = 0{,}80$. Les deux banques disaient la même chose, chacune depuis chez elle. Un cours de change tout seul ne veut rien dire : il faut savoir **combien de quoi, pour un quoi**.
:::

:::carte ref=K03 kp=FIN-204.C5:cotation lire=def-cotation figure=deux-sens titre="Combien de quoi, pour un quoi"
**EUR/USD** $= 1{,}25$ : **un** euro vaut $1{,}25$ dollar. La première monnaie est l'unité, la seconde se compte. Le prix d'**une** unité étrangère, compté dans ta monnaie : cotation **directe**. Ce que vaut **une** unité de ta monnaie ailleurs : cotation **indirecte**. Le même cours change donc de nom selon qui le lit.
:::

:::piege ref=K04 kp=FIN-204.C5:cotation confiance=oui titre="Autant l'un, autant l'autre ?"
L'euro a bondi face au dollar. À la radio, le journaliste donne la hausse de l'euro, puis enchaîne : « Le dollar a donc perdu **autant**. »
--- apres ---
Une hausse et une baisse ne partent pas du même niveau. Quand on te dit qu'une monnaie a perdu $x$ %, demande toujours : face à laquelle, et comptée depuis laquelle ?
:::

:::pont ref=K05 kp=FIN-204.C5:cotation domaine=physique titre="Douze nœuds"
Un voilier du chantier file à $12$ nœuds. Un nœud, c'est un mille marin par heure. Ton prof de physique, lui, veut des mètres par seconde.
--- apres ---
$\frac{\text{milles}}{\text{heure}} \times \frac{\text{mètres}}{\text{mille}}$ : les milles se barrent. Les monnaies se changent pareil. Écris les unités, barre celle qui gêne, et tu ne te demanderas plus jamais s'il faut multiplier ou diviser.
:::

:::estompe ref=K06 kp=FIN-204.C5:cotation montrer=1 parties=b,c titre="Un voilier pour Osaka, un autre pour Plymouth"
Deux clients, un Japonais et une Anglaise. Ton écran ne montre que des cours contre dollar. À toi de fabriquer ceux qui manquent : ce sont des **cours croisés**. La première ligne est faite.
--- etape but="Écrire les unités" ---
$\frac{1{,}10 \text{ dollar}}{1 \text{ euro}} \times \frac{150 \text{ yens}}{1 \text{ dollar}}$ : les dollars se barrent, il reste des yens par euro.
--- etape but="Des yens pour un euro" ---
$1{,}10 \times 150 = 165$ yens pour un euro.
--- etape but="Des livres pour un euro" ---
$1{,}25$ dollar vaut une livre, donc $1{,}10$ dollar vaut $1{,}10 / 1{,}25 = 0{,}88$ livre.
:::

## Le seul prix possible {#S2}

:::predire ref=K08 kp=FIN-204.C5:parite-couverte confiance=oui titre="Il répond en trois secondes"
La patronne recevra des dollars dans un an. D'ici là, le cours peut faire n'importe quoi. Elle demande donc au cambiste un prix **ferme**, ce matin, pour les lui vendre à cette date. Il tape sur son clavier, et répond en trois secondes.
--- apres ---
Il n'a rien prévu du tout. Il sait **fabriquer** l'opération lui-même, dès ce matin, avec un emprunt et un placement. Son prix est celui de cette fabrication. Voici le mot, puis la recette.
:::

:::carte ref=K09 kp=FIN-204.C5:parite-couverte lire=def-terme titre="Un cours promis"
**Au comptant** (*spot*), noté $S$ : on échange maintenant. **À terme** (*forward*), noté $F$ : on se promet ce matin un cours et une date, et l'argent change de mains ce jour-là. Ensuite, personne ne peut reculer. $F$ se lit comme $S$ : des dollars pour un euro.
:::

:::exemple ref=K10 kp=FIN-204.C5:parite-couverte pourquoi_apres=3 figure=boucle titre="La boucle, euro par euro"
Un autre mardi (exemple fictif). EUR/USD $= 1{,}16$ au comptant, $1{,}20$ à un an. Taux à un an : $1{,}5$ % en euros, $5$ % en dollars. Le cambiste fait le tour de la figure.
--- etape but="Emprunter un million d'euros" ---
Dans un an, il devra rendre $1\,015\,000$ €.
--- etape but="Changer, puis placer" ---
$1\,160\,000$ dollars ce matin, donc $1\,160\,000 \times 1{,}05 = 1\,218\,000$ dollars dans un an.
--- etape but="Revenir au cours promis" ---
$1\,218\,000 / 1{,}20 = 1\,015\,000$ €.
--- etape but="Rembourser" ---
Il rend tout. Rien ne reste, rien ne manque.
:::

:::carte ref=K11 kp=FIN-204.C5:parite-couverte lire=prop-parite-couverte titre="La recette, avec des lettres"
Même boucle, avec **un seul** euro et des lettres à la place des nombres. Quelqu'un a mélangé les six étapes. Remets-les dans l'ordre : à la dernière, tu tiens la formule que le cambiste tape sur son clavier.
--- apres ---
Cette égalité s'appelle la **parité des taux d'intérêt couverte**. « Couverte », parce que le retour est promis d'avance. Le taux de la monnaie que l'on **compte** (le dollar) va en haut ; celui de l'**unité** (l'euro), en bas.
:::

:::estompe ref=K13 kp=FIN-204.C5:parite-couverte montrer=1 parties=b,c,d titre="Quatre-vingt-dix jours seulement"
Un client n'attendra que trois mois. À cette durée, un taux annuel se réduit au nombre de jours, sur une année de $360$. L'écart entre terme et comptant se lit en **points** : un point vaut $0{,}0001$.
--- etape but="L'euro grossit" ---
$2 \times \frac{90}{360} = 0{,}5$ % en quatre-vingt-dix jours.
--- etape but="Le dollar grossit" ---
$4{,}8 \times \frac{90}{360} = 1{,}2$ %.
--- etape but="Le terme" ---
$1{,}16 \times \frac{1{,}012}{1{,}005} \approx 1{,}1681$.
--- etape but="L'écart en points" ---
$1{,}1681 - 1{,}1600 = 0{,}0081$, soit $81$ points.
--- apres ---
Le terme dépasse le comptant : l'euro est **en report**, le dollar **en déport**. La monnaie qui rapporte le plus vaut moins à terme. Sinon, on aurait le beurre et l'argent du beurre.
:::

:::piege ref=K14 kp=FIN-204.C5:parite-couverte confiance=oui titre="Le terme voit-il l'avenir ?"
Un client lit ton écran par-dessus ton épaule. « Terme au-dessus du comptant ? Donc le marché **prévoit** que l'euro va monter. »
--- apres ---
Change un des deux taux : le terme bouge dans la seconde, sans que personne ait changé d'avis sur l'avenir. Le terme est un prix de fabrication. Certains s'en servent comme prévision ; c'est une hypothèse, et tu vas la croiser bientôt.
:::

:::manipuler ref=K15 kp=FIN-204.C5:arbitrage-terme modele=fonction famille=affine m=1007.5 p=-1289.6 x=1.24 x_min=1.24 x_max=1.34 x_pas=0.01 y_min=-70 y_max=70 nom_x="terme EUR/USD coté" nom_y="gain sans risque" unite_y=k$ nom_zero="gain nul à" sans=formule masquer=racines titre="Où la machine cale"
« Mon prix est le seul possible », dit le cambiste. Prends-le en défaut. Tourne la boucle **à l'envers** : emprunte des dollars à $4$ %, change-les à $1{,}24$, place un million d'euros à $0{,}75$ %, revends-les à terme. Fais monter le terme que cote la banque, et lis ce qui te reste.
--- apres ---
À droite, la banque te paie pour tourner dans ce sens. À gauche, tu perds : c'est donc l'**autre** sens qui gagne. Un seul point ne laisse rien à personne. C'est celui de la formule.
:::

:::carte ref=K16 kp=FIN-204.C5:arbitrage-terme lire=def-arbitrage titre="La banque distraite"
Un **arbitrage** : un gain certain, sans mise et sans risque. Compare le terme **coté** au terme **calculé**. Trop bas ? L'euro à terme est en solde : achète-le. Trop haut ? Vends-le. Le sens de la boucle suit. Tout le monde s'y met, et l'écart se referme vite.
:::

:::piege ref=K17 kp=FIN-204.C5:arbitrage-terme confiance=oui titre="Le stagiaire refait le même tour"
Le lendemain, une autre banque se trompe aussi. « Encore un cadeau ! » Un stagiaire relance exactement la boucle de la veille, au centime près.
--- apres ---
Un écart n'est pas un cadeau, c'est une **direction**. En sens inverse (emprunter $1\,160\,000$ dollars, placer un million d'euros, les revendre à $1{,}22$), la même erreur de la banque aurait laissé $20\,300$ dollars.
:::

:::recap refs=K12,K07 kp=FIN-204.C5:parite-couverte titre="Le téléphone resonne"
:::

## Et sans filet ? {#S3}

:::predire ref=K18 kp=FIN-204.C5:parite-non-couverte confiance=oui titre="L'ami ne promet plus rien"
L'ami a compris. « C'est le cours promis qui mange mes deux pour cent ? Alors je ne promets rien. Je place, j'attends, je verrai bien. » Un an passe, et le cours n'a pas bougé d'un cheveu.
--- apres ---
L'affaire existe, et elle a un nom : le **portage** (*carry trade*). On emprunte la monnaie au taux bas, on place dans celle au taux haut, et on ne bloque pas le retour. Reste à savoir ce que l'on risque pour toucher ces deux pour cent.
:::

:::manipuler ref=K19 kp=FIN-204.C5:parite-non-couverte modele=fonction famille=affine m=-1012.5 p=1134 x=1.08 x_min=1.04 x_max=1.2 x_pas=0.01 y_min=-90 y_max=90 nom_x="EUR/USD dans un an" nom_y="résultat" unite_y=k$ nom_zero="résultat nul à" sans=formule masquer=racines titre="Jusqu'où l'euro peut-il monter ?"
Un fonds emprunte un million d'euros à $1{,}25$ %, le change à $1{,}08$ et place les dollars à $5$ %. Rien n'est promis pour le retour. Fais bouger le cours de l'an prochain, et lis le résultat, compté en dollars.
--- apres ---
Mets ces taux dans la formule du cambiste : tu retombes sur ce nombre. C'est la droite de tout à l'heure, **retournée**. Une seule différence : le terme, tu le lis ce matin ; ce cours-là, tu l'apprendras dans un an.
:::

:::carte ref=K20 kp=FIN-204.C5:parite-non-couverte lire=def-parite-non-couverte titre="Et si, en moyenne, cela ne rapportait rien ?"
La **parité non couverte** suppose que la monnaie au taux élevé baisse, **en moyenne**, juste assez pour effacer l'écart des taux. Le cours attendu serait alors $F$. C'est une **hypothèse**, pas un arbitrage : personne ne peut la faire respecter. Et les données la contredisent souvent.
:::

:::piege ref=K21 kp=FIN-204.C5:parite-non-couverte confiance=oui titre="La régularité, c'est notre métier"
Un fonds de portage te montre sa courbe : chaque année, le même petit gain, sans une seule perte. Puis, un hiver, la monnaie où il avait placé décroche.
--- apres ---
Beaucoup de petits gains, puis une chute brutale : voilà le portage. Il a souvent rapporté, et c'est ce qui le rend dangereux. Sur les marchés, on dit qu'il ramasse des pièces devant un rouleau compresseur.
:::

:::classer ref=K22 kp=FIN-204.C5:parite-non-couverte titre="Quatre écrans s'allument"
Retour au mardi matin : la hausse des taux en dollars vient de tomber, et personne ne l'attendait. À chaque écran, suis le chemin indiqué, et lui seul.
--- apres ---
Un dollar plus cher ne fait pas que des perdants. Devant une société, demande : en quelle monnaie l'argent **entre-t-il**, et en quelle monnaie **sort-il** ?
:::

## Le prix du même panier {#S4}

:::predire ref=K23 kp=FIN-204.C5:ppa confiance=oui titre="Le même moteur, deux étiquettes"
Un moteur de bateau. Même marque, même référence, deux catalogues. La patronne pose le doigt sur les deux prix : « Il y a un cours de change qui les rendrait **égaux**, non ? »
--- apres ---
Au cours de $1{,}10$, le moteur européen ne coûte que $4\,840$ dollars. Des acheteurs américains veulent donc des euros pour se servir ici, et cela pousse l'euro vers le haut. Voilà une force toute différente des taux.
:::

:::carte ref=K24 kp=FIN-204.C5:ppa lire=def-ppa titre="La parité des pouvoirs d'achat"
Prends tout un panier au lieu d'un moteur. Le cours qui le rendrait **aussi cher** des deux côtés est la **parité des pouvoirs d'achat**. Si le marché cote l'euro plus bas, on le dit **sous-évalué** ; plus haut, **surévalué**. « On le dit » : rien n'oblige le marché à revenir vers ce cours demain.
:::

:::estompe ref=K25 kp=FIN-204.C5:ppa montrer=1 parties=b,c,d titre="Un an plus tard, les prix ont monté"
Mêmes étiquettes, un an après. Là-bas, les prix ont monté plus vite qu'ici. Où est passé le cours d'équilibre ?
--- etape but="Le panier américain" ---
$5\,500 \times 1{,}04 = 5\,720$ dollars.
--- etape but="Le panier européen" ---
$4\,400 \times 1{,}02 = 4\,488$ €.
--- etape but="La nouvelle parité" ---
$5\,720 / 4\,488 \approx 1{,}2745$, c'est-à-dire $1{,}25 \times \frac{1{,}04}{1{,}02}$.
--- etape but="De combien a-t-elle bougé ?" ---
$\frac{1{,}04}{1{,}02} - 1 \approx 1{,}96$ % : seul compte l'écart des deux inflations.
--- apres ---
La monnaie du pays où les prix montent le plus vite tend à baisser, sur de longues années. Regarde la formule : c'est celle du terme, où l'**inflation** a pris la place des taux.
:::

:::pont ref=K26 kp=FIN-204.C5:ppa domaine=finance titre="2025, pour de vrai"
Assez d'exemples fictifs. Fin 2024, un euro valait $1{,}0406$ dollar. Fin 2025, il en valait $1{,}1747$. Les deux cours sont réels. Et si les étiquettes expliquaient tout ?
--- apres ---
Une telle hausse aurait fait la une partout. À un an, une monnaie suit les taux, les peurs et les placements, bien plus que les étiquettes. La parité des pouvoirs d'achat décrit une pente de très long terme.
:::

:::piege ref=K27 kp=FIN-204.C5:ppa confiance=oui titre="Achète là-bas, vends ici"
« Tout est moins cher là-bas ! » L'ami est de retour, avec une valise vide. « Si l'on achète là-bas pour vendre ici, les prix finiront bien par se rejoindre. »
--- apres ---
Une coupe de cheveux ne tient pas dans une valise. Loyers, restaurants, coiffeurs : une grande part du panier ne voyage pas. C'est une des raisons pour lesquelles un pays peut rester bon marché pendant des décennies.
:::

:::recap refs=K19,K04 kp=FIN-204.C5:parite-non-couverte titre="Sans la figure"
:::

## Les comptes d'un pays avec le monde {#S5}

:::predire ref=K28 kp=FIN-204.C5:balance-paiements confiance=oui titre="Et pourtant, tout le monde a été payé"
Tarsille est un pays fictif. Sa monnaie : le tarsin. L'an dernier, il a acheté au monde plus qu'il ne lui a vendu. Aucun fournisseur étranger n'attend plus son argent.
--- apres ---
Un ménage qui dépense plus qu'il ne gagne emprunte, ou vend quelque chose. Un pays aussi. Ce qui sort d'un côté doit rentrer de l'autre : c'est encore une boucle, et elle se referme.
:::

:::carte ref=K29 kp=FIN-204.C5:balance-paiements lire=def-balance figure=balance titre="Trois comptes qui se bouclent"
La **balance des paiements** note tout ce qui passe la frontière en un an. **Compte courant** : ce que l'on vend, gagne ou donne. **Compte de capital**, souvent petit : par exemple une dette effacée. **Compte financier** : les prêts et les actifs qui changent de mains. Un trou dans les deux premiers se retrouve dans le troisième.
:::

:::classer ref=K30 kp=FIN-204.C5:balance-paiements titre="Dans quel tiroir ?"
Cinq événements d'une semaine à Tarsille. Pose-toi une seule question : **contre quoi** l'argent passe-t-il la frontière ? Un produit, un travail ou un capital prêté, un actif qui change de mains, ou rien du tout ?
--- apres ---
Une nuit d'hôtel vendue à un touriste est une **exportation**, sans qu'aucun colis ne passe la frontière. Et vendre une usine n'est pas vendre un produit : on y perd un actif, on y gagne de l'argent.
:::

:::estompe ref=K31 kp=FIN-204.C5:balance-paiements montrer=1 parties=b,c titre="Tarsille fait ses comptes"
Cette année, tout est là, en milliards d'euros (Md€). La première ligne est faite. À la fin, tu sauras combien l'étranger a mis au pot.
--- etape but="Les biens" ---
$300 - 340 = -40$ Md€.
--- etape but="Le compte courant" ---
$-40 + 25 - 5 - 4 = -24$ Md€.
--- etape but="Ce que le monde apporte" ---
$-24 + 2 = -22$ : il manque $22$ Md€, et le reste du monde les apporte.
--- apres ---
Selon les tableaux, le compte financier s'écrit $+22$ (l'argent entre) ou $-22$ (le pays s'endette). Lis la convention avant le signe. Et ce trou n'est pas une perte : avec cet argent, Tarsille s'est peut-être acheté des machines.
:::

:::predire ref=K32 kp=FIN-204.C5:regimes-change confiance=oui titre="Une monnaie en laisse"
Tarsille a promis au monde entier : $1$ € vaudra $8$ tarsins, aujourd'hui comme demain. L'argent passe la frontière librement. Pour aider ses entreprises, sa banque centrale baisse ses taux, **seule**, sous ceux de l'euro.
--- apres ---
Pour tenir les $8$ tarsins, elle doit racheter sa propre monnaie avec ses réserves d'euros. Et les réserves se vident. Il lui reste deux portes : remonter ses taux, ou lâcher la promesse. « Fixe » veut dire **défendu**, pas garanti.
:::

:::carte ref=K33 kp=FIN-204.C5:regimes-change lire=def-regimes figure=triangle titre="Trois vœux, deux exaucés"
Change **flottant** : le marché fait le cours. **Fixe**, ou ancré : la banque centrale défend un cours. **Commun** : plusieurs pays, une seule monnaie. Et une règle : un cours fixe, des capitaux libres, des taux bien à soi. On en garde **deux**, jamais les trois.
:::

:::recap refs=K34,K15 kp=FIN-204.C5:regimes-change titre="Combien de temps tenir ?"
:::

## Comme en entretien {#S6}

:::carte ref=K35 kp=FIN-204.C5:parite-couverte titre="Donnez-moi le terme"
La question classique du métier. Le recruteur donne trois nombres, attend le quatrième, puis change une donnée pour voir si tu récites ou si tu comprends.
:::

:::carte ref=K36 kp=FIN-204.C5:arbitrage-terme titre="Trois monnaies, un tour"
« Il y a de l'argent par terre sur cet écran. Trouvez-le. » Calcule d'abord le cours que devrait avoir la troisième paire.
--- apres ---
Dans un circuit, les tensions d'une maille s'**ajoutent** et font $0$. Autour d'un tour de monnaies, les cours se **multiplient** et doivent faire $1$ : ce sont leurs logarithmes qui s'ajoutent et font $0$. Même loi, écrite autrement.
:::

:::piege ref=K37 kp=FIN-204.C5:parite-non-couverte confiance=oui titre="Quarante pour cent par an"
Un client a repéré un pays dont la monnaie rapporte bien plus que l'euro. Il te demande à partir de quand il regrettera son voyage.
:::

:::carte ref=K38 kp=FIN-204.C5:regimes-change titre="Le prix de la peur"
Tarsille jure que son ancrage tiendra. Les taux, eux, disent ce qu'on en pense. Avec une seule égalité, tu peux lire la peur du marché sur un écran.
:::

:::carte ref=K39 kp=FIN-204.C5:parite-couverte titre="Dormir, ou parier ?"
La patronne du chantier est de retour, avec une vraie décision cette fois. Il n'y a pas de cours magique. Il y a des salaires à payer.
:::

:::travail duree=10 titre="Le message de midi"
Il est midi moins dix. La patronne attend ta réponse sur l'affaire de son ami. Écris-lui le message que tu enverrais : six lignes au plus, sans aucune formule. Elle construit des bateaux, elle ne connaît pas les mots du métier.
--- grille ---
- La première phrase dit ce qu'il lui resterait, avec un nombre.
- Une phrase explique où passent les deux pour cent, sans employer le mot « parité ».
- Une phrase dit ce qui changerait si elle ne bloquait pas le retour, et ce qu'elle risquerait.
- Aucune phrase ne prétend savoir où sera l'euro dans un an.
--- apres ---
Expliquer sans formule à quelqu'un qui n'a pas le temps : c'est la moitié du métier. L'autre moitié, tu viens de la calculer.
:::
