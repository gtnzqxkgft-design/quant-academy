## Une dette qui bouge {#S1}

:::mission ref=K01 kp=FIN-205.C3:transformer retour=S5 titre="Le conseil signe vendredi"
Tu assistes la trésorière de Givrance. Elle pose deux feuilles devant toi : l'avis du prêteur, et le projet de contrat d'une autre banque. Réponds au jugé, indique ta confiance : la même question t'attend à la fin.
--- apres ---
La référence est montée, la facture n'a pas suivi : $4$ %, comme si de rien n'était. À $1$ %, elle aurait encore payé $4$ %. Tu sais maintenant défendre les deux phrases devant le conseil.
:::

:::predire ref=K02 kp=FIN-205.C3:jambes titre="La ligne qui bouge toute seule"
Givrance garde des surgelés. Camions, électricité, salaires : tout est prévu au budget. Une seule ligne ne l'est pas. Cherche jusqu'où elle peut monter avant de tout manger.
--- apres ---
Au-delà de $4$ %, l'entreprise travaille pour son prêteur. Elle n'a pourtant pas emprunté un euro de plus. D'où sort ce taux que personne, chez elle, n'a choisi ?
:::

:::carte ref=K03 kp=FIN-205.C3:jambes lire=def-variable titre="Un taux public, une marge privée"
Un **taux variable** suit une **référence** publique, relevée à dates fixes. L'**Euribor** en est une, publiée pour cinq durées, d'une semaine à douze mois. L'**€STR** (*euro short-term rate*) en est une autre, au jour le jour. Le prêteur ajoute sa **marge**, qui ne bouge pas.
:::

:::predire ref=K04 kp=FIN-205.C3:jambes titre="« Le prêt est signé »"
Le prêteur refuse d'y toucher. Une seconde banque propose alors un contrat **à côté** du prêt. La trésorière te tend un stylo : que faut-il écrire dedans ?
--- apres ---
Recevoir exactement ce qui te fait mal : toute l'idée est là. Il y a maintenant deux contrats et trois signataires. Avant de signer, suis l'argent.
:::

:::classer ref=K05 kp=FIN-205.C3:jambes titre="Cinq sommes, trois guichets"
« Article 3. La Banque verse la Référence. Le Client verse le Taux fixe. » À côté de ce projet, le vieux prêt. Range chaque somme au bon guichet.
--- apres ---
Quatre sommes voyagent. La cinquième, la plus grosse, reste sur le papier : elle sert seulement à calculer. Il lui faut un nom.
:::

:::carte ref=K06 kp=FIN-205.C3:jambes lire=def-swap figure=deux-contrats titre="Le contrat a un nom"
Un **swap de taux** (*interest rate swap*) échange deux séries d'intérêts, les **jambes** (*legs*), calculées sur un même **montant notionnel** (*notional*), qui n'est pas versé. Les rôles se nomment d'après le taux fixe : **payeur du fixe** (*payer*), **receveur du fixe** (*receiver*). Givrance est payeur.
:::

:::piege ref=K07 kp=FIN-205.C3:jambes confiance=oui titre="L'enveloppe du prêteur"
Le directeur entre dans le bureau, une enveloppe à la main. « Des intérêts variables ? Je croyais que c'était réglé. »
--- apres ---
Deux contrats, deux vies. Si l'un s'arrête, l'autre continue. Retiens cette phrase : elle reviendra, et elle coûtera cher à Givrance.
:::

:::recap refs=P1,K03 kp=FIN-205.C3:jambes titre="Sans regarder"
:::

## Deux jambes, un seul virement {#S2}

:::predire ref=K08 kp=FIN-205.C3:flux-net titre="Qui sort son portefeuille ?"
« Article 5. Seule la différence est versée. » Pour montrer que c'est simple, la banque sort le relevé d'un autre client. Trouve le montant, et surtout le sens.
--- apres ---
Un seul virement, au lieu de $93\,000$ € dans un sens et $72\,000$ € dans l'autre. Ce client a payé : la hausse qu'il craignait n'est pas venue. Et si elle vient ?
:::

