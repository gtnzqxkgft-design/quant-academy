## Un nuage qui penche {#S1}

:::mission ref=K01 kp=PRO-203.C7:comparable retour=S5 figure=nuage-directeur titre="« Doublons les affiches ! »"
Le directeur du musée maritime pose ce nuage de points sur ton bureau. « Plus on affiche, plus ils viennent. Regarde, c'est presque une droite ! » L'imprimeur attend ta signature.
--- apres ---
Le nuage était juste, le calcul aussi. Le directeur regardait deux paquets de semaines et croyait voir une droite. Une seule question l'aurait arrêté : « qu'est-ce qui changeait en même temps que les affiches ? »
:::

:::predire ref=K02 kp=PRO-203.C7:correlation confiance=oui figure=trois-nuages titre="Trois billetteries, un seul bon devin"
Avant de juger le directeur, apprends à lire un nuage. Chaque point est une journée. Parie sur un musée.
--- apres ---
B est à deux pas d'une plage : dès qu'il fait beau, ses visiteurs vont se baigner. Son nuage **descend**, et c'est lui qui prévoit le mieux. Le sens et la force sont deux choses différentes.
:::

:::carte ref=K03 kp=PRO-203.C7:correlation lire=def-correlation figure=echelle-r titre="Un nuage résumé en un seul nombre"
La **corrélation**, notée $r$, va de $-1$ à $1$. Son **signe** donne le sens : plus, les deux montent ensemble ; moins, l'un monte quand l'autre baisse. Sa **taille** dit si les points serrent une droite. Près de $1$ ou de $-1$, ils la frôlent. Près de $0$, on ne voit plus de droite du tout.
:::

:::classer ref=K04 kp=PRO-203.C7:correlation titre="La jauge, le casier, le rêveur et le dollar"
Quatre couples de nombres, quatre nuages à imaginer. Ferme les yeux si cela t'aide.
:::

:::estompe ref=K05 kp=PRO-203.C7:correlation montrer=2 parties=b,c figure=votes titre="Chaque point vote"
D'où sort ce nombre ? D'une élection. Quand il pleut, le musée se remplit-il ? Cinq jours vont voter.
--- etape but="Le centre du nuage" ---
En moyenne : $4$ h de pluie et $16$ centaines de visiteurs.
--- etape but="Le premier jour vote" ---
$(0 ; 12)$ : moins de pluie que d'habitude, moins de monde. $(0-4) \times (12-16) = 16$. Il vote « ça monte ensemble ».
--- etape but="Le deuxième jour vote" ---
$(2 ; 18)$ : moins de pluie, mais **plus** de monde. $(2-4) \times (18-16) = -4$. Il vote contre.
--- etape but="On dépouille" ---
$16 - 4 + 0 + 0 + 32 = 44$. Le « pour » l'emporte.
--- apres ---
Le tableur divise ensuite ce total pour le ramener entre $-1$ et $1$ : `COEFFICIENT.CORRELATION` donne $0{,}64$. La moyenne des votes, elle, s'appelle la **covariance**. Tu la croiseras partout en gestion de portefeuille.
:::

:::piege ref=K06 kp=PRO-203.C7:correlation confiance=oui titre="Le thermostat ment-il ?"
Trop froid, on se plaint. Trop chaud, on se plaint aussi. La technicienne veut une corrélation.
--- apres ---
D'où une règle qui te sauvera plus d'une fois : on **regarde** le nuage avant de croire $r$. Un zéro peut cacher une belle courbe.
:::

:::piege ref=K07 kp=PRO-203.C7:correlation confiance=oui titre="La phrase de trop"
Le service de communication a rédigé quatre phrases à partir du même $0{,}9$. Trois font dire au nombre ce qu'il ne dit pas.
:::

:::recap refs=K08,P1 kp=PRO-203.C7:correlation titre="Sans regarder"
:::

## Une droite pour prévoir {#S2}

:::predire ref=K09 kp=PRO-203.C7:droite confiance=oui titre="Combien vaut un visiteur de plus ?"
Le directeur a un autre dossier : la boutique du musée. Il veut savoir ce que chaque visiteur supplémentaire y laisse. Tu as deux semaines sous la main.
--- apres ---
Prends maintenant deux autres semaines du même carnet : $6\,000$ € pour $1\,500$ visiteurs, $12\,000$ € pour $2\,500$. Cette fois, $6$ € par visiteur. Laquelle croire ? Aucune des deux paires : il faut une droite qui les écoute toutes.
:::

