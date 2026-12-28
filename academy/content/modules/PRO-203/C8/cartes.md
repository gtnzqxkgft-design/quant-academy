## Une décision, un hasard {#S1}

:::mission ref=K01 kp=PRO-203.C8:indice retour=S6 titre="60 k€ pour savoir : tu paies ?"
Le foreur a déjà garé sa machine devant les serres et regarde sa montre. La géologue, elle, demande trois semaines et $60$ k€. La maraîchère se tourne vers toi.
--- apres ---
Une information vaut ce qu'elle change dans ta décision. Calcule la moyenne avec elle et sans elle : l'écart est le prix à ne pas dépasser.
:::

:::predire ref=K02 kp=PRO-203.C8:remonter confiance=oui titre="Deux voisins se disputent au marché"
« La plupart des trous sont à sec, c'est de la folie ! » « Oui, mais quand ça marche, ça rapporte bien plus ! » Pour les départager, fais creuser cent terrains d'un coup.
--- apres ---
Les deux voisins disaient vrai, et aucun ne comptait tout. Divise ce total par cent : tu as la **valeur attendue** d'un forage. C'est l'espérance de tes cours de probabilités (*expected value* en anglais).
:::

:::predire ref=K03 kp=PRO-203.C8:arbre titre="Raconte l'histoire dans l'ordre"
Avant de dessiner une décision, il faut savoir la raconter. Méfie-toi d'une chose : l'eau, elle, est là depuis dix mille ans.
--- apres ---
Choisir, apprendre, choisir, apprendre. Le dessin qui arrive suit exactement ce rythme.
:::

:::carte ref=K04 kp=PRO-203.C8:arbre lire=def-arbre figure=arbre-forage titre="Un carré, un rond"
Un **carré** : je décide. Un **rond** : le hasard décide. On dessine de gauche à droite, dans l'ordre où l'on **apprend** les choses, avec un montant au bout de chaque branche. C'est un **arbre de décision** (*decision tree* en anglais).
:::

:::exemple ref=K05 kp=PRO-203.C8:remonter pourquoi_apres=2 figure=arbre-forage titre="On le dessine à l'endroit, on le lit à l'envers"
« Joli dessin. Et maintenant, je fore ou pas ? » Pars du bout des branches et reviens vers la gauche.
--- etape but="Le rond : une moyenne" ---
$0{,}4 \times 300 - 0{,}6 \times 150 = 30$ k€.
--- etape but="L'autre branche" ---
Ne pas forer : $0$.
--- etape but="Le carré : la meilleure branche" ---
$30$ bat $0$. Elle fore, et le carré vaut $30$ k€.
--- etape but="La phrase à dire" ---
« Sur beaucoup de terrains comme le tien, forer rapporte $30$ k€ par terrain. »
:::

:::piege ref=K06 kp=PRO-203.C8:remonter confiance=oui titre="Le neveu a un tableur"
Il a refait ton calcul dans le train et trouve moitié moins. Son tableau a de très belles couleurs.
--- apres ---
Sur un rond, une moyenne. Sur un carré, la **meilleure branche**. Le neveu mettra une semaine à s'en remettre.
:::

:::estompe ref=K08 kp=PRO-203.C8:remonter montrer=1 titre="La conserverie veut une réponse ce soir"
Pendant ce temps, les tomates mûrissent. Un camion attend dans la cour, et le chauffeur a laissé tourner le moteur.
--- etape but="Le dessin" ---
Un carré : signer, ou attendre. Au bout de « signer » : $45$. Au bout de « attendre » : un rond, beau temps ou pluie.
--- etape but="Le rond" ---
$0{,}7 \times 60 + 0{,}3 \times 5 = 43{,}5$ k€.
--- etape but="Le carré" ---
$45$ bat $43{,}5$ : elle signe.
:::

:::manipuler modele=fonction famille=affine ref=K07 kp=PRO-203.C8:remonter titre="À partir de quelle chance ?" m=2.5 p=-50 x=0 x_min=0 x_max=60 x_pas=5 nom_x="chance d'eau" nom_y="résultat moyen" unite_x=% unite_y=k€ sans=formule masquer=racines
Un puits peu profond : $+200$ k€ ou $-50$ k€. Pars d'un terrain sans eau. Monte la chance jusqu'à ce que creuser cesse de perdre de l'argent en moyenne.
--- apres ---
Une réussite paie quatre échecs. Ce point où forer et renoncer se valent s'appelle la **bascule** : $\dfrac{\text{perte}}{\text{gain} + \text{perte}}$. Garde-la, elle va resservir trois fois.
:::