:::carte ref=K09 kp=FIN-205.C3:flux-net lire=def-flux figure=regles titre="La différence, et rien d'autre"
$N$ : notionnel. $f$ : taux fixe. $v$ : référence. $\tau$ (tau) : durée de la période en années, $0{,}5$ pour un semestre. Le payeur du fixe reçoit $N \times (v - f) \times \tau$ ; si c'est négatif, il paie. Le receveur a le signe contraire.
:::

:::exemple ref=K10 kp=FIN-205.C3:flux-net pourquoi_apres=3 titre="Six mois plus tard"
Exemple fictif. Même client, même contrat : $6$ M€, $3{,}1$ % fixe, règlement tous les six mois. Cette fois, la référence a été relevée à $3{,}6$ %.
--- etape but="Ce qu'il doit : la jambe fixe" ---
$6\,000\,000 \times 3{,}1\ \% \times 0{,}5 = 93\,000$ €. Le même montant qu'au premier semestre.
--- etape but="Ce qu'on lui doit : la jambe variable" ---
$6\,000\,000 \times 3{,}6\ \% \times 0{,}5 = 108\,000$ €.
--- etape but="Le virement" ---
$108\,000 - 93\,000 = 15\,000$ €. Il reçoit.
:::

:::estompe ref=K11 kp=FIN-205.C3:flux-net montrer=1 parties=b,c titre="Troisième relevé"
La référence grimpe encore. La jambe fixe est déjà calculée. À toi de finir, puis de faire le bilan depuis la signature.
--- etape but="La jambe fixe" ---
$6\,000\,000 \times 3{,}1\ \% \times 0{,}5 = 93\,000$ €.
--- etape but="Le virement du semestre" ---
$117\,000 - 93\,000 = 24\,000$ € reçus.
--- etape but="Le bilan des trois semestres" ---
$-21\,000 + 15\,000 + 24\,000 = 18\,000$ €. Ce bilan ne dit pas si signer était une bonne idée : il ne montre que la moitié de l'histoire.
:::

:::predire ref=K12 kp=FIN-205.C3:flux-net titre="Janvier, mars ou juin ?"
Ce client a une manie : il veut inscrire chaque virement dans son budget six mois à l'avance. L'article 6 le lui promet. Mais un taux variable, cela bouge tous les jours.
--- apres ---
Relevé au début, payé à la fin. Le bond de mars n'est pas perdu : si le taux reste haut, il entrera au relevé suivant, et comptera pour le second semestre.
:::

:::carte ref=K13 kp=FIN-205.C3:flux-net lire=def-releve figure=calendrier titre="Deux dates pour un virement"
Avec l'Euribor, l'usage est de **relever** la référence (*fixing*) au début de la période, et de payer à la fin. Avec un taux au jour le jour, comme l'€STR, on cumule les taux de chaque jour : le montant n'est connu qu'à la fin. Le contrat précise la règle.
:::

:::piege ref=K14 kp=FIN-205.C3:flux-net confiance=oui titre="Le relevé du stagiaire"
Trois lignes propres, prêtes à partir chez un client. La banque te demande un dernier regard. Une ligne coûterait cher à quelqu'un.
--- apres ---
Un taux est annuel, un règlement l'est rarement. Avant de poser un montant, une question : combien de mois ?
:::

:::recap refs=K09,P2 kp=FIN-205.C3:flux-net titre="Sans regarder"
:::

## Changer sa dette sans la rembourser {#S3}