:::carte ref=K10 kp=PRO-203.C7:droite lire=def-droite figure=boutique-droite titre="La droite qui écoute tout le monde"
La **droite de tendance** $y = mx + p$ rend la plus petite possible la somme des **carrés** des écarts verticaux, entre les points et elle : on dit aussi droite des **moindres carrés**. Pour nos cinq semaines : $y = 0{,}4x + 1$. Ici, $m$ n'est plus une moyenne : c'est la **pente**, et elle a une **unité**, celle de $y$ par celle de $x$.
:::

:::exemple ref=K11 kp=PRO-203.C7:droite pourquoi_apres=3 titre="Du tableau à la phrase, en deux minutes"
Le directeur attend $2\,200$ visiteurs la semaine prochaine. Combien vendra la boutique ?
--- etape but="La pente" ---
`=PENTE(ventes ; visiteurs)` donne $0{,}4$. Ce que l'on prévoit s'écrit en premier.
--- etape but="La hauteur de la droite" ---
`=ORDONNEE.ORIGINE(ventes ; visiteurs)` donne $1$.
--- etape but="La prévision" ---
$2\,200$ visiteurs, c'est $x = 22$ centaines. $0{,}4 \times 22 + 1 = 9{,}8$ k€.
--- etape but="La phrase à dire" ---
« Avec $2\,200$ visiteurs, la boutique vend environ $9\,800$ €. »
:::

:::fichier nom=musee-52-semaines.csv corrige=musee-ventes-corrige.xlsx ref=K12 kp=PRO-203.C7:droite titre="À toi : un an de caisse"
Une ligne, une semaine. Le directeur a ouvert ses comptes, et il a laissé toutes les colonnes. Garde ce fichier : il resservira au moment du verdict.
--- apres ---
Avec cinq semaines, on trouvait $4$ € par visiteur. Avec cinquante-deux, $4{,}17$ €. Selon la version du tableur, le nom des fonctions change un peu ; l'ordre des colonnes, lui, reste le même.
:::

:::piege ref=K13 kp=PRO-203.C7:droite confiance=oui titre="Deux collègues, deux pentes"
Même tableau, même fonction, et la dispute éclate devant la machine à café.
--- apres ---
La première droite réduit les écarts en k€, la seconde les écarts en visiteurs. Choisis donc ton $y$ **avant** de taper : c'est ce que tu veux deviner.
:::

:::predire ref=K14 kp=PRO-203.C7:ecart-droite confiance=oui titre="La responsable veut un chiffre"
Elle passe sa commande de cartes postales ce soir. Trop, et elle les garde deux ans. Pas assez, et elle ferme jeudi.
:::

:::estompe ref=K15 kp=PRO-203.C7:ecart-droite montrer=1 titre="De combien la droite se trompe-t-elle ?"
Reprends les cinq semaines, une par une, et demande à la droite de les deviner.
--- etape but="Semaine à 10 centaines" ---
La droite dit $0{,}4 \times 10 + 1 = 5$. On a vendu $5{,}5$. Écart : $5{,}5 - 5 = 0{,}5$ k€.
--- etape but="Semaine à 15 centaines" ---
La droite dit $7$, on a vendu $6$. Écart : $6 - 7 = -1$ k€.
--- etape but="Semaine à 30 centaines" ---
La droite dit $13$, on a vendu $12{,}5$. Écart : $-0{,}5$ k€.
--- etape but="La somme des cinq écarts" ---
$0{,}5 - 1 + 0 + 1 - 0{,}5 = 0$. Autant au-dessus qu'au-dessous.
--- apres ---
Zéro, comme pour les écarts à une moyenne. La somme ne mesure donc rien. Même remède que pour l'écart-type : les carrés.
:::

:::carte ref=K16 kp=PRO-203.C7:ecart-droite lire=def-ecart figure=ecarts titre="La droite, avec sa marge"
L'**erreur type** résume la taille ordinaire des écarts : `=ERREUR.TYPE.XY(ventes ; visiteurs)` donne $0{,}91$ k€. On annonce une prévision à **deux** erreurs types près environ. Pour $2\,000$ visiteurs : $9$ k€, à $1{,}8$ k€ près. Avec cinq points seulement, c'est un ordre de grandeur, pas une garantie.
:::

