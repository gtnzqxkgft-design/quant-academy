## Trois limites, une seule à agrandir {#S1}

:::mission ref=K01 kp=MATH-203.C4:active retour=S4 titre="L'atelier de meubles"
Une scie, une ponceuse, un hangar. La patronne n'a de quoi agrandir qu'une seule chose.
--- apres ---
Tu sais mettre un prix sur chaque limite : 10 € l'heure de scie, 20 € l'heure de ponceuse, 0 € la place de hangar. La limite que l'on **voit** le plus n'est pas toujours celle qui gêne.
:::

:::predire ref=K02 kp=MATH-203.C4:active confiance=oui titre="Un camion trop petit"
Le sommet existe, mais tu ne peux pas y aller.
--- apres ---
Quand le sommet est interdit, le meilleur point se colle à la limite.
:::

:::manipuler ref=K07 kp=MATH-203.C4:active modele=fonction famille=trinome a=-1 b=12 c=0 x=1 x_min=0 x_max=4 x_pas=0.5 nom_x="chargement" nom_y="bénéfice" unite_x=t sans=racines,delta,formule masquer=sommet titre="Jusqu'au bout de la route"
Charge le camion, demi-tonne par demi-tonne.
:::

:::estompe ref=K03 kp=MATH-203.C4:active montrer=1 parties=b,c titre="Deux camions"
La pente dit ce que rapporterait une tonne de plus.
--- etape but="Le petit camion, 3 tonnes" ---
Meilleur point : 3. Pente : $10 - 2 \times 3 = 4$.
--- etape but="Le grand camion, 8 tonnes" ---
Le sommet est-il permis ?
--- etape but="Le prix de la grande limite" ---
Calcule la pente au point choisi.
:::

## Active ou dormante {#S2}

:::classer ref=K04 kp=MATH-203.C4:active titre="Est-ce que ça serre ?"
Pour chaque situation, demande-toi : suis-je **collé** à la limite ?
--- apres ---
Dans la vie, la plupart des limites dorment. Tout l'art est de trouver celle qui serre.
:::

:::piege ref=K05 kp=MATH-203.C4:active confiance=oui titre="Le vendeur de camions"
--- apres ---
Une limite dormante a un prix nul. Toujours.
:::

:::carte ref=K06/1 kp=MATH-203.C4:active titre="À toi : le prix au bord"
Le sommet est interdit : la pente au bord donne le prix.
:::

:::recap refs=K06/2,P1 kp=MATH-203.C4:active titre="Sans regarder"
:::

## Quatre contrôles {#S3}

:::predire ref=K08 kp=MATH-203.C4:kkt confiance=oui figure=deux-limites titre="Jamais négatif"
La même colline, avec deux limites différentes.
--- apres ---
Avec une égalité, le multiplicateur peut avoir tous les signes. Avec un plafond, il est positif ou nul.
:::

:::carte ref=K10 kp=MATH-203.C4:kkt lire=prop-kkt titre="Ou la marge, ou le prix"
C'est la seule idée nouvelle du chapitre. Le reste, c'est Lagrange.
:::

:::exemple ref=K11 kp=MATH-203.C4:kkt pourquoi_apres=2 titre="Essayer les deux cas"
Cette fois, un **plancher** : il faut au moins 10. Pour un minimum, son prix est aussi positif ou nul.
--- etape but="Supposer que le plancher dort" ---
On rêve, puis on regarde si le rêve est permis.
--- etape but="Supposer qu'il est actif" ---
Lagrange, avec $2x + y = 10$.
--- etape but="Contrôler le prix" ---
Il doit être positif ou nul.
:::

:::carte ref=K09 kp=MATH-203.C4:kkt titre="Dans l'ordre"
Rêver, puis redescendre sur terre.
:::

:::recap refs=P2,K06/3 kp=MATH-203.C4:kkt titre="Sans regarder"
:::

## L'atelier {#S4}

:::predire ref=K12 kp=MATH-203.C4:atelier confiance=oui figure=atelier titre="Quel coin ?"
Scie : 2 h par table, 1 h par chaise, 100 h au plus. Ponceuse : 1 h par objet, 80 h au plus.
--- apres ---
Au coin B, les deux machines sont pleines. Le hangar, avec ses 45 places pour 20 tables, dort.
:::

:::exemple ref=K13 kp=MATH-203.C4:atelier pourquoi_apres=1 titre="Le prix d'une heure"
40 € par table, 30 € par chaise. Deux limites actives, deux prix.
--- etape but="Comparer une table et une chaise" ---
La table utilise une heure de scie de plus. Elle rapporte 10 € de plus.
--- etape but="Revenir à la chaise" ---
Ses deux heures valent 30 € en tout.
:::

