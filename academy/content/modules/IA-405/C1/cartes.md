## Deux places pour un kiosque {#S1}

:::mission ref=K01 kp=IA-405.C1:regret retour=S2 titre="Deux places pour un kiosque"
Ton kiosque à café est mobile. Chaque matin, tu choisis une place, et tu ne vois que la recette de celle-là.
--- apres ---
**Un essai coûte aujourd'hui et sert demain.** Avec 100 jours devant toi, quelques jours à Sud sont un petit prix. Avec un seul jour, tu encaisserais à Nord. La bonne dose dépend du temps qui reste, du doute et de l'écart possible.
:::

:::predire ref=K02 kp=IA-405.C1:hasard titre="La meilleure moyenne"
La règle tient en une ligne. Elle paraît raisonnable.
--- apres ---
**Un bras écarté ne peut plus se défendre.** Cette règle s'appelle le choix **glouton** : elle encaisse sans explorer. Une seule malchance au départ peut suffire à la tromper.
:::

## Compter ce que l'on a manqué {#S2}

:::exemple ref=K03/3 kp=IA-405.C1:regret pourquoi_apres=1 titre="Le prix des mauvais tours"
A rapporte 0,6 € en moyenne, B 0,5 €. A joué 70 fois, B 40 fois.
--- etape but="Le prix d'un tour sur B" ---
$0{,}6 - 0{,}5 = 0{,}1$ €. Un tour sur A ne coûte rien.
--- etape but="Le total" ---
$40 \times 0{,}1 = 4$ €. Seuls les tours passés hors du meilleur bras comptent.
:::

:::carte ref=K04 kp=IA-405.C1:regret titre="Un coup de chance"
La pièce tombe dans ta main. Bon choix ?
:::

:::carte ref=K06 kp=IA-405.C1:regret lire=def-regret titre="Le regret, en code"
Une liste de choix entre, un seul nombre sort.
:::

:::carte ref=K05 kp=IA-405.C1:regret titre="Le carnet de l'année"
365 lignes, sans une rature.
:::

:::estompe ref=K07 kp=IA-405.C1:regret montrer=0 titre="Trois messages, mille envois"
**L'idée** : un écart par message, puis une somme.
--- etape but="Un seul envoi" ---
À qui compares-tu le troisième message ?
--- etape but="Tous les envois" ---
Deux messages sur trois coûtent quelque chose.
--- etape but="Deux fois plus d'envois" ---
Les parts, elles, ne changent pas.
:::

:::piege ref=K08 kp=IA-405.C1:regret confiance=oui titre="« 52 contre 47 »"
Un tableau, deux recettes, une conclusion.
--- apres ---
Comment comparer deux règles proprement ? **Sur beaucoup de parties simulées, avec des moyennes choisies d'avance.** On fait la moyenne des regrets, et on montre leur dispersion.
:::

:::recap refs=P1,K03/1 kp=IA-405.C1:regret titre="Le regret"
:::

## Garder une part de hasard {#S3}

:::carte ref=K09 kp=IA-405.C1:hasard titre="Un tour sur dix au hasard"
Tu acceptes de te tromper un peu, pour rester curieux.
:::

:::exemple ref=K10/3 kp=IA-405.C1:hasard pourquoi_apres=1 titre="Le prix de la curiosité"
1 000 tours, une part de hasard de 0,1, un écart de 0,2.
--- etape but="Les tours perdus" ---
Le hasard tombe sur le mauvais bras une fois sur deux : $1\,000 \times 0{,}1 / 2 = 50$ tours.
--- etape but="Le regret" ---
$50 \times 0{,}2 = 10$. Pour 10 000 tours, ce serait 100. La curiosité continue de coûter, même quand tout est su.
:::

:::manipuler ref=K11 kp=IA-405.C1:hasard modele=fonction famille=affine m=0.01 p=20 x=200 x_min=0 x_max=8000 x_pas=100 y_min=0 y_max=100 niveau=50 nom_x="tours" nom_y="regret" sans=formule,racines masquer=antecedent titre="Une droite qui ne plie pas"
Avance dans le temps. Où la droite touche-t-elle le niveau 50 ?
--- apres ---
**Un hasard constant donne une droite.** Baisser la part de hasard réduit la pente, sans l'annuler. Pour courber la ligne, la part de hasard doit diminuer avec le temps.
:::

:::estompe ref=K12 kp=IA-405.C1:hasard montrer=0 titre="Sans aucun hasard"
**L'idée** : suivre un mauvais départ jusqu'à sa facture.
--- etape but="Le mauvais départ" ---
Deux événements doivent arriver ensemble.
--- etape but="La facture" ---
Tu joues A pendant 1 000 tours.
--- etape but="Le poids dans la moyenne" ---
Ce départ n'arrive pas à chaque fois.
:::

:::carte ref=K13 kp=IA-405.C1:hasard titre="Une moyenne sans liste"
Un million de gains, deux nombres à retenir.
:::

:::piege ref=K14 kp=IA-405.C1:hasard confiance=oui titre="« Il cesse de grandir »"
Tous les bras sont maintenant connus au millième près.
--- apres ---
Que changer dans la règle ? **La part de hasard doit baisser.** Trop vite, on se trompe de bras. Trop lentement, on paie des essais pour rien.
:::

:::recap refs=P2,K10/1 kp=IA-405.C1:hasard titre="La part de hasard"
:::