:::recap refs=K09,K10,P1 kp=PRO-203.C8:arbre titre="Sans regarder"
:::

## Le prix d'une certitude {#S2}

:::predire ref=K11 kp=PRO-203.C8:certitude confiance=oui titre="Le sourcier du village"
Un homme arrive avec une baguette de noisetier. « Moi, je ne me trompe jamais. » Personne n'y croit, et toi non plus. Fais pourtant **comme si** c'était vrai, et cherche ce qu'il vaudrait.
--- apres ---
Pourquoi calculer le prix d'un homme qui n'existe pas ? Parce qu'aucune étude réelle ne fera mieux que lui. Son prix est un **plafond**.
:::

:::carte ref=K13 kp=PRO-203.C8:certitude lire=def-plafond figure=arbre-devin titre="Une minute pour jeter une brochure"
Avec le devin, le rond passe **avant** le carré : elle apprend, puis elle choisit.

**Prix d'une certitude** = valeur en sachant tout, moins valeur sans rien savoir.

C'est le prix maximal de **n'importe quelle** étude sur ce projet.
:::

:::carte ref=K14 kp=PRO-203.C8:certitude titre="Le voisin aux kiwis"
Le voisin a entendu parler du devin. Il veut le sien, et il a déjà sorti son portefeuille. Dis-lui où s'arrêter.
:::

:::manipuler modele=fonction famille=affine ref=K15 kp=PRO-203.C8:certitude titre="Quand vaut-il le plus cher ?" m=1.5 p=0 compare=affine compare_m=-0.5 compare_p=50 x=0 x_min=0 x_max=100 x_pas=5 y_min=0 y_max=60 nom_x="chance d'eau" nom_y="valeur du devin" unite_x=% unite_y=k€ nom_a="bons terrains" nom_b="trous évités" sans=racines,formule
Un puits : $+150$ ou $-50$ k€. Le devin vaut la plus **basse** des deux droites. Avance la chance d'eau, et cherche l'endroit où cette plus basse est au plus haut.
--- apres ---
Regarde où tu es : $\frac{50}{150 + 50}$, c'est la bascule. Savoir vaut le plus cher là où tu **hésites** le plus.
:::

:::piege ref=K16 kp=PRO-203.C8:certitude confiance=oui titre="Le neveu tient sa revanche"
Il a trouvé un terrain bien plus mauvais, et un devin bien plus cher. « Logique, non ? »
--- apres ---
« Sans étude » ne veut pas dire « forer à l'aveugle ». Cela veut dire : prendre la **meilleure décision possible** avec ce que l'on sait. Ne rien faire en est une.
:::

:::recap refs=K12,P2 kp=PRO-203.C8:certitude titre="Sans regarder"
:::

## Le prix d'un indice {#S3}

:::predire ref=K17 kp=PRO-203.C8:indice confiance=oui titre="La géologue, elle, se trompe parfois"
Pas de baguette, mais des mesures, et deux chiffres honnêtes au dos de sa brochure. Imagine que son avis vienne de tomber : favorable.
--- apres ---
La chance d'eau est passée de $40$ à $64$ %. Ce n'est plus une certitude, c'est un **indice**. Reste à le traduire en euros.
:::

:::exemple ref=K18 kp=PRO-203.C8:indice pourquoi_apres=3 figure=cent-terrains titre="Cent terrains, deux tas"
« Tes pourcentages me donnent mal à la tête », dit la maraîchère. Alors tu dessines cent terrains.
--- etape but="Ceux qui ont de l'eau" ---
$40$ terrains : $32$ avis favorables, $8$ défavorables.
--- etape but="Ceux qui sont secs" ---
$60$ terrains : $18$ avis favorables, $42$ défavorables.
--- etape but="Après un avis favorable" ---
$\frac{32}{50} = 64$ % d'eau. Forer vaut $\frac{32 \times 300 - 18 \times 150}{50} = 138$ k€. Elle fore.
--- etape but="Après un avis défavorable" ---
$\frac{8}{50} = 16$ % d'eau. Forer vaudrait $-78$ k€. Elle renonce : $0$.
--- etape but="Avec l'étude, en moyenne" ---
$\frac{50 \times 138 + 50 \times 0}{100} = 69$ k€ par terrain.
:::