:::estompe ref=K14 kp=MATH-203.C4:atelier montrer=1 parties=b,c titre="Le prix dit-il vrai ?"
On recalcule tout, avec 101 heures de scie.
--- etape but="Les tables" ---
On soustrait les deux équations : $x = 101 - 80 = 21$.
--- etape but="Les chaises" ---
La ponceuse a toujours 80 heures.
--- etape but="Le bénéfice" ---
40 € par table, 30 € par chaise. Compare à 2 600 €.
:::

:::piege ref=K15 kp=MATH-203.C4:atelier confiance=oui titre="Deux machines à louer"
--- apres ---
Un prix par limite, une décision par limite.
:::

:::piege ref=K16 kp=MATH-203.C4:atelier confiance=oui titre="Le grand hangar"
--- apres ---
La patronne voulait commencer par le hangar. Tu viens de lui éviter des travaux inutiles.
:::

:::carte ref=K17/1 kp=MATH-203.C4:atelier titre="À toi : louer, combien ça rapporte ?"
Ce que l'heure rapporte, moins ce qu'elle coûte.
:::

:::recap refs=K17/2,P3 kp=MATH-203.C4:atelier titre="Sans regarder"
:::

## Interdit de vendre à découvert {#S5}

:::predire ref=K18 kp=MATH-203.C4:poids confiance=oui titre="Le jumeau agité"
Au chapitre précédent, un peu d'actif risqué **réduisait** le risque. Et cette fois ?
--- apres ---
Ce n'est pas la volatilité qui décide. C'est la façon de bouger **avec** le reste.
:::

:::exemple ref=K19 kp=MATH-203.C4:poids pourquoi_apres=2 titre="Le poids qui voulait être négatif"
Un poids négatif, c'est vendre un actif que l'on n'a pas. Beaucoup de fonds n'en ont pas le droit.
--- etape but="Rêver sans limite" ---
Deux parts, dont une négative.
--- etape but="Fermer la porte" ---
Le poids de B se colle à zéro.
--- etape but="Contrôler" ---
Un euro de B ferait-il baisser le risque ?
:::

:::piege ref=K20 kp=MATH-203.C4:poids confiance=oui titre="Effacer le nombre qui dérange"
--- apres ---
Quand une limite devient active, tout le reste du calcul change.
:::

:::carte ref=K21 kp=MATH-203.C4:poids lire=prop-exclusion titre="Qui mérite une place ?"
Un nouvel actif aide si sa covariance avec ton portefeuille est plus petite que la variance du portefeuille.
:::

:::carte ref=K22/1 kp=MATH-203.C4:poids titre="À toi : la limite dort-elle ?"
Calcule les deux parts. Regarde leur signe avant de conclure.
:::

:::recap refs=K22/2,P4 kp=MATH-203.C4:poids titre="Sans regarder"
:::

## Contrôler une machine {#S6}

:::predire ref=K23 kp=MATH-203.C4:controle confiance=oui titre="« Optimum trouvé »"
L'ordinateur a l'air sûr de lui.
--- apres ---
Un solveur répond à la question que tu as **écrite**, pas à celle que tu voulais poser.
:::

:::classer ref=K24 kp=MATH-203.C4:controle titre="Qu'est-ce qui cloche ?"
Trois réponses, à comparer à la limite $x \leq 45$.
--- apres ---
Trois questions, dix secondes : permis ? prix positifs ? dormante donc gratuite ?
:::

:::piege ref=K25 kp=MATH-203.C4:controle confiance=oui titre="Un prix négatif"
--- apres ---
Le signe du multiplicateur te dit si tu as retenu la bonne limite.
:::

:::carte ref=K26 kp=MATH-203.C4:controle lire=prop-suffit titre="Le cas tranquille"
Comme au chapitre 1 : la forme de la fonction peut tout régler.
:::

:::carte ref=K27 kp=MATH-203.C4:controle titre="Et à la main ?"
Essayer tous les cas marche avec deux limites. Avec dix ?
:::

:::recap refs=K17/3 kp=MATH-203.C4:atelier titre="Sans regarder"
:::

## Comme un quant {#S7}

:::exemple ref=K28 kp=MATH-203.C4:controle pourquoi_apres=2 titre="Trop de bonnes idées"
Deux idées, dix millions au plus. Chaque million ajouté dans une idée rapporte un peu moins que le précédent.
--- etape but="Rêver" ---
On annule chaque pente séparément.
--- etape but="Se serrer" ---
Les deux pentes doivent devenir **égales**.
--- etape but="Donner un prix au capital" ---
C'est la pente commune.
:::

:::pont ref=K30 kp=MATH-203.C4:kkt domaine=physique figure=livre titre="Le livre et la table"
La table peut pousser. Elle ne peut pas tirer.
:::

:::carte ref=K31 kp=MATH-203.C4:active titre="Expliquer à un directeur"
Il ne connaît pas les mathématiques. Il doit décider.
:::

:::carte ref=K29 kp=MATH-203.C4:kkt titre="Relis ce candidat"
Trois phrases, une seule erreur.
:::

:::recap refs=K22/3 kp=MATH-203.C4:poids titre="Sans regarder"
:::
