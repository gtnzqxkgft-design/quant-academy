## Première attaque : le seuil de Yannis {#S1}

:::mission ref=K01 kp=FIN-106.C3:points-morts retour=S5 titre="Le stylo est déjà sorti"
Cap Sirène relie le continent à une île. Yannis, l'armateur, veut une navette électrique. « À $83\,000$ passagers, on ne perd plus d'argent. J'en attends $90\,000$. On signe. » Ton rôle, jusqu'à la fin : **attaquer** ce projet. S'il résiste, il signera. Réponds au jugé, même pour le montant.
--- apres ---
Gagner de l'argent chaque année ne suffit pas : il faut aussi rembourser le prix de départ et payer l'attente. Le point mort qui compte est celui où la VAN vaut zéro.
:::

:::predire ref=K02 kp=FIN-106.C3:points-morts confiance=oui titre="Cinq ans sans perdre un euro"
Prends la phrase de Yannis au mot. Imagine $83\,000$ passagers chaque année, pas un de plus. Ni bénéfice, ni perte, cinq ans de suite.
--- apres ---
C'est comme prêter $2\,400$ k€ à un ami et les revoir cinq ans plus tard, au centime près. Pas de perte dans les comptes. Mais à $8$ % par an, cette somme aurait grandi ailleurs.
:::

:::carte ref=K03 kp=FIN-106.C3:points-morts lire=def-point-mort titre="Démonter le chiffre de Yannis"
Le **point mort comptable** est le volume où le résultat est nul : les coûts fixes payés et l'usure du bateau, divisés par ce que laisse un passager. Ici, $\frac{350 + 480}{12 - 2} = 83$ milliers. Le chiffre est juste. Ouvre-le en deux.
:::

:::carte ref=K04 kp=FIN-106.C3:points-morts titre="Et s'il fallait payer l'attente ?"
Rendre $2\,400$ k€ ne suffit plus : il faut aussi les $8$ % par an. Tu connais l'outil. Une rente vaut son versement multiplié par $A_5$. Cette fois, tu as la valeur, et tu cherches le versement.
:::

:::manipuler modele=fonction famille=affine ref=K05 kp=FIN-106.C3:points-morts titre="Remplis le bateau" m=7.5 p=-142.5 niveau=601 x=60 x_min=60 x_max=120 x_pas=1 nom_x="milliers de passagers" nom_y="flux par an" unite_y=k€ nom_a="flux de l'année" sans=racines,formule masquer=antecedent
La ligne pointillée est à $601$ k€ : la mise, et l'attente payée. Fais monter les passagers jusqu'à ce que le flux de l'année la dépasse. Au passage, arrête-toi à $83$, puis à $90$.
--- apres ---
Yannis connaît un seuil, à $83$. Tu viens d'en trouver un second, juste au-dessus de $99$. Et à $90$, entre les deux : gagne-t-il de l'argent, ou en perd-il ?
:::

:::carte ref=K06 kp=FIN-106.C3:points-morts lire=def-pm-van figure=deux-seuils titre="Deux seuils, et un drôle d'endroit entre les deux"
Le **point mort en VAN** est le volume où la VAN est nulle. À partir de là, le projet rend la mise **et** le taux exigé. Il est plus haut que le point mort comptable dès que l'attente a un prix. Reste la zone du milieu.
:::

:::exemple ref=K07 kp=FIN-106.C3:points-morts pourquoi_apres=2 titre="Un bateau d'occasion, à rebours"
Exemple fictif : $900$ k€, trois ans, $6$ € laissés par passager, $120$ k€ de coûts fixes payés par an. On part de la mise et on **remonte** jusqu'au nombre de passagers.
--- etape but="Ce que le bateau doit laisser par an" ---
$\frac{900}{2{,}577} = 349$ k€, avec $A_3 = 2{,}577$.
--- etape but="Retirer l'impôt évité par l'usure" ---
$0{,}25 \times 300 = 75$. Les passagers doivent apporter $349 - 75 = 274$ k€.
--- etape but="Revenir avant impôt" ---
Sur $1$ € gagné, il en reste $0{,}75$ : il faut donc $\frac{274}{0{,}75} = 366$ k€.
--- etape but="Remettre les coûts fixes, puis compter" ---
$\frac{366 + 120}{6} = 81$ milliers. Le point mort comptable n'était que de $70$.
:::

