## Cinq mains levées {#S1}

:::mission ref=K01 kp=FIN-201.C3:rendement-exige retour=S6 titre="Neuf millions pour toujours"
Neuf heures, au siège d'Ondarive : des piscines gérées pour des villes, et quelques parcs d'attractions. Balthazar, le président, déroule le plan d'un nouveau parc. Qui est pour ? Cinq administrateurs, cinq mains levées. Tu tiens le stylo du compte rendu. Mais avant d'écrire, on te demande ton avis.
--- apres ---
Le taux d'un projet vient du risque du projet. Ni le taux de la banque, ni le coût du capital du groupe entier ne le remplacent.
:::

:::predire ref=K02 kp=FIN-201.C3:rendement-exige titre="L'ami à cinq pour cent"
Cyprien a passé quarante ans dans une banque. « Quatre pour cent ! À ce prix-là, on ne réfléchit pas, on emprunte. » Avant de lui répondre, déplace la scène chez toi.
--- apres ---
Cyprien repose son café. « Je prêtais à qui pouvait rembourser. Le projet, je l'ouvrais à peine. » Reste à savoir qui, chez Ondarive, joue le rôle des parents.
:::

:::estompe ref=K03 kp=FIN-201.C3:rendement-exige montrer=1 parties=b,c titre="Il pleut une année sur deux"
« Le parc rapporte $9$, la banque prend $4$ : cinq millions gratuits », insiste Cyprien. Ces cinq millions sont une moyenne. Ouvre-la. On ignore l'impôt.
--- etape but="Le parc, en moyenne" ---
$\dfrac{1 + 17}{2} = 9$ M€ par an.
--- etape but="L'année de pluie, pour les actionnaires" ---
$1 - 4 = -3$ M€ : les piscines paient la banque à la place du parc.
--- etape but="L'année de soleil" ---
$17 - 4 = 13$ M€. La banque, elle, a reçu $4$ les deux fois.
:::

:::carte ref=K04 kp=FIN-201.C3:rendement-exige lire=def-rendement-exige titre="Le taux vient du risque, pas du prêteur"
La banque ne sent pas la pluie. Les actionnaires, si. Le **rendement exigé** d'un projet est donc ce que rapporte, ailleurs, un placement **de même risque**. En choisissant le projet, on renonce à l'autre : c'est son coût, le **coût du capital**. Le taux du prêt n'y change rien.
:::

:::piege ref=K05 kp=FIN-201.C3:rendement-exige confiance=oui titre="Et si l'on payait comptant ?"
Balthazar croit tenir la parade : « Très bien, oublions la banque. Nous avons cent millions en caisse. Cet argent-là ne coûte rien. »
--- apres ---
L'argent des actionnaires n'envoie pas de facture. Il a pourtant un coût : ce qu'il rapporterait ailleurs, à risque égal. Cyprien baisse la main. **Pour : 4. Contre : 1.** Sa voisine garde la sienne levée : « Même risque, c'est vite dit. »
:::

## Combien de points de plus ? {#S2}

:::predire ref=K06 kp=FIN-201.C3:medaf titre="Quand la bourse tousse"
Philippine a construit des ponts. « Un parc secoue plus qu'une piscine, je te crois. De **combien** ? Je ne vote pas sur une impression. » Elle te tend le relevé d'une société cotée, sans dette, qui n'a que des parcs.
--- apres ---
Elle ne perd pas « deux points de plus » : elle bouge $1{,}4$ fois plus. Un seul nombre résume des années de secousses. Philippine sort un crayon.
:::

:::carte ref=K07 kp=FIN-201.C3:medaf lire=def-beta titre="Un nombre pour les secousses"
Ce nombre s'appelle le **bêta**, noté $\beta$. Quand la bourse bouge de $1\ \%$, l'action bouge **en moyenne** de $\beta\ \%$, dans le même sens. La bourse entière a donc un bêta de $1$ ; un placement sans risque, un bêta de $0$. À toi de le lire dans des variations.
:::