## Être optimiste avec mesure {#S4}

:::predire ref=K15 kp=IA-405.C1:borne titre="Cent essais contre quatre"
Le hasard essaie n'importe quel bras. On voudrait viser ceux dont on doute.
--- apres ---
**On ajoute au résultat une prime au doute.** Si le bras est bon, on y gagne. S'il est mauvais, chaque essai réduit sa prime, et il recule de lui-même.
:::

:::exemple ref=K16/3 kp=IA-405.C1:borne pourquoi_apres=1 titre="Moyenne plus marge"
Moyenne 0,3, 75 essais, $\ln t = 6$.
--- etape but="Sous la racine" ---
$2 \times 6 / 75 = 0{,}16$.
--- etape but="La marge" ---
$\sqrt{0{,}16} = 0{,}4$.
--- etape but="L'indice" ---
$0{,}3 + 0{,}4 = 0{,}7$. Plus de la moitié de cet indice vient du doute, et non des gains.
:::

:::carte ref=K17 kp=IA-405.C1:borne titre="Le bras oublié"
Il attend dans son coin. Les tours passent.
:::

:::carte ref=K18 kp=IA-405.C1:borne titre="Un tour de jeu"
Cinq gestes, dont un qui ne sert qu'au début.
:::

:::estompe ref=K20 kp=IA-405.C1:borne montrer=0 titre="D'où sort cette racine ?"
**L'idée** : fixer le risque accepté, puis en tirer la marge.
--- etape but="Les exposants" ---
Deux exponentielles égales ont le même exposant.
--- etape but="Isoler" ---
Laisse le carré seul d'un côté.
--- etape but="Un cas" ---
Remplace, puis prends la racine.
--- etape but="Le prix de la précision" ---
La marge visée est la moitié de la précédente.
:::

:::carte ref=K19 kp=IA-405.C1:borne lire=prop-borne titre="L'indice, en code"
Même moyenne pour deux bras. L'un est dix fois moins connu.
:::

:::piege ref=K21 kp=IA-405.C1:borne confiance=oui titre="« Elle a choisi B »"
L'écran affiche : prochain bras, B.
--- apres ---
Comment nommer le meilleur bras à la fin ? **On regarde les moyennes et leurs marges.** L'indice sert à décider du prochain essai, pas à classer les bras.
:::

:::recap refs=P3,K16/1 kp=IA-405.C1:borne titre="La borne de confiance"
:::

## Comparer les règles, voir leurs limites {#S5}

:::predire ref=K22 kp=IA-405.C1:juger titre="Onze et un"
Ici, un mauvais tour n'est pas une petite recette. C'est un enfant.
--- apres ---
**Favoriser vite un choix, c'est peu apprendre des autres.** Cet essai suivait une règle de tirage particulière. Sa critique ne vaut pas pour tous les tirages qui s'adaptent aux résultats.
:::

:::exemple ref=K23/3 kp=IA-405.C1:juger pourquoi_apres=1 titre="Un bon bras qui commence mal"
Il réussit avec une chance de 0,6. On regarde ses trois premiers essais.
--- etape but="Un échec" ---
$1 - 0{,}6 = 0{,}4$.
--- etape but="Trois échecs" ---
$0{,}4 \times 0{,}4 \times 0{,}4 = 0{,}064$. Environ une fois sur seize, ce bon bras paraît nul. Une règle trop pressée l'abandonne.
:::

:::carte ref=K24 kp=IA-405.C1:juger titre="De mille à un million"
Pose ta calculatrice.
:::

:::classer ref=K25 kp=IA-405.C1:juger titre="Quelle dose d'essais ?"
Trois situations, trois façons de faire.
:::

:::piege ref=K26 kp=IA-405.C1:juger confiance=oui titre="« C'est démontré »"
Auer, Cesa-Bianchi et Fischer ont signé l'article. La phrase, elle, est d'un lecteur pressé.
--- apres ---
Qui règle la décroissance du hasard, et avec quoi ? **Le bon réglage dépend de l'écart entre les bras, que l'on ignore au départ.** UCB1, elle, ne demande pas de connaître cet écart.
:::

:::recap refs=P4,K23/1 kp=IA-405.C1:juger titre="Les limites"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-405.C1:regret titre="« 40, est-ce bon ? »"
Elle a posé le graphique sans l'axe.
--- apres ---
Donne un repère chiffré : **« Avec deux bras d'écart 0,1, tirer au sort coûte 50 en 1 000 tours. Avec un écart de 0,5, cela coûte 250. »** Un regret de 40 n'a pas le même sens dans les deux cas.
:::

:::predire ref=K28 kp=IA-405.C1:hasard titre="« Pourquoi pas la moyenne ? »"
La question paraît facile. On attend le mécanisme.
--- apres ---
Ajoute un exemple : **« A réussit son premier essai, B rate le sien, et je ne reviens plus à B. »** Puis la limite : s'il ne reste qu'un tour, suivre la moyenne est raisonnable.
:::

:::carte ref=K29 kp=IA-405.C1:borne titre="« En une phrase ? »"
Il regarde sa montre.
:::

:::carte ref=K30 kp=IA-405.C1:juger titre="« 95 % vers B »"
Le directeur veut supprimer A ce soir.
:::

:::recap refs=K10/2,K16/2 kp=IA-405.C1:borne titre="Avant de partir"
:::