:::recap refs=K16,K10,P2 kp=PRO-203.C7:droite titre="Sans regarder"
:::

## Au bord de la carte {#S3}

:::manipuler modele=fonction famille=affine ref=K18 kp=PRO-203.C7:hors-donnees titre="La remise du fournisseur" m=0.4 p=1 x=10 x_min=0 x_max=60 x_pas=5 niveau=19 nom_x="centaines de visiteurs" nom_y="ventes" unite_y=k€ sans=racines,formule masquer=antecedent
Un fournisseur promet une remise aux boutiques qui vendent $19$ k€ par semaine. Fais glisser les visiteurs jusqu'à ce que la droite y arrive.
--- apres ---
$4\,500$ visiteurs. Or ta plus grosse semaine en comptait $3\,000$. La boutique n'a qu'une caisse. À $4\,500$, la file ira jusqu'aux canots de sauvetage, et les gens reposeront leurs cartes postales. Cela, la droite ne le sait pas.
:::

:::carte ref=K20 kp=PRO-203.C7:hors-donnees lire=def-plage figure=bord-de-carte titre="Ici, il y a des monstres"
Sur certaines cartes anciennes, on dessinait des monstres loin des côtes connues. Ta droite a les mêmes bords. Entre le plus petit et le plus grand $x$ observés, tu **interpoles** : des points te surveillent. Au-dehors, tu **extrapoles** : rien ne dit que la droite continue. On peut le faire, à condition de le dire.
:::

:::piege ref=K19 kp=PRO-203.C7:hors-donnees confiance=oui titre="Mille euros de ventes, musée fermé"
Le comptable a remplacé $x$ par $0$. Il a l'air très intéressé.
:::

:::pont ref=K21 kp=PRO-203.C7:hors-donnees domaine=finance titre="Prolongeons l'inflation, rien qu'un peu"
Cette fois, les nombres sont vrais, et la corrélation est superbe : $-0{,}96$. Prolonge la droite de deux ans.
--- apres ---
Quatre points presque alignés, et pourtant la droite annonce des prix en baisse. Un plan à cinq ans tiré d'une droite fait la même chose, en plus discret. Demande donc : « sur quelle plage l'a-t-on observée ? »
:::

:::recap refs=K17,P3 kp=PRO-203.C7:ecart-droite titre="Sans regarder"
:::

## Trois suspects {#S4}

:::predire ref=K22 kp=PRO-203.C7:trois-suspects confiance=oui titre="Les gardiens sont-ils des voleurs ?"
Tu sais mesurer un lien. Reste la question du directeur : **qui** pousse qui ? Un élu, lui, a déjà la réponse.
--- apres ---
Le nuage est le même dans les deux sens : on peut échanger $x$ et $y$, $r$ ne bouge pas. Il ne peut donc pas dire qui a commencé.
:::

:::carte ref=K23 kp=PRO-203.C7:trois-suspects lire=def-suspects figure=trois-suspects titre="Trois suspects dans le couloir"
Avant d'écrire « $A$ agit sur $B$ », fais entrer les trois autres. La **cause commune** : un $C$ fait monter les deux. Le **sens inverse** : c'est $B$ qui agit sur $A$. Le **hasard d'une recherche** : on a essayé tant de couples que l'un d'eux devait briller.
:::

:::classer ref=K24 kp=PRO-203.C7:trois-suspects titre="Quatre dossiers, un seul coupable par dossier"
Quatre liens bien mesurés. Dans un seul dossier, le premier des deux agit vraiment sur le second. Lequel ?
:::

:::carte ref=K25 kp=PRO-203.C7:trois-suspects titre="À toi : le stagiaire a trouvé mieux que les affiches"
Il est resté tard. Il revient avec une série qui suit les visiteurs à $0{,}82$, et un grand sourire. Combien en a-t-il essayé avant ?
--- apres ---
C'est la fouille des vingt indicateurs, en plus joli. Une corrélation trouvée en fouillant est une **piste** : on la vérifie sur d'autres semaines que celles qui l'ont fait naître.
:::