:::estompe ref=K08 kp=FIN-201.C3:medaf montrer=1 parties=b,c titre="Fabrique un parc avec deux placements"
On sait compter les secousses. Reste à leur donner un prix. Voici deux ingrédients : un compte sans risque, et un fonds qui copie la bourse. En les mélangeant, tu peux fabriquer le bêta que tu veux.
--- etape but="Moitié-moitié : le bêta" ---
La bourse perd $10\ \%$ : $50$ € en perdent $5$, les autres rien. Le mélange perd $5\ \%$, donc $\beta = 0{,}5$.
--- etape but="Moitié-moitié : le rendement" ---
$0{,}5 \times 8 + 0{,}5 \times 3 = 5{,}5\ \%$.
--- etape but="Avec 140 € dans le fonds" ---
$140 \times 8\ \% - 40 \times 3\ \% = 11{,}2 - 1{,}2 = 10$ €, pour $100$ € à toi. Ce mélange bouge $1{,}4$ fois comme la bourse, **comme les parcs**. Un parc doit donc promettre au moins $10\ \%$.
:::

:::manipuler modele=fonction famille=affine m=5 p=3 niveau=12 x=0 x_min=0 x_max=2.5 x_pas=0.1 nom_x="bêta" nom_y="rendement exigé" unite_y=% sans=racines,formule masquer=antecedent ref=K09 kp=FIN-201.C3:medaf titre="La limite de Philippine"
« Aucun de nos projets ne promet plus de $12\ \%$. À partir de quel bêta faut-il tout refuser ? » Mêmes hypothèses. Fais monter le bêta jusqu'à la ligne.
--- apres ---
Chaque dixième de bêta coûte un demi-point. Et la droite ne part pas de zéro : même sans la moindre secousse, on attend $3\ \%$ de son argent.
:::

:::carte ref=K10 kp=FIN-201.C3:medaf lire=def-medaf figure=droite-risque titre="Trois nombres, un rendement exigé"
La droite a un nom, le **MEDAF** (*CAPM*) :

$k_e = r_f + \beta \times \text{prime}$

On part du taux sans risque $r_f$. On ajoute le bêta, multiplié par la **prime de risque du marché** : ce que l'on attend de la bourse **en plus** de $r_f$, ici $8 - 3 = 5$ points. Le résultat, $k_e$, est le **coût des fonds propres**. La preuve viendra dans un prochain module.
:::

:::piege ref=K11 kp=FIN-201.C3:medaf confiance=oui titre="Quatorze virgule soixante-douze"
Philippine a cherché toute seule, et cette fois le chiffre est **réel** : SPY, un fonds qui copie la bourse américaine, a gagné 14,72 % par an de fin 2015 à fin 2025. « Et ta prime ne fait que cinq points ? Prends-en presque douze ! »
--- apres ---
Avec cette prime-là, il faudrait exiger plus de $19\ \%$ d'un parc. La prime est une **hypothèse** sur demain : on l'annonce, on dit d'où elle vient, on montre ce qui change si elle bouge. Philippine range son crayon et baisse la main. **Pour : 3. Contre : 2.**
:::

:::recap refs=K10,K04 kp=FIN-201.C3:medaf titre="Sans regarder"
:::

## Enlever la dette, la remettre {#S3}

:::predire ref=K12 kp=FIN-201.C3:beta-actif titre="Des piscines plus folles que des parcs ?"
Aldric ne quitte jamais les cours de bourse des yeux. Il pose deux relevés devant toi, triomphant : « Les piscines secouent plus que les parcs. Ce parc est donc le choix **prudent**. » Vérifie : ses deux chiffres sont exacts.
--- apres ---
Un bêta lu en bourse mélange deux choses : le métier et la dette. Pour comparer des métiers, il va falloir les séparer. Suis les euros.
:::