:::estompe ref=K08 kp=FIN-106.C3:points-morts montrer=1 parties=b,c,d titre="Le bateau hybride, à trous"
Un vendeur propose moins cher : $1\,500$ k€, cinq ans, $8$ € laissés par passager, $200$ k€ de coûts fixes payés. Même route, à rebours.
--- etape but="Ce que le bateau doit laisser par an" ---
$\frac{1\,500}{3{,}993} = 375{,}7$ k€.
--- etape but="Retirer l'impôt évité par l'usure" ---
$375{,}7 - 0{,}25 \times 300 = 300{,}7$ k€.
--- etape but="Revenir avant impôt, remettre les coûts fixes" ---
$\frac{300{,}7}{0{,}75} + 200 = 600{,}9$ k€.
--- etape but="Compter les passagers" ---
$\frac{600{,}9}{8} = 75{,}1$ milliers.
:::

:::piege ref=K09 kp=FIN-106.C3:points-morts confiance=oui titre="Et si l'argent ne coûtait rien ?"
Un cousin de Yannis prête sans intérêts et n'exige rien. Fais descendre le taux exigé jusqu'à $0$ %, et cherche où va le second seuil.
--- apres ---
Les deux seuils se rejoignent. Le point mort comptable **est** un point mort en VAN, dans un monde où l'attente est gratuite. L'écart entre les deux, c'est exactement le prix du temps.
:::

:::recap refs=P1,K10 kp=FIN-106.C3:points-morts titre="Deux seuils, sans regarder"
:::

## Deuxième attaque : une seule chose tourne mal {#S2}

:::predire ref=K11 kp=FIN-106.C3:sensibilite titre="Le podium des accidents"
Yannis revient avec une nouvelle étude : $105\,000$ passagers. Cette fois la VAN est de $+175$ k€, et le stylo ressort. Attaque à nouveau. Cinq accidents, tous de $10$ %, un seul à la fois. Lequel fait le plus mal ? Classe-les de tête.
--- apres ---
Ce qui revient chaque année et sur chaque passager pèse plus lourd qu'une somme payée une fois. $10$ % d'un petit nombre reste un petit nombre.
:::

:::exemple ref=K12 kp=FIN-106.C3:sensibilite pourquoi_apres=1 titre="Le billet passe à 10,80 €"
Les $105\,000$ passagers restent, le reste ne bouge pas. On suit l'argent perdu, du guichet jusqu'à la VAN.
--- etape but="Ce que le guichet perd par an" ---
$1{,}20 \times 105 = 126$ k€.
--- etape but="Ce que l'impôt absorbe" ---
Moins de bénéfice, moins d'impôt : la perte réelle est de $126 \times 0{,}75 = 94{,}5$ k€.
--- etape but="Cinq ans, ramenés à aujourd'hui" ---
$94{,}5 \times 3{,}993 = 377$ k€.
--- etape but="La nouvelle VAN" ---
$175 - 377 = -202$ k€. Un billet à peine moins cher, et le projet s'effondre.
:::

:::estompe ref=K13 kp=FIN-106.C3:sensibilite montrer=1 parties=b,c titre="Dix passagers sur cent restent à quai"
Le billet revient à $12$ €. Cette fois, ce sont les passagers qui manquent. Attention à ce qu'un passager absent emporte avec lui.
--- etape but="Les passagers perdus" ---
$10$ % de $105$ : $10{,}5$ milliers par an.
--- etape but="Le flux perdu par an, après impôt" ---
Un absent ne paie pas $12$ €, mais il économise $2$ € : $10{,}5 \times 10 \times 0{,}75 = 78{,}75$ k€.
--- etape but="L'effet sur la VAN" ---
$-78{,}75 \times 3{,}993 = -314$ k€.
:::