:::predire ref=K15 kp=FIN-205.C3:transformer titre="Deux avenirs opposés"
Retour chez Givrance. Le directeur ne veut plus de schéma : « Combien vais-je payer ? » Personne ne connaît la référence de l'an prochain. Alors essaie deux avenirs, l'un doux, l'autre brutal.
--- apres ---
Deux avenirs, une seule facture. Sa dette variable se comporte comme une dette fixe, et le prêteur n'a pas bougé le petit doigt. Est-ce un hasard, avec ces deux nombres ?
:::

:::carte ref=K16 kp=FIN-205.C3:transformer lire=prop-transformer figure=annulation titre="Elle entre, elle sort"
Une dette coûte $v + s$ : référence plus marge. Un swap de même montant, aux mêmes dates et sur la même référence, coûte $f - v$ au payeur du fixe. Total : $f + s$. La référence s'annule. En sens inverse, une dette fixe devient variable.
:::

:::python kp=FIN-205.C3:transformer titre="Le taux où le swap ne coûte rien"
```python
# 10 M€ ; taux en dixièmes de %
# un dixième = 10 000 € par an
s, f = 12, 28    # marge, fixe
for v in [20, 28, 40]:
    sans = 10_000 * (v + s)
    avec = 10_000 * (f + s)
    print(avec - sans)
```
```sortie
80000
0
-120000
```
--- apres ---
À $2$ %, le swap coûte $80\,000$ €. À $4$ %, il en économise $120\,000$. La bascule est à $2{,}8$ %, le taux fixe seul : la marge est payée dans les deux cas, elle ne joue aucun rôle.
:::

:::estompe ref=K17 kp=FIN-205.C3:transformer montrer=1 parties=b,c titre="La preuve, en trois lettres"
Cinq essais ne prouvent rien pour le sixième. Avec des lettres, une ligne suffit pour toutes les références à la fois.
--- etape but="Ce que coûte le prêt" ---
$v + s$ : la référence, plus la marge.
--- etape but="Ce que coûte le swap" ---
$f - v$ : elle paie le fixe, elle reçoit la référence.
--- etape but="Les deux ensemble" ---
$(v + s) + (f - v) = f + s$. La lettre $v$ a disparu : le résultat vaut aussi pour une référence que personne n'a encore vue.
:::

:::piege ref=K18 kp=FIN-205.C3:transformer confiance=oui titre="« Trois taux, on additionne »"
Première réunion du conseil. Un administrateur a griffonné un calcul sur son bloc, et il est furieux.
--- apres ---
Un swap n'ajoute pas un taux, il en remplace un. Aujourd'hui, l'échange coûte $0{,}3$ point, soit $30\,000$ € sur l'année. C'est de ce nombre que le conseil doit parler, pas de $6{,}5$ %.
:::

:::manipuler ref=K19 kp=FIN-205.C3:transformer modele=fonction famille=affine m=100 m_min=-50 m_max=100 m_pas=10 p=400 x=0 x_min=-2 x_max=3 x_pas=0.5 y_min=100 y_max=750 nom_x="variable moins 2,8 %" nom_y="coût annuel" unite_x=pt unite_y=k€ sans=racines,formule compare=affine compare_m=100 compare_p=400 nom_a="dette + swap" nom_b="dette seule" titre="Régler la pente"
La pente $m$ est ce que coûte un point de hausse, en milliers d'euros : $100$ sans swap. Chaque million de swap en retire $10$. Règle $m$ pour qu'un point ne coûte que $30\,000$ €, puis compte les millions.
--- apres ---
Mets la pente à zéro : plus aucun taux ne compte. Descends encore : le swap est plus gros que la dette, et c'est maintenant une **baisse** qui coûte. Toutes les droites se croisent à $2{,}8$ %.
:::