:::estompe ref=K13 kp=FIN-201.C3:beta-actif montrer=2 parties=c,d titre="Qui a touché les seize millions ?"
Nautelle n'a que des piscines. Prends un bon mois de bourse, et regarde qui encaisse. L'activité entière vaut ce que valent, ensemble, sa dette et ses actions.
--- etape but="Les actionnaires" ---
$100 \times 16\ \% = 16$ M€ de plus.
--- etape but="La banque" ---
$0$ : elle touchera ses intérêts, ni plus ni moins.
--- etape but="Toute l'activité" ---
$16 + 0 = 16$ M€ pour $200$ M€ de piscines : $+8\ \%$.
--- etape but="Le bêta des piscines, sans dette" ---
$+8\ \%$ quand la bourse gagne $10\ \%$ : $\beta = 0{,}8$. Moins que les $1{,}4$ des parcs.
:::

:::carte ref=K14 kp=FIN-201.C3:beta-actif lire=prop-beta figure=deux-etages titre="Désendetter un bêta"
Tout le gain de l'activité va aux actions : $\beta_E \times E = \beta_A \times (E + D)$. On divise par $E$ :

$\beta_E = \beta_A \left(1 + \dfrac{D}{E}\right)$

Le **bêta d'actif** $\beta_A$ ne parle que du métier. **Désendetter**, c'est diviser par la parenthèse. Ici, ni impôt, ni risque sur la dette.
:::

:::manipuler modele=fonction famille=affine m=1.4 p=1.4 niveau=2.1 x=0 x_min=0 x_max=2 x_pas=0.1 nom_x="dette / fonds propres" nom_y="bêta des actions" sans=racines,formule masquer=antecedent ref=K15 kp=FIN-201.C3:beta-actif titre="Ajoute de la dette, pas de manège"
Aldric veut voir la dette agir. Voici une société de parcs, bêta $1{,}4$ sans dette. Endette-la, dixième par dixième, jusqu'à ce que ses actions atteignent $2{,}1$.
--- apres ---
Aucun manège de plus, et des actions qui secouent moitié plus. Voilà pourquoi un bêta lu en bourse ne se recopie pas : il emporte avec lui la dette de sa société.
:::

:::estompe ref=K16 kp=FIN-201.C3:beta-actif montrer=1 parties=b,c titre="Et nous, combien vaut notre bêta ?"
Aldric joue le jeu : « Alors, pour Ondarive ? » Même méthode, dans l'autre sens. On part des métiers, et on **remet** la dette.
--- etape but="Les deux métiers, si la bourse gagne 10 %" ---
Piscines : $400 \times 8\ \% = 32$. Parcs : $200 \times 14\ \% = 28$. Total : $60$ M€.
--- etape but="Le bêta de l'action" ---
Les $60$ M€ vont aux $400$ d'actions : $+15\ \%$, donc $\beta_E = 1{,}5$.
--- etape but="Le rendement exigé" ---
$k_e = 3 + 1{,}5 \times 5 = 10{,}5\ \%$.
:::

:::piege ref=K17 kp=FIN-201.C3:beta-actif confiance=oui titre="Le copier-coller d'Aldric"
« J'ai déjà fait l'exercice », avoue Aldric. « Pour une petite société de piscines, sans dette. J'ai pris le bêta de Nautelle, tel quel. » Trouve ce qu'il aurait dû exiger.
--- apres ---
Quatre points de trop, à cause de la dette d'une **autre** société. Avec un tel taux, il a dû refuser bien des piscines rentables. Aldric replie ses relevés et baisse la main. **Pour : 2. Contre : 3.** La majorité vient de basculer.
:::

:::recap refs=K14,K06 kp=FIN-201.C3:beta-actif titre="Sans regarder"
:::

## L'addition de l'année {#S4}

:::predire ref=K18 kp=FIN-201.C3:cout-dette titre="Une bonne affaire de l'an dernier"
Ysé, experte-comptable, n'a pas dit un mot. Elle ouvre un classeur : « Une entreprise, ce ne sont pas que des actionnaires. Nous avons aussi une dette. Quel taux mets-tu en face ? » Sur la page, un vieux contrat.
--- apres ---
Un taux exigé se lit **au présent**, pour la dette comme pour les actions. Le vieux contrat fait le bonheur du groupe, avec ou sans projet.
:::

