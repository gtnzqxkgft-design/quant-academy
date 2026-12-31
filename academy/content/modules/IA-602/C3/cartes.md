## Dix essais à dépenser {#S1}

:::mission ref=K01 kp=IA-602.C3:voir retour=S3 titre="Dix essais à dépenser"
La machine est réservée pour cette nuit. Ta méthode est prête, l'ancienne aussi.
--- apres ---
**Une expérience se juge avant d'être lancée.** Le bruit, le gain espéré et le nombre d'essais disent déjà si elle peut répondre. Si elle ne le peut pas, on change le plan, pas la conclusion.
:::

:::predire ref=K02 kp=IA-602.C3:plan titre="Vingt façons de gagner"
Le tableau a vingt lignes. Une méthode inutile y est comparée à l'ancienne.
--- apres ---
**Plus on regarde de critères, plus le hasard a de chances.** Le remède tient en une ligne, écrite avant les essais : quel critère décidera.
:::

## Voir un effet qui existe {#S2}

:::predire ref=K04 kp=IA-602.C3:voir titre="Cent équipes qui ont raison"
Leur gain est réel. Leur test, lui, est ordinaire.
--- apres ---
Ces 75 % ont un nom : la **puissance**, la chance de voir un effet qui existe. Le chiffre vient d'une étude de Dallas Card et ses collègues, publiée en 2020.
:::

:::exemple ref=K03/3 kp=IA-602.C3:voir pourquoi_apres=1 titre="Cinq duels, tous gagnés"
B gagne vraiment 8 duels sur 10. Tu exiges cinq victoires sur cinq.
--- etape but="Sans effet" ---
$0{,}5^5 \approx 0{,}03$. La fausse alerte est rare.
--- etape but="Avec le vrai effet" ---
$0{,}8^5 \approx 0{,}33$. B est bien meilleure, et tu la manques deux fois sur trois. Un seuil sévère protège d'une erreur et aggrave l'autre.
:::

:::classer ref=K07 kp=IA-602.C3:voir titre="Deux façons de se tromper"
Trois équipes sortent de la salle des machines.
:::

:::carte ref=K06 kp=IA-602.C3:voir lire=def-puissance titre="Un seuil moins sévère"
Exiger moins de victoires, sur plus de duels.
:::

:::carte ref=K05 kp=IA-602.C3:voir titre="« Aucune différence »"
La phrase est déjà dans le brouillon de l'article.
:::

:::piege ref=K08 kp=IA-602.C3:voir confiance=oui titre="« 95 % sont réels »"
La phrase est en gras, dans un guide.
--- apres ---
Cent idées, dont dix bonnes, et une puissance de 50 %. **Cinq vrais gains annoncés, contre 4,5 fausses alertes en moyenne.** Presque une annonce sur deux est fausse.
:::

:::recap refs=P1,K03/1 kp=IA-602.C3:voir titre="La puissance"
:::

## Combien d'essais {#S3}

:::predire ref=K09 kp=IA-602.C3:essais titre="Un gain deux fois plus petit"
Tu avais été optimiste. Le budget, lui, était déjà calculé.
--- apres ---
**Le nombre d'essais suit le carré.** Un gain dix fois plus petit demande cent fois plus d'essais. Voilà pourquoi on fixe d'abord le plus petit gain qui serait utile.
:::

:::exemple ref=K10/3 kp=IA-602.C3:essais pourquoi_apres=1 titre="La règle de 16"
Écart type 1 point. Gain cherché 0,8 point.
--- etape but="Le rapport" ---
$1 / 0{,}8 = 1{,}25$. Le bruit dépasse un peu le gain.
--- etape but="Le carré, puis 16" ---
$16 \times 1{,}25^2 = 25$ essais par méthode, donc 50 en tout.
:::

:::estompe ref=K12 kp=IA-602.C3:essais montrer=0 titre="D'où vient le 16"
**L'idée** : le gain doit dépasser le seuil, avec de la marge.
--- etape but="Le bruit de l'écart" ---
Deux moyennes bougent.
--- etape but="La distance" ---
Du zéro au seuil, puis du seuil au gain.
--- etape but="Le nombre d'essais" ---
On isole n.
:::

:::carte ref=K11 kp=IA-602.C3:essais lire=prop-seize titre="La puissance, en code"
La règle vise 80 %. Que donne un autre nombre d'essais ?
:::

:::carte ref=K13 kp=IA-602.C3:essais titre="Une facture, de tête"
Le directeur attend un ordre de grandeur, dans l'ascenseur.
:::

:::manipuler modele=fonction famille=affine ref=K19 kp=IA-602.C3:essais titre="Ce que le budget permet" m=2.5 p=12 x=10 x_min=0 x_max=80 x_pas=1 y_min=0 y_max=220 nom_x="essais" nom_y="heures" niveau=132 sans=formule,racines masquer=antecedent
Ajoute des essais. Où finit le budget ?
--- apres ---
**Le budget fixe le plus petit gain visible.** Avec 24 essais par méthode et un écart type de 1 : gain² = 16/24, soit environ 0,8 point. En dessous, le plan voit mal.
:::