:::carte ref=K14 kp=FIN-106.C3:sensibilite lire=def-sensibilite figure=tornade titre="La tornade"
Mesurer une **sensibilité** : bouger une hypothèse, **une seule**, et lire ce que la VAN y perd. On empile les barres, de la plus longue à la plus courte. Le dessin a la forme d'une **tornade** (*tornado chart*). Fais-la parler.
:::

:::carte ref=K15 kp=FIN-106.C3:sensibilite titre="À toi : 2022 recommence"
En 2022, les prix ont monté de $5{,}2$ % en moyenne en France (Insee). L'équipage, l'assurance et le quai suivraient. Le billet, lui, est affiché pour cinq ans.
:::

:::carte ref=K16 kp=FIN-106.C3:sensibilite lire=def-marge titre="Jusqu'où peut-on se tromper ?"
La **marge de sécurité** d'une hypothèse est la plus grande erreur qu'elle supporte avant que la VAN tombe à zéro. Ici, le prix pousse la VAN en ligne droite : deux fois plus de baisse, deux fois plus de perte.
--- apres ---
Refais-le avec les passagers : $\frac{175}{314} \times 10 = 5{,}6$ %. Ôte $5{,}6$ % à $105$, et tu retombes sur $99$ : ton second seuil. Un point mort et une marge de sécurité disent la même chose, l'un en passagers, l'autre en pour cent.
:::

:::piege ref=K17 kp=FIN-106.C3:sensibilite confiance=oui titre="Il te reste une semaine"
La tornade est sur le bureau. Avant la signature, tu as le temps de vérifier **une** hypothèse à fond. Yannis pointe la plus grosse barre.
--- apres ---
La tornade suppose que tout bouge de $10$ %. La réalité, non. Longueur de la barre **et** place réelle pour bouger : il faut les deux.
:::

:::python kp=FIN-106.C3:sensibilite titre="Quinze avenirs d'un coup"
```python
# VAN en k€, q en milliers
A5 = 3.993   # 5 ans, à 8 %

def van(prix, q):
    brut = (prix - 2) * q - 350
    flux = 0.75 * brut + 120
    return flux * A5 - 2400

# À 12 €, seuil : 99,1,
# donc 991 k€ laissés en tout.
vol = (85, 95, 105, 115, 125)
for prix in (11, 12, 13):
    n = 0   # VAN positives
    for q in vol:
        if van(prix, q) > 0:
            n = n + 1
    print(prix, n)
```
```sortie
11 2
12 3
13 4
```
--- apres ---
Un escalier : il faut $110$ milliers à $11$ €, $99$ à $12$ €, $90$ à $13$ €. Mets maintenant `A5 = 3.605` : le taux exigé passe à $12$ %, et chaque ligne perd un avenir.
:::

:::recap refs=P2,P3 kp=FIN-106.C3:sensibilite titre="Une barre, une marge"
:::

## Troisième attaque : trois avenirs, un seul bateau {#S3}

:::predire ref=K18 kp=FIN-106.C3:scenarios confiance=oui titre="Sept chances sur dix"
Le téléphone sonne : la région vend le droit d'accoster sur une seconde île. Yannis compte sur ses doigts. « Je gagne sept fois sur dix. Je prends. »
--- apres ---
Gagner souvent ne dit pas combien on gagne. Il faut peser chaque avenir deux fois : par ce qu'il rapporte, et par sa chance d'arriver.
:::

:::carte ref=K19 kp=FIN-106.C3:scenarios lire=def-van-esperee titre="Peser les avenirs"
**VAN espérée** : la VAN de chaque avenir, multipliée par sa probabilité, puis tout additionné. Une moyenne, où les avenirs probables pèsent plus lourd. Les mathématiciens disent **espérance** ; un module de probabilités y reviendra.
:::