:::estompe ref=K20 kp=FIN-205.C3:transformer montrer=1 parties=b,c titre="Six millions sur dix"
Le conseil hésite, puis propose un compromis : protéger une partie seulement. Fais les comptes si la référence passe à $4$ %.
--- etape but="La facture du prêteur" ---
$10\,000\,000 \times 5{,}2\ \% = 520\,000$ €.
--- etape but="Ce que rapporte le swap" ---
$6\,000\,000 \times 1{,}2\ \% = 72\,000$ €.
--- etape but="Le total" ---
$520\,000 - 72\,000 = 448\,000$ €. Avec dix millions de swap : $400\,000$ €. Sans swap : $520\,000$ €. Six dixièmes de protection, six dixièmes de l'économie.
:::

:::piege ref=K21 kp=FIN-205.C3:transformer titre="Le sourire du concurrent"
Imagine la suite : le swap est signé, puis les taux s'effondrent. Au salon du froid, le patron d'en face, aussi endetté que toi, sourit. « Nous, on n'a rien signé. »
--- apres ---
Voilà ce qu'un swap peut te coûter : tout l'avantage d'une baisse. Ce n'est pas un accident, c'est l'autre moitié du contrat. On le juge le jour où l'on signe, pas le jour du salon.
:::

:::pont ref=K22 kp=FIN-205.C3:transformer domaine=physique titre="Le casque antibruit"
Un casque antibruit ajoute un son au bruit : le même, retourné. Givrance a fait pareil avec son taux. Règle maintenant le volume.
--- apres ---
Volume trop bas, il reste du bruit : c'est le swap de six millions. Volume trop fort, le casque devient lui-même le bruit. Givrance va l'apprendre dans la section suivante.
:::

:::recap refs=K16,P3 kp=FIN-205.C3:transformer titre="Sans regarder"
:::

## Gratuit à l'entrée, pas à la sortie {#S4}

:::predire ref=K23 kp=FIN-205.C3:valeur-swap titre="Un coup de fil trop aimable"
Givrance a signé pour dix millions. Un an passe, les taux ont grimpé. La banque rappelle : « Ce vieux contrat vous encombre ? Nous pouvons l'arrêter. » Avant de dire oui, cherche ce qu'il vaut.
--- apres ---
$70\,000$ € par an, pour chaque année qui reste. Le jour de la signature, ce papier ne valait rien. Voilà pourquoi la banque est si aimable.
:::

:::carte ref=K24 kp=FIN-205.C3:valeur-swap lire=def-valeur titre="Zéro le premier jour"
À la signature, le taux fixe est choisi pour que le swap vaille zéro, à la marge de la banque près. Ensuite, le marché bouge et le contrat reste. Sa **valeur de marché** (*mark-to-market*) : ce que tu recevrais, ou paierais, pour en sortir aujourd'hui.
:::

:::exemple ref=K25 kp=FIN-205.C3:valeur-swap pourquoi_apres=3 titre="Chiffrer sans deviner l'avenir"
Exemple fictif. Givrance paie $2{,}8$ % fixe sur $10$ M€. Il reste trois paiements annuels, le premier dans un an. Elle signe un swap neuf **en sens inverse**, à $3{,}5$ %.
--- etape but="Le vieux swap" ---
Elle paie $2{,}8$ %, elle reçoit la référence.
--- etape but="Le swap inverse" ---
Elle reçoit $3{,}5$ %, elle paie la référence.
--- etape but="Les deux ensemble" ---
$3{,}5 - 2{,}8 = 0{,}7$ % : $70\,000$ € par an, trois fois.
--- etape but="Aujourd'hui, en actualisant à 3,5 %" ---
$\frac{1}{1{,}035} + \frac{1}{1{,}035^2} + \frac{1}{1{,}035^3} \approx 2{,}8016$, et $70\,000 \times 2{,}8016 \approx 196\,000$ €. La banque ne parlait pas de cette somme.
:::