:::pont ref=K26 kp=PRO-203.C7:trois-suspects domaine=finance titre="Les pharmacies et le chantier naval"
On ne sait pas pourquoi, mais leurs cours bougent ensemble. Faut-il jeter ce chiffre ?
--- apres ---
**Prévoir** ou mesurer un risque : la corrélation suffit. **Agir** sur l'un pour changer l'autre : il faut une cause. Le directeur, lui, veut agir. Retour au musée.
:::

:::recap refs=K25,P4 kp=PRO-203.C7:trois-suspects titre="Sans regarder"
:::

## À semaine comparable {#S5}

:::predire ref=K27 kp=PRO-203.C7:comparable confiance=oui titre="Les vacances au poste"
Le directeur te rappelle. Un suspect traîne depuis le premier écran : les vacances. Isole-le. Que reste-t-il du score ?
:::

:::estompe ref=K28 kp=PRO-203.C7:comparable montrer=1 titre="Deux paquets sur la table"
Range les douze semaines en deux tas, puis regarde ce que l'affichage change **dans** chaque tas.
--- etape but="Le tas ordinaire" ---
À $1$ k€ : $\frac{19 + 21}{2} = 20$ centaines. À $3$ k€ : encore $20$. Le triple d'affiches, pas un visiteur de plus.
--- etape but="Le tas des vacances, à 7 k€" ---
$\frac{49 + 51}{2} = 50$ centaines.
--- etape but="Le même tas, à 9 k€" ---
Encore $50$. Deux mille euros d'affiches, aucun visiteur de plus.
--- etape but="D'un tas à l'autre" ---
$50 - 20 = 30$ centaines de plus. Voilà d'où venait la droite.
:::

:::carte ref=K29 kp=PRO-203.C7:comparable lire=def-comparable figure=deux-paquets titre="Comparer ce qui se ressemble"
On range les points par **paquets** où le suspect ne change pas, puis on regarde $A$ et $B$ dans chaque paquet. Si le lien disparaît, le suspect suffisait à l'expliquer. S'il reste, l'enquête continue. À toi, dans un musée où le suspect tombe du ciel.
:::

:::fichier nom=musee-52-semaines.csv corrige=musee-vacances-corrige.xlsx ref=K30 kp=PRO-203.C7:comparable titre="Le verdict des cinquante-deux semaines"
Rouvre le fichier de la caisse. Douze semaines pouvaient mentir ; en voici un an entier. Trie, isole, calcule.
--- apres ---
$0{,}94$ pour l'année, $0{,}01$ en vacances, $-0{,}03$ le reste du temps. Un seul mot dans une colonne, « oui » ou « non », et le bel argument s'éteint. (Données simulées.)
:::

:::piege ref=K31 kp=PRO-203.C7:comparable confiance=oui titre="Le comptable va trop loin"
Il a suivi ta démonstration avec passion. Il tient déjà les ciseaux.
:::

:::carte ref=K33 kp=PRO-203.C7:comparable titre="À toi : que proposes-tu à la place du oui ?"
« Ni oui, ni non ? » Le directeur soupire. Donne-lui une expérience, au lieu d'une opinion.
--- apres ---
C'est l'essai **avec témoin** du chapitre « Avant, après, et le témoin ». Le tirage au sort fait taire tous les suspects d'un coup, même ceux auxquels tu n'as pas pensé.
:::

:::recap refs=K32,K29,P5 kp=PRO-203.C7:comparable titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K34 kp=PRO-203.C7:trois-suspects titre="À toi : « Offrons l'application à tous »"
La directrice du marketing sourit. Elle a un chiffre énorme, et il est juste.
:::

:::carte ref=K35 kp=PRO-203.C7:droite titre="À toi : la navette du dimanche"
Une pente, un coût, un autocar. On te laisse une minute et un coin de nappe.
:::

:::carte ref=K36 kp=PRO-203.C7:correlation titre="Sans aide : la question trop facile"
Deux nombres, une question. Beaucoup de candidats répondent en une seconde. C'est le but.
:::

:::carte ref=K37 kp=PRO-203.C7:comparable titre="À toi : quarante agences au téléphone"
Tu as compris. Encore faut-il le dire à quelqu'un qui vient d'acheter trois cents casques.
:::

:::carte ref=K38 kp=PRO-203.C7:trois-suspects titre="Sans aide : les abonnés et les chats"
Un candidat a présenté ce graphique à l'oral. L'examinatrice a demandé : « Et vos chats, ils paient l'entrée ? »
:::