:::carte ref=K19 kp=FIN-201.C3:cout-dette lire=def-cout-dette titre="L'État paie un quart de la note"
Le **coût de la dette** $k_d$ est le taux que les prêteurs demanderaient aujourd'hui. Mais les intérêts réduisent le bénéfice imposable. Avec un impôt $\tau$ de $25\ \%$, payer $4$ d'intérêts évite $1$ d'impôt : il ne sort que $3$. Dans le calcul, on met donc $k_d (1 - \tau)$.
:::

:::piege ref=K20 kp=FIN-201.C3:cout-dette confiance=oui titre="Une remise, à condition d'avoir une note"
Ysé lève un doigt : « Un quart de moins, dis-tu. Ma nièce dirige une jeune société qui perd de l'argent. La remise vaut aussi pour elle ? »
--- apres ---
L'État ne rembourse pas les intérêts : il prend moins d'impôt. Sans impôt à payer, rien à prendre en moins **cette année**. Selon le pays, la perte peut alléger l'impôt d'années futures.
:::

:::predire ref=K21 kp=FIN-201.C3:cmpc titre="Dix et demi pour cent, mais de quoi ?"
Ysé pose le bilan à gauche : capitaux propres, $100$ M€. À droite, l'écran de la bourse : les mêmes actions valent $400$ M€. Tu connais déjà le taux de ces actionnaires. Traduis-le en euros.
--- apres ---
Qui a payé ses actions $400$ ne se contentera pas de $10{,}5$ M€ : ce serait $2{,}6\ \%$ de sa mise. Le bilan raconte ce qui a été versé hier. Le taux s'applique à ce qui pourrait être repris aujourd'hui.
:::

:::exemple ref=K22 kp=FIN-201.C3:cmpc pourquoi_apres=3 titre="Ondarive reçoit l'addition"
Un an de financement, en M€. Les actions valent $400$ en bourse, la dette $200$. Taux : $10{,}5\ \%$ pour les unes, $4\ \%$ pour l'autre, impôt de $25\ \%$.
--- etape but="Les actionnaires attendent" ---
$400 \times 10{,}5\ \% = 42$ M€.
--- etape but="La banque, moins l'impôt évité" ---
$200 \times 4\ \% = 8$, puis $8 \times 0{,}75 = 6$ M€.
--- etape but="L'addition" ---
$42 + 6 = 48$ M€ par an, pour servir tout le monde.
--- etape but="Un taux moyen" ---
$\dfrac{48}{600} = 8\ \%$ de ce que valent, ensemble, les actions et la dette.
:::

:::carte ref=K23 kp=FIN-201.C3:cmpc lire=def-cmpc figure=balance titre="Le point d'équilibre"
C'est le **coût moyen pondéré du capital**, **CMPC** (*WACC*) :

$\dfrac{E}{E + D} \times k_e + \dfrac{D}{E + D} \times k_d (1 - \tau)$

Les poids $E$ et $D$ sont des valeurs de marché. Vois-le comme une balance : le plateau le plus lourd attire le CMPC vers son taux.
:::

:::manipuler modele=fonction famille=affine m=0.08 p=3 niveau=5 x=75 x_min=0 x_max=100 x_pas=5 nom_x="part des actions" nom_y=CMPC unite_x=% unite_y=% sans=racines,formule masquer=antecedent ref=K24 kp=FIN-201.C3:cmpc titre="La case mal lue"
« Mon stagiaire trouve $5\ \%$ pour un client. Ses taux sont justes. » L'erreur est donc dans les poids. Dette : $150$ M€. Actions : $450$ M€ en bourse, $50$ au bilan. Le curseur part de la bonne part, $75\ \%$. Descends jusqu'à la sienne.
--- apres ---
$25\ \%$, c'est $\dfrac{50}{200}$ : il a lu le bilan. Une seule case, et le CMPC tombe de $9$ à $5\ \%$. Ysé referme le classeur et baisse la main. **Pour : 1. Contre : 4.**
:::