:::manipuler modele=loi famille=finie ref=K19 kp=PRO-203.C8:indice titre="Combien peux-tu lui donner ?" valeurs=-150,0,300 probas=0.18,0.5,0.32 mise=0 mise_min=0 mise_max=60 mise_pas=1 nom_x="résultat final" unite_x=k€ sans=ecart_type
Trois fins possibles avec l'étude. La **mise**, c'est ce que tu paies à la géologue. Monte-la jusqu'à ce que l'espérance retombe sur les $30$ k€ d'un forage immédiat.
--- apres ---
En dessous de ce prix, tu achètes l'étude. Au-dessus, tu fores sans attendre. Elle en demandait $60$, et elle n'a pas dit son dernier mot.
:::

:::carte ref=K20 kp=PRO-203.C8:indice lire=def-indice figure=arbre-etude titre="L'arbre entier"
**Prix maximal d'une étude** = valeur avec elle, moins valeur sans elle.

Après **chaque** avis, la maraîchère choisit de nouveau. Un avis défavorable n'est pas un ordre : c'est une nouvelle chance d'eau, à mettre dans le même calcul.
:::

:::estompe ref=K21 kp=PRO-203.C8:indice montrer=1 titre="Le voisin renonce au devin"
Faute de devin, il a trouvé un laboratoire. Moins sûr, mais il existe. Dis-lui jusqu'où monter.
--- etape but="Les bonnes terres" ---
$90$ % de $30$ : $27$ avis favorables. Les $3$ autres seront manquées.
--- etape but="Tous les avis favorables" ---
$10$ % de $70$ : $7$ mauvaises terres passent aussi. En tout, $34$.
--- etape but="Son projet avec l'analyse" ---
$\frac{27 \times 260 - 7 \times 90}{100} = 63{,}9$ k€ par terre.
--- etape but="Le prix maximal" ---
$63{,}9 - 15 = 48{,}9$ k€.
:::

:::piege ref=K22 kp=PRO-203.C8:indice confiance=oui titre="La géologue se défend"
Elle pose un caillou sec sur la table. Son argument est court, et la maraîchère hoche déjà la tête.
--- apres ---
Un raccourci à garder : **échecs évités** moins **occasions manquées**. Ici, $\frac{42 \times 150 - 8 \times 300}{100} = 39$ k€. Il ne vaut que si, sans étude, tu aurais agi.
:::

:::fichier nom=arbre-serres.xlsx corrige=arbre-serres-corrige.xlsx ref=K23 kp=PRO-203.C8:indice titre="Change une case, tout l'arbre bouge"
Les hypothèses sont en haut, les cent terrains sont déjà comptés. Il te reste trois cellules jaunes. Vérifie d'abord que tu lis $39$, puis change la chance d'eau.
--- apres ---
À $40$ %, l'étude évitait des trous. À $25$ %, elle fait l'inverse : elle trouve quelques bons terrains à quelqu'un qui n'aurait pas creusé.
:::

:::recap refs=K20,K02,P3 kp=PRO-203.C8:indice titre="Sans regarder"
:::

## L'avis qui ne change rien {#S4}

:::predire ref=K24 kp=PRO-203.C8:inutile confiance=oui titre="Six fois moins cher"
La géologue a compris la leçon : elle brade. Et cette fois, le terrain est bien meilleur.
--- apres ---
Une étude sérieuse, presque gratuite, et qui ne vaut rien. Elle n'a pas changé. C'est ta décision qui était déjà prise.
:::

:::estompe ref=K25 kp=PRO-203.C8:inutile montrer=1 titre="« Prouve-le », dit la géologue"
Elle est vexée. Elle veut un nombre, pas une opinion. Prends cent terrains et ne garde que ses mauvaises nouvelles.
--- etape but="De l'eau, malgré l'avis" ---
$20$ % de $80$ : $16$ terrains.
--- etape but="Les terrains secs" ---
$70$ % de $20$ : $14$ terrains. Avec les $16$ autres, $30$ avis défavorables.
--- etape but="Forer quand même" ---
$\frac{16 \times 300 - 14 \times 150}{30} = 90$ k€ par terrain.
--- etape but="Le prix de l'étude" ---
On fore après les deux avis, comme sans étude : $0$.
:::

:::carte ref=K26 kp=PRO-203.C8:inutile lire=def-inutile figure=ou-savoir-compte titre="Deux questions avant de payer"
Que ferais-tu si la réponse était **bonne** ? Et si elle était **mauvaise** ? Si tu fais deux fois la même chose, l'information vaut $0$ pour décider. Même exacte. Même gratuite. La figure montre où cela arrive aux serres.
:::