:::carte ref=K15 kp=IA-602.C3:essais titre="Un seul essai suffirait ?"
Le calcul est juste. Le plan, à toi de voir.
:::

:::piege ref=K14 kp=IA-602.C3:essais confiance=oui titre="« J'ai mille mesures »"
Le tableau est immense.
--- apres ---
Écart type entre graines : 2 points. **Avec 5 graines, ce bruit laisse à la moyenne une variance de $4/5 = 0{,}8$.** Un million de questions par graine n'y changerait rien.
:::

:::recap refs=P2,K10/1 kp=IA-602.C3:essais titre="Le nombre d'essais"
:::

## L'analyse avant les données {#S4}

:::carte ref=K17 kp=IA-602.C3:plan titre="Quatre mesures, une décision"
Tout sera enregistré, de toute façon.
:::

:::exemple ref=K16/3 kp=IA-602.C3:plan pourquoi_apres=1 titre="Dix critères, aucun effet"
Dix critères indépendants, à 5 % chacun.
--- etape but="Tous calmes" ---
$0{,}95^{10} \approx 0{,}60$.
--- etape but="Au moins une alerte" ---
$1 - 0{,}60 \approx 0{,}40$. Quatre fois sur dix, une méthode inutile a quelque chose à montrer.
:::

:::carte ref=K21 kp=IA-602.C3:plan titre="Payer pour regarder"
Un seuil plus sévère peut compenser vingt regards.
:::

:::carte ref=K20 kp=IA-602.C3:plan lire=def-plan titre="Le plan, dans l'ordre"
Range d'abord les gestes. Ensuite, sur une feuille, rédige le plan de ta propre expérience. La leçon donne un cas à traiter, un plan complet et une grille pour corriger le tien.
:::

:::estompe ref=K18 kp=IA-602.C3:plan montrer=0 titre="De 17 sur 30 à 2 sur 25"
**L'idée** : mesurer la baisse, puis se demander ce qu'elle prouve.
--- etape but="La baisse" ---
Deux parts à comparer.
--- etape but="La cause" ---
Qu'a-t-on observé, exactement ?
:::

:::recap refs=P3,K16/1 kp=IA-602.C3:plan titre="Les critères"
:::

## Savoir quand s'arrêter {#S5}

:::classer ref=K22 kp=IA-602.C3:arret titre="Continuer ou non"
Trois soirs différents, le même plan au mur.
:::

:::estompe ref=K24 kp=IA-602.C3:arret montrer=0 titre="Regarder en route"
**L'idée** : compter les suites, sans rien estimer.
--- etape but="Un seul regard" ---
L'avance finale.
--- etape but="Celles qui redescendent" ---
Elles montent, puis tout s'efface.
--- etape but="Tous les regards" ---
On réunit les deux groupes.
:::

:::carte ref=K25 kp=IA-602.C3:arret lire=prop-miroir titre="Compter sans lister"
Seize suites, cela va encore. Un million, non.
:::

:::exemple ref=K23/3 kp=IA-602.C3:arret pourquoi_apres=1 titre="Plus aucun espoir"
50 duels prévus, 32 victoires demandées. Après 40 duels, B en a 21.
--- etape but="Le meilleur cas" ---
Il reste 10 duels : $21 + 10 = 31$.
--- etape but="La décision" ---
31 est sous 32. S'arrêter ici ne fabrique aucun succès : la fausse alerte n'augmente pas.
:::

:::piege ref=K26 kp=IA-602.C3:arret confiance=oui titre="« Jusqu'à ce que ce soit net »"
Il est tard. La courbe est presque du bon côté.
--- apres ---
100 duels sans effet, seuil à 20 victoires d'avance. **Un regard à la fin : environ 2,8 % d'alertes. Un regard après chaque duel : environ 4,6 %.**
:::

:::recap refs=P4,K23/1 kp=IA-602.C3:arret titre="L'arrêt"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-602.C3:voir titre="« Pour moi qui paie ? »"
Elle signe les factures de calcul. Elle n'est pas statisticienne.
--- apres ---
Ajoute la conséquence : **« À 30 %, si le gain espéré existe, nous le manquerons sept fois sur dix. »** Garde le « si » : la puissance ne dit pas que le gain existe.
:::

:::predire ref=K28 kp=IA-602.C3:essais titre="« Le budget est fixé »"
Il a posé ton plan sur la table, ouvert à la page du calcul.
--- apres ---
Dis aussi quand tu renonces : **« Si le plus petit gain visible dépasse ce que j'espère, je ne lance pas. »** C'est une décision, pas un échec.
:::

:::carte ref=K29 kp=IA-602.C3:plan titre="« Vous êtes honnête ? »"
La question est posée avec le sourire.
:::

:::carte ref=K30 kp=IA-602.C3:arret titre="« Pourquoi 25 ? »"
Un membre du jury a compté les points sur ta figure.
:::

:::recap refs=K10/2,K16/2 kp=IA-602.C3:essais titre="Avant de partir"
:::