:::recap refs=K23,K19 kp=FIN-201.C3:cmpc titre="Sans regarder"
:::

## Pause : le dossier Astrévane {#S5}

:::estompe ref=K25 kp=FIN-201.C3:beta-actif montrer=1 parties=b,c,d titre="Trois cousines cotées"
Quinze minutes de pause. Assez pour avancer ton autre dossier : Astrévane, ses viseurs d'étoiles, son cours de $30$ €. On connaît ses flux. Il manque le taux. Trois sociétés du même métier vont le donner.
--- etape but="Calorbe, sans sa dette" ---
$\dfrac{D}{E} = \dfrac{160}{800} = 0{,}2$.

$\beta_A = \dfrac{1{,}14}{1{,}2} = 0{,}95$.
--- etape but="Vexaline, sans sa dette" ---
$\dfrac{D}{E} = \dfrac{450}{900} = 0{,}5$.

$\beta_A = \dfrac{1{,}50}{1{,}5} = 1{,}00$.
--- etape but="La médiane, avec la dette d'Astrévane" ---
$0{,}95$ ; $1{,}00$ ; $1{,}05$ : médiane $1{,}00$.

Dette d'Astrévane : $\dfrac{150}{750} = 0{,}2$.

$\beta_E = 1{,}00 \times 1{,}2 = 1{,}2$.
--- etape but="Le rendement exigé" ---
$k_e = 3 + 1{,}2 \times 5 = 9\ \%$.
:::

:::carte ref=K26 kp=FIN-201.C3:cmpc titre="À toi : le taux d'Astrévane"
Le dossier donne deux valeurs pour les mêmes actions. Tu sais maintenant laquelle peser.
--- apres ---
Avec le bilan, on trouve $7\ \%$. Un point d'écart : tu verras au chapitre suivant ce qu'il coûte. Une réserve, tout de même : on pèse avec un cours que l'on va justement contester. Ici, repeser les actions plus bas ne changerait pas le résultat.
:::

:::piege ref=K27 kp=FIN-201.C3:cmpc confiance=oui titre="« C'est mécanique »"
Message de ta cheffe, pendant la pause : « La dette coûte $3\ \%$ après impôt, les actions $9$. Qu'Astrévane s'endette, et son CMPC fond : $7\ \%$. C'est mécanique. » Refais son calcul, sans rien oublier.
--- apres ---
La dette ajoutée coûte peu, mais elle rend les actions plus chères, et l'un compense l'autre. C'est exact dans ce modèle simplifié ; en vrai, l'impôt évité et la peur de la faillite font bouger un peu le total. Réflexe : **la dette change, donc $k_e$ se recalcule**.
:::

:::predire ref=K28 kp=FIN-201.C3:cmpc titre="Un million et demi a disparu"
En calculant les flux, tu as taxé Astrévane comme si elle ne payait aucun intérêt. En vrai, elle en paie $6$ M€, qui lui évitent $1{,}5$ M€ d'impôt par an. Ta cheffe veut savoir où ils sont passés.
--- apres ---
Rien n'a disparu : l'impôt évité se cache dans le $3\ \%$ de la dette. Vérifie-le jusqu'au dernier million.
:::

:::estompe ref=K29 kp=FIN-201.C3:cmpc montrer=1 parties=b,c titre="Deux chemins, le même million"
Une société miniature, sur un an, avec les proportions d'Astrévane. **Premier chemin** : le flux de l'entreprise, au CMPC. **Second chemin** : le flux des seuls actionnaires, à leur taux. Cherche ce qui reste aux actionnaires une fois la banque remboursée.
--- etape but="Premier chemin" ---
$\dfrac{648}{1{,}08} = 600$ M€ d'entreprise. Moins $100$ de dette : $500$ pour les actions.
--- etape but="Second chemin" ---
Impôt évité : $4 \times 0{,}25 = 1$. Banque : $104$. Reste $648 + 1 - 104 = 545$, et $\dfrac{545}{1{,}09} = 500$ : le même prix.
--- etape but="Si l'on compte deux fois" ---
$\dfrac{649}{1{,}08} - 600 \approx 0{,}9$ M€ inventé. L'impôt évité est dans le **taux** ou dans le **flux**, jamais dans les deux.
:::