:::estompe ref=K26 kp=FIN-205.C3:valeur-swap montrer=1 parties=b,c titre="L'autre avenir"
Rejoue la scène avec des taux en baisse. Même vieux contrat, même méthode, et cette fois c'est Givrance qui voudrait sortir.
--- etape but="L'écart avec le marché" ---
$2{,}0 - 2{,}8 = -0{,}8$ %.
--- etape but="Par an" ---
$10\,000\,000 \times (-0{,}8\ \%) = -80\,000$ €.
--- etape but="Aujourd'hui" ---
$-80\,000 \times 2{,}8839 \approx -231\,000$ €. Entrer ne coûtait rien. Sortir coûte presque un quart de million.
:::

:::piege ref=K27 kp=FIN-205.C3:limites-swap confiance=oui titre="Une bonne nouvelle"
Un entrepôt est vendu, la dette fond de $10$ à $6$ M€. Le directeur sert un verre à tout le monde. Personne n'a relu le swap.
--- apres ---
Souviens-toi : deux contrats, deux vies. Sur six millions, il protège. Sur les quatre autres, il parie contre une baisse. Personne n'a rien signé de nouveau : c'est la dette qui a rétréci.
:::

:::carte ref=K28 kp=FIN-205.C3:limites-swap lire=def-limites figure=escalier titre="L'escalier et le plafond"
La protection est exacte si le prêt et le swap ont le même montant, les mêmes dates, la même référence et les mêmes clauses. Une dette remboursée chaque année descend comme un escalier. Le notionnel doit descendre avec elle : c'est un **swap amortissable** (*amortising swap*).
:::

:::carte ref=K29 kp=FIN-205.C3:limites-swap titre="Qui a peur de la hausse ?"
Cinq sociétés, cinq dossiers. Aucun ne porte l'étiquette « danger ». Le montant du swap ne suffit pas, celui de la dette non plus : regarde les deux.
--- apres ---
Dette variable moins swap : un seul nombre dit qui tremble, et dans quel sens. Le dernier dossier tremble aussi, mais devant une baisse.
:::

:::travail duree=15 titre="Soixante secondes devant le conseil"
Retour au premier vendredi : rien n'est signé, et la trésorière te laisse la parole. Écris, puis dis à voix haute, en une minute : faut-il signer ce swap de $10$ M€ à $2{,}8$ % ? Enregistre-toi sur ton téléphone et réécoute.
--- grille ---
- J'ai donné la facture annuelle avec le swap, en euros.
- J'ai dit ce que l'on perd si la référence tombe à $1$ %.
- J'ai dit ce que coûterait une sortie avant la fin.
- J'ai posé une condition sur le calendrier de remboursement de la dette.
- J'ai tenu en une minute, sans lire.
--- apres ---
Garde l'enregistrement. Une recommandation qui dit aussi ce qu'elle coûte est plus facile à croire.
:::

:::recap refs=P4,P5,K13 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K30 kp=FIN-205.C3:transformer titre="À toi : dans l'autre sens"
Le recruteur retourne l'histoire : la dette est fixe, et l'entreprise veut l'inverse de Givrance. Dessine les flèches avant de répondre.
:::

:::carte ref=K31 kp=FIN-205.C3:transformer titre="À toi : A est meilleure partout"
A emprunte moins cher que B, à taux fixe comme à taux variable. À première vue, B n'a rien à lui offrir. Compte quand même.
:::

:::carte ref=K32 kp=FIN-205.C3:valeur-swap titre="À toi : d'où sort le taux fixe ?"
« Vous dites que le swap vaut zéro au départ. Montrez-moi. » Deux taux, deux années, une feuille blanche.
:::

:::piege ref=K33 kp=FIN-205.C3:limites-swap confiance=oui titre="À toi : sous zéro"
Une clause que personne n'avait lue, dans un seul des deux contrats. Tant que les taux étaient positifs, elle dormait.
:::

:::piege ref=K34 kp=FIN-205.C3:limites-swap confiance=oui titre="À toi : la banque ferme"
Le swap protégeait des taux. Le recruteur te demande maintenant qui protège du swap.
:::