:::manipuler modele=loi famille=finie ref=K20 kp=FIN-106.C3:scenarios titre="Le prix du droit" valeurs=-600,400,900 probas=0.3,0.5,0.2 mise=400 mise_min=0 mise_max=400 mise_pas=25 seuil=0 unite_x=k€ nom_x="VAN" sans=ecart_type
Retour au droit d'accoster. Le curseur « mise » est le prix payé aujourd'hui : il s'enlève à chaque avenir. Baisse-le jusqu'à ce que la VAN espérée cesse d'être négative. Surveille aussi les bâtons colorés.
--- apres ---
À $400$ comme à $200$, trois chances sur dix de perdre. Le risque de perdre n'a pas bougé, et le projet est passé de mauvais à neutre. « Combien de chances ? » n'est donc pas la bonne question.
:::

:::predire ref=K21 kp=FIN-106.C3:moyenne-trompeuse confiance=oui titre="« En moyenne, ça ne change rien »"
Retour à la navette. Une étude plus honnête donne trois avenirs. « La moyenne est toujours de $105\,000$ », dit Yannis. « Donc toujours $+175$. » Tu remarques une petite plaque vissée dans la cabine : le nombre de places.
--- apres ---
Une bonne surprise qui reste à quai ne console pas d'une mauvaise. De combien le projet plonge-t-il ? À toi de le peser.
:::

:::estompe ref=K22 kp=FIN-106.C3:moyenne-trompeuse montrer=1 parties=b,c titre="Trois années possibles, une pesée"
Un avenir après l'autre, puis la moyenne. La VAN suit les passagers **transportés**, pas les passagers espérés.
--- etape but="Demande faible : 60 milliers" ---
$3{,}993 \times (7{,}5 \times 60 - 142{,}5) - 2\,400 = -1\,172$ k€.
--- etape but="Demande forte : 150 milliers sur le quai" ---
$115$ embarquent : $3{,}993 \times (7{,}5 \times 115 - 142{,}5) - 2\,400 = 475$ k€.
--- etape but="Peser les trois avenirs" ---
$0{,}25 \times (-1\,172) + 0{,}5 \times 175 + 0{,}25 \times 475 = -87$ k€.
:::

:::carte ref=K23 kp=FIN-106.C3:moyenne-trompeuse lire=def-moyenne figure=plafond titre="Là où la droite se casse"
La **VAN du scénario moyen** n'est pas la **VAN espérée**. Les deux coïncident quand la VAN suit la demande en ligne droite. Ici la droite se casse à $115$ : au-dessus, plus rien à gagner ; en dessous, tout reste à perdre.
--- apres ---
C'est le plafond qui créait l'écart, pas le hasard. Partout où quelque chose plafonne (des places, un stock, une usine), la moyenne des demandes ment sur la moyenne des gains.
:::

:::pont ref=K24 kp=FIN-106.C3:moyenne-trompeuse domaine=physique titre="Dix nœuds, trente nœuds"
Le même piège, sans argent. La navette part face au vent et revient dans le bon sens. Un passager fait la moyenne dans sa tête.
--- apres ---
Elle passe trois fois plus de temps à aller lentement. Le temps ne suit pas la vitesse en ligne droite : la moyenne des vitesses ment sur la vitesse moyenne.
:::

:::recap refs=P4,P5 kp=FIN-106.C3:scenarios titre="Peser, puis plafonner"
:::

## La parade : et si l'on pouvait s'arrêter ? {#S4}

:::predire ref=K25 kp=FIN-106.C3:etapes confiance=oui titre="Soixante mille euros pour une réponse"
Yannis froisse le contrat. À ce moment, un confrère passe la tête : « Je te loue mon bateau un an, pour voir. » Yannis hausse les épaules. « Payer pour un projet qui perd déjà ? »
--- apres ---
Un essai ne change pas l'avenir. Il change ce que tu feras, une fois l'avenir connu. Toute sa valeur est là.
:::