## Un taux par métier {#S6}

:::classer ref=K30 kp=FIN-201.C3:risque-projet titre="Neuf est plus grand que huit"
Il ne reste que Balthazar. « Le CMPC du groupe est de $8\ \%$, vous l'avez calculé vous-même. Mon parc rapporte $9$. Affaire classée. » Il sort trois autres dossiers et applique la même règle. Passe derrière lui.
--- apres ---
Deux erreurs sur quatre, et elles se ressemblent : le taux moyen est trop doux avec les parcs, trop dur avec les piscines.
:::

:::carte ref=K31 kp=FIN-201.C3:risque-projet lire=prop-risque-projet figure=quatre-projets titre="Le taux du projet, pas celui de la maison"
Un projet s'actualise au taux de **son** risque, même dans un grand groupe. Le CMPC de la maison ne convient qu'aux projets qui lui ressemblent : même métier, même financement. Sinon, on part du bêta d'actif de sociétés cotées du même métier. À force d'accepter les parcs, un groupe devient plus risqué sans l'avoir décidé.
:::

:::piege ref=K32 kp=FIN-201.C3:risque-projet confiance=oui titre="Qui peut payer le plus cher ?"
Dernière cartouche de Balthazar : « Si nous n'achetons pas ce parc, une société de piscines s'en chargera. Son capital coûte $7\ \%$. Elle peut payer bien plus cher que nous. »
--- apres ---
Un parc ne devient pas une piscine parce qu'une société de piscines l'achète. Balthazar regarde autour de lui : plus une seule main en l'air, sauf la sienne. « Bien. On revote. »
:::

:::travail duree=15 titre="Quatre-vingt-dix secondes debout"
Avant le vote, Balthazar te laisse la parole. Enregistre-toi, sans lire. Explique pourquoi un parc à $9\ \%$ se refuse, et pourquoi une piscine à $7{,}5\ \%$ s'accepte. Suppose que personne, dans la salle, n'a fait de finance.
--- grille ---
- L'enregistrement dure entre 60 et 100 secondes.
- Je donne les deux taux exigés, et je dis d'où ils viennent.
- J'explique pourquoi les $4\ \%$ de la banque ne répondent pas à la question.
- Je donne le prix auquel j'accepterais le parc.
- Les mots « bêta » et « CMPC » sont absents, ou expliqués en une phrase.
:::

## Comme en entretien {#S7}

:::carte ref=K33 kp=FIN-201.C3:beta-actif titre="« Elle n'est pas en bourse »"
Le parc attendra un meilleur prix ; la piscine est votée. Ton compte rendu circule, et un recruteur t'appelle. « Une société non cotée. Quel rendement ses actionnaires exigent-ils ? » Il te donne une seule société cotée du même métier.
:::

:::carte ref=K34 kp=FIN-201.C3:risque-projet titre="Le métier caché"
« Aucune chaîne de discothèques n'est cotée. Comment trouvez-vous leur taux ? » Il existe pourtant un groupe qui en possède, avec autre chose à côté. Deux inconnues, deux relevés : tu as assez pour conclure.
:::

:::carte ref=K35 kp=FIN-201.C3:cmpc titre="« Prouvez-moi que c'est pareil »"
« Vous actualisez tantôt au CMPC, tantôt au coût des fonds propres. Je n'y crois pas. » Il t'offre une société, une seule année, et une feuille blanche.
:::

:::piege ref=K36 kp=FIN-201.C3:medaf confiance=oui titre="Un modèle à signer"
Dernière question, posée debout, la main sur la porte. « Le modèle de votre collègue est prêt. Il ne manque que votre signature. »
--- apres ---
Tu sais maintenant fabriquer un taux et le défendre. Il reste à s'en servir : au chapitre suivant, les flux d'Astrévane rencontrent leur CMPC, et une action reçoit enfin un prix.
:::