:::pont ref=K27 kp=PRO-203.C8:inutile domaine=finance titre="Fouiller avant de signer"
Avant de racheter une société, on paie des spécialistes pour fouiller ses comptes et ses contrats : c'est l'**audit d'acquisition** (*due diligence* en anglais). Combien vaut leur regard ?
--- apres ---
Un audit sert aussi à renégocier le prix ou à obtenir une garantie : il peut donc valoir plus que ce calcul. Mais si rien de ce qu'il trouve ne peut changer la signature, tu paies un gros classeur.
:::

:::piege ref=K28 kp=PRO-203.C8:inutile confiance=oui titre="Livrée en mars"
Dernière offre de la géologue. Le prix est enfin sous les $39$ k€, et la maraîchère sort son stylo. Regarde le calendrier au mur.
--- apres ---
Une information a une date limite : le jour où tu décides. Après, c'est de l'histoire.
:::

## Une seule fois {#S5}

:::predire ref=K29 kp=PRO-203.C8:une-fois confiance=oui titre="La banquière ouvre un classeur"
Jusqu'ici, la maraîchère pouvait encaisser l'échec. Change une seule ligne du dossier : elle n'a plus que $100$ k€. La banquière lève les yeux : « Et s'il n'y a pas d'eau, vous payez avec quoi ? »
--- apres ---
Ta moyenne est juste. Elle parle de cent forages, et la maraîchère n'en fera qu'**un**. Comment garder ce bon projet sans jouer la ferme ?
:::

:::manipuler modele=loi famille=binomiale ref=K30 kp=PRO-203.C8:une-fois titre="Cinquante fermes, une seule caisse" n=50 p=0.4 seuil=25 seuil_min=10 seuil_max=30 seuil_pas=1 cote=gauche nom_x=réussites sans=ecart_type
Une coopérative met en commun cinquante forages sans lien entre eux. Combien de réussites, au plus, la laissent en perte ? Calcule, place le seuil là, et lis la probabilité.
--- apres ---
Seule, six chances sur dix de perdre. À cinquante, environ une sur six. Personne n'est devenu meilleur foreur : on a seulement partagé.
:::

:::carte ref=K31 kp=PRO-203.C8:une-fois lire=def-survivre titre="D'abord survivre, ensuite comparer"
1. **Écarte** ce que tu ne peux pas te permettre de perdre.
2. **Transforme** : partager, étaler, essayer en petit.
3. **Compare** les valeurs attendues de ce qui reste.

Dans cet ordre. La moyenne vient en dernier.
:::

:::piege ref=K32 kp=PRO-203.C8:une-fois confiance=oui titre="La coopérative a une idée"
Cinquante camions, cinquante routes : c'est fatigant. Pour aller plus vite, elle décide de creuser les cinquante trous dans la même vallée.
--- apres ---
Mettre en commun protège si les hasards sont **séparés**. Avant d'additionner des projets, cherche ce qui les ferait tomber tous ensemble.
:::

:::recap refs=K33,K27,P5 kp=PRO-203.C8:une-fois titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K34 kp=PRO-203.C8:certitude titre="Le devin, en trente secondes"
Pas de papier. On attend un nombre, puis la phrase qui le justifie.
:::

:::carte ref=K35 kp=PRO-203.C8:indice titre="« Et s'il se trompe parfois ? »"
Le recruteur garde la même affaire et abîme le devin. Souviens-toi du raccourci : il fait gagner une bonne minute.
:::

:::carte ref=K36 kp=PRO-203.C8:indice titre="Deux vendeurs, un seul chèque"
L'offre la plus chère, ou la moins chère ? Aucun des deux prix ne répond à la question.
:::

:::carte ref=K37 kp=PRO-203.C8:une-fois titre="La banque dit oui, toi non"
Cette question sert à repérer ceux qui récitent. Prends dix secondes avant de donner tort à quelqu'un.
:::

:::carte ref=K38 kp=PRO-203.C8:indice titre="« D'où sortent vos 40 % ? »"
La question qui fait tomber beaucoup de beaux calculs. Tu ne connais pas la vraie chance d'eau. Montre que ta décision n'en a pas besoin.
--- apres ---
« Et si je me trompais, de combien ? » Tu viens d'y répondre pour ta propre hypothèse : même fausse, elle ne change pas la décision. Un chiffre qui résiste à cette question mérite qu'on signe dessus.
:::