:::carte ref=K26 kp=FIN-106.C3:etapes lire=def-essai figure=arbre-essai titre="Le droit, sans l'obligation"
Un **essai** achète une réponse avant la grosse dépense. Ensuite, on a le **droit** d'acheter, jamais l'obligation. En finance, un droit de ce genre s'appelle une option, ici une **option réelle** : tu les étudieras plus tard. Lis l'arbre, branche par branche.
:::

:::estompe ref=K27 kp=FIN-106.C3:etapes montrer=1 parties=b,c titre="Combien vaut le projet, avec l'essai ?"
L'essai coûte $60$ k€ aujourd'hui. On n'achète qu'après la réponse, dans un an. Les VAN sont comptées au jour de l'achat.
--- etape but="Peser les trois branches" ---
$0{,}25 \times 0 + 0{,}5 \times 175 + 0{,}25 \times 475 = 206{,}3$ k€, dans un an.
--- etape but="Ramener à aujourd'hui" ---
$\frac{206{,}3}{1{,}08} = 191$ k€.
--- etape but="Payer l'essai" ---
$191 - 60 = 131$ k€. Sans l'essai, le même bateau valait $-87$.
:::

:::classer ref=K28 kp=FIN-106.C3:etapes titre="Quatre dossiers, trois tampons"
Quatre armateurs, quatre projets, une chance sur deux à chaque fois. L'essai dure quelques jours : oublie l'actualisation. Pour chacun, compare trois sommes, pas une de plus.
--- apres ---
Un essai rapporte la perte qu'il évite, multipliée par sa chance d'arriver. S'il coûte plus cher, on s'en passe. Et s'il ne peut rien changer à la décision, il ne vaut rien.
:::

:::piege ref=K29 kp=FIN-106.C3:scenarios confiance=oui titre="L'autre parade : tout noircir"
Le comptable de Yannis a une autre méthode. « C'est risqué, alors je me couvre. Je baisse les prévisions **et** je monte le taux. » Avec lui, la VAN tombe à $-480$ k€.
--- apres ---
De $+175$ à $-480$, sans une seule information de plus. La peur s'écrit à un seul endroit : dans les scénarios, ou dans le taux. Pas dans les deux.
:::

:::recap refs=P6,K10 kp=FIN-106.C3:etapes titre="La parade, puis un vieux seuil"
:::

## Comme en entretien {#S5}

:::carte ref=K30 kp=FIN-106.C3:scenarios titre="Pile ou face à sept cents"
Un recruteur griffonne deux nombres sur une feuille, $+400$ et $-300$, et la retourne vers toi.
:::

:::carte ref=K31 kp=FIN-106.C3:points-morts titre="« On gagne vingt par an, et vous refusez ? »"
Le directeur commercial est agacé. Son magasin n'a jamais perdu un euro. Tu as une minute pour le convaincre, et il n'aime pas les sigles.
:::

:::carte ref=K32 kp=FIN-106.C3:sensibilite confiance=oui titre="La grande barre et la petite"
Deux hypothèses, deux barres très inégales. Avant de répondre, cherche dans l'énoncé ce que chacune peut **vraiment** faire.
:::

:::carte ref=K33 kp=FIN-106.C3:scenarios titre="« J'ai été prudent partout »"
Un stagiaire te rend son dossier avec fierté : chaque ligne a été choisie du mauvais côté. Mesure ce que cela décrit.
:::

:::carte ref=K34 kp=FIN-106.C3:etapes titre="Chercher de l'eau chaude"
Un forage pour chauffer un quartier. Sept fois sur dix, le trou est sec. Le conseil municipal veut dire non. Toi, tu regardes la dernière ligne du devis.
:::
