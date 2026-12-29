## Lister ce qui peut arriver {#S1}

:::mission ref=K01 kp=PROB-101.C1:bornes retour=S5 titre="Deux actions montent-elles ensemble ?"
Tout le métier commence par cette question. Choisis une réponse et indique ta confiance : à la fin du chapitre, tu sauras ce qu'on peut affirmer, et ce qui manque pour en dire plus.
--- apres ---
Au plus $60\ \%$ : les deux ne montent jamais plus souvent que A seule. Au moins $30\ \%$, car $60$ et $70$ dépassent $100$ de $30$. La valeur exacte dépend du **lien** entre les deux actions. C'est la donnée manquante, et elle coûte cher à qui l'oublie.
:::

:::predire ref=K02 kp=PROB-101.C1:univers confiance=oui titre="Un 5 et un 6, ou deux 6 ?"
Réponds d'instinct, avant tout calcul.
--- apres ---
Rouge $5$ et bleu $6$, ou rouge $6$ et bleu $5$ : deux façons. Pour deux $6$, une seule. Avant de calculer une chance, il faut choisir ce que l'on compte.
:::

:::carte ref=K03 kp=PROB-101.C1:univers figure=deux-des lire=def-univers titre="Issue, univers, événement"
Une **issue** est un résultat possible. L'**univers** $\Omega$ est la liste de toutes les issues : ici, $36$ couples. Un **événement** est une partie de $\Omega$. En couleur, l'événement « la somme vaut $4$ » : trois issues le réalisent.
:::

:::manipuler modele=loi famille=finie ref=K04 kp=PROB-101.C1:univers titre="Viser haut avec deux dés" confiance=oui valeurs=2,3,4,5,6,7,8,9,10,11,12 probas=1/36,2/36,3/36,4/36,5/36,6/36,5/36,4/36,3/36,2/36,1/36 seuil=7 seuil_min=2 seuil_max=12 seuil_pas=1 nom_x="somme des dés" sans=esperance,ecart_type
Monte le seuil. Les bâtons colorés sont les totaux qui l'atteignent. Le cadre écrit leur part de l'univers, notée $P(X \geq 7)$ quand le seuil vaut $7$ : $X$ est la somme des deux dés.
--- apres ---
Passer de $9$ à $10$ fait tomber les chances de $28\ \%$ à $17\ \%$. Les totaux extrêmes ont peu de façons de se produire : c'est là que se trouvent les événements rares.
:::

:::exemple kp=PROB-101.C1:univers ref=K05 pourquoi_apres=1 titre="Deux notes de crédit, résolu"
Exemple fictif. Une agence peut relever la note d'un emprunteur (+), la maintenir (=) ou l'abaisser (−). Elle examine A et B. Combien d'issues abaissent au moins une note ?
--- etape but="Choisir l'écriture d'une issue" ---
Un couple : la note de A, puis celle de B. Par exemple (+ ; −).
--- etape but="Compter l'univers" ---
Trois cas pour A et, pour chacun, trois cas pour B : $9$ issues.
--- etape but="Lister l'événement" ---
(− ; +), (− ; =), (− ; −), (+ ; −), (= ; −) : $5$ issues sur $9$.
:::

:::estompe ref=K06 kp=PROB-101.C1:univers montrer=1 parties=b,c titre="Trois séances de Bourse, avec de l'aide"
L'univers est écrit. Compte dedans.
--- etape but="Lister l'univers" ---
HHH, HHB, HBH, HBB, BHH, BHB, BBH, BBB.
--- etape but="Exactement deux hausses" ---
On choisit le jour de la baisse : HHB, HBH, BHH, soit $3$ issues.
--- etape but="Au moins deux hausses" ---
On ajoute HHH : $4$ issues.
:::

:::piege ref=K07 kp=PROB-101.C1:univers confiance=oui titre="Deux dés que rien ne distingue"
--- apres ---
Tu as le droit de choisir les $21$ paires comme univers. Mais dès que tu veux compter pour calculer des chances, prends des issues qui se valent : les $36$ couples.
:::

:::recap refs=K03,P1 titre="Sans regarder"
:::

## Et, ou, non {#S2}

:::predire ref=K08 kp=PROB-101.C1:traduire confiance=oui titre="Un contrat à deux conditions"
Un mot de trois lettres change ce que la banque doit payer.
--- apres ---
En mathématiques, en Python et dans un contrat bien rédigé, « ou » accepte les deux à la fois. Pour exclure ce cas, il faut l'écrire.
:::

:::carte ref=K09 kp=PROB-101.C1:traduire figure=ou-et lire=def-operations titre="Trois signes pour trois mots"
- **et** : $A \cap B$, les deux arrivent ;
- **ou** : $A \cup B$, au moins un des deux arrive ;
- **non** : $\overline{A}$, le contraire (ou complémentaire) de $A$, tout ce qui n'est pas dans $A$.
:::

:::exemple kp=PROB-101.C1:traduire ref=K10 pourquoi_apres=2 titre="Le contraire de « au moins un », résolu"
Un prêteur suit trois prêts. Quel est le contraire de « au moins un prêt est en défaut » ?
--- etape but="Compter ce que la phrase accepte" ---
$1$, $2$ ou $3$ défauts.
--- etape but="Prendre tout le reste" ---
Il ne reste qu'un cas : $0$ défaut.
--- etape but="Le dire" ---
« Aucun prêt n'est en défaut », c'est-à-dire « les trois prêts sont payés ». Le contraire d'un « ou » est un « et » de contraires.
:::

:::classer ref=K11 kp=PROB-101.C1:traduire titre="Trouve le contraire"
Cherche la frontière : le cas où la phrase bascule de vraie à fausse.
:::

:::carte ref=K13 kp=PROB-101.C1:traduire lire=def-incompatibles titre="Incompatibles"
Deux événements sont **incompatibles** s'ils ne peuvent pas arriver ensemble : $A \cap B = \varnothing$. Pour le vérifier, cherche une issue qui réalise les deux. Une seule suffit pour dire non.
:::

:::pont ref=K14 kp=PROB-101.C1:traduire domaine=ia titre="Un détecteur a deux façons de se tromper"
Alerte et danger, alerte sans danger, danger sans alerte, ni l'un ni l'autre : tout détecteur, d'un filtre antispam à un signal d'achat, range ses décisions dans ces quatre cases.
--- apres ---
Deux erreurs, deux coûts : la fausse alerte agace un client honnête, l'alerte manquée laisse passer une fraude. Baisser l'une fait souvent monter l'autre.
:::

:::piege ref=K12 kp=PROB-101.C1:traduire confiance=oui titre="A gagne, B gagne"
--- apres ---
Deux contraires sont incompatibles **et** l'un des deux arrive toujours. Un cours aussi a une troisième fin : rester stable.
:::

:::recap refs=K14,P2 titre="Sans regarder"
:::

## Une balance de 0 à 1 {#S3}

:::manipuler modele=frequence famille=de ref=K15 kp=PROB-101.C1:contraire titre="Combien de six ?" confiance=oui favorables=6 graine=22 n=0 n_min=0 n_max=1800 n_pas=20
Lance le dé et suis la fréquence des six. Arrête-toi à $100$, $600$, puis $1\,800$ lancers.
--- apres ---
La fréquence s'agite, puis se resserre autour de $\dfrac{1}{6}$ sans tomber juste. Une **probabilité** est ce nombre vers lequel la fréquence se stabilise à la longue.
:::

:::carte ref=K16 kp=PROB-101.C1:contraire lire=def-probabilite titre="Le total vaut 1"
Chaque issue reçoit une probabilité entre $0$ et $1$, et le total vaut $1$ : il se passe forcément quelque chose. La probabilité $P(A)$ d'un événement est la somme de celles de ses issues.
:::

:::exemple kp=PROB-101.C1:contraire ref=K17 pourquoi_apres=1 titre="Au moins deux défauts, résolu"
Exemple fictif. Sur trois prêts, il n'y a aucun défaut avec une probabilité de $0{,}94$, et exactement un avec $0{,}05$. Quelle est la probabilité d'au moins deux défauts ?
--- etape but="Écrire le total" ---
Aucun, un, au moins deux : ces trois cas couvrent tout. Leur total vaut $1$.
--- etape but="Retirer ce que l'on connaît" ---
$1 - 0{,}94 - 0{,}05 = 0{,}01$.
--- etape but="La règle" ---
Avec un seul événement : $P(\overline{A}) = 1 - P(A)$.
:::

:::estompe ref=K18 kp=PROB-101.C1:contraire montrer=1 parties=b,c titre="Les ordres d'une minute, avec de l'aide"
La case manquante est remplie ; termine, en choisissant le chemin le plus court.
--- etape but="Remplir le total" ---
Trois ordres ou plus : $1 - 0{,}45 - 0{,}30 - 0{,}15 = 0{,}10$.
--- etape but="Au moins un" ---
Contraire d'« aucun » : $1 - 0{,}45 = 0{,}55$.
--- etape but="Au plus deux" ---
Contraire de « trois ou plus » : $1 - 0{,}10 = 0{,}90$.
:::

:::piege ref=K19 kp=PROB-101.C1:contraire confiance=oui titre="Deux probabilités qui font 1"
--- apres ---
Les probabilités ne disent pas **quand** les événements arrivent. Deux nombres ne suffisent jamais à connaître le lien entre deux événements : garde cette idée pour la mission.
:::

:::carte ref=K20 kp=PROB-101.C1:cote lire=prop-cote titre="Une cote est une probabilité déguisée"
Cote $2{,}00$ : $1$ € misé rend $2$ € si tu gagnes, mise comprise. Le pari est juste si tu gagnes une fois sur deux. En général, la **probabilité implicite** est $\dfrac{1}{\text{cote}}$. Plus la cote est haute, plus l'événement est jugé rare.
:::

:::pont ref=K21 kp=PROB-101.C1:cote domaine=finance titre="D'où vient l'argent du site ?"
A ou B gagne forcément. Si les cotes étaient justes, les probabilités implicites feraient exactement $100\ \%$. Vérifie.
--- apres ---
Le site vend chaque euro garanti $1{,}056$ €. Un teneur de marché (*market maker*) vit du même écart : il achète un peu au-dessous du juste prix et vend un peu au-dessus.
:::

:::pont ref=K22 kp=PROB-101.C1:contraire domaine=finance titre="SPY en 2025 : 143 hausses, 107 baisses"
Donnée réelle : sur $250$ séances, $143$ ont fini en hausse. Une fréquence, pas encore une probabilité.
--- apres ---
$57{,}2\ \%$ de hausses, $42{,}8\ \%$ de baisses, observées. Un quant se demande toujours si $250$ observations suffisent, et si l'année suivante ressemblera à celle-ci.
:::

:::recap refs=K20,P3 titre="Sans regarder"
:::

## Ne pas compter deux fois {#S4}

:::python kp=PROB-101.C1:reunion titre="Prédis la sortie : 4 ou 6"
```python
n = 0
for k in range(1, 61):
    if k%4 == 0 or k%6 == 0:
        n = n + 1
print(n)
```
```sortie
20
```
--- apres ---
De $1$ à $60$ : $15$ multiples de $4$ et $10$ multiples de $6$. $15 + 10 = 25$, mais Python en compte $20$. Les cinq multiples de $12$ sont dans les deux listes, et `or` ne les compte qu'une fois.
:::

:::estompe ref=K23 kp=PROB-101.C1:reunion montrer=1 titre="Pourquoi on retire quelque chose"
**Idée** : découper la réunion en trois morceaux qui ne se touchent pas, et regarder qui est compté deux fois. À toi de mener la démonstration.
--- etape but="Nommer les morceaux" ---
$x$ : $A$ seul. $y$ : $A$ et $B$ ensemble. $z$ : $B$ seul. Donc $P(A \cup B) = x + y + z$.
--- etape but="Écrire P(A) et P(B)" ---
$P(A) = x + y$ et $P(B) = y + z$.
--- etape but="Additionner" ---
$P(A) + P(B) = x + 2y + z$ : le morceau commun compte double.
--- etape but="Corriger" ---
On retire $y$ une fois : $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.
:::

:::carte ref=K24 kp=PROB-101.C1:reunion lire=prop-reunion titre="La formule de la réunion"
$P(A \cup B) = P(A) + P(B) - P(A \cap B)$.

Si $A$ et $B$ sont incompatibles, il n'y a rien à retirer. Dès que tu lis « au moins un des deux », pense à cette formule.
:::

:::exemple kp=PROB-101.C1:reunion ref=K25 pourquoi_apres=2 titre="Un tableau pour tout ranger, résolu"
Exemple fictif. Sur $150$ sociétés, $84$ versent un dividende, $60$ rachètent leurs actions, $36$ font les deux. Combien ne font ni l'un ni l'autre ?
--- etape but="Placer les données" ---
Les deux à la fois : $36$. Le total : $150$.
--- etape but="Compléter les cases" ---
Dividende sans rachat : $84 - 36 = 48$. Rachat sans dividende : $60 - 36 = 24$.
--- etape but="Conclure" ---
Au moins l'un : $48 + 36 + 24 = 108$, comme $84 + 60 - 36$. Ni l'un ni l'autre : $150 - 108 = 42$, soit $28\ \%$.
:::

:::estompe ref=K26 kp=PROB-101.C1:reunion montrer=1 parties=b,c titre="Une promotion de master, avec de l'aide"
La première case est remplie ; continue.
--- etape but="Programmer sans stage" ---
$75 - 30 = 45$.
--- etape but="Au moins l'un des deux" ---
$75 + 48 - 30 = 93$.
--- etape but="Ni l'un ni l'autre" ---
$120 - 93 = 27$, et $\dfrac{27}{120} = 0{,}225$.
:::

:::piege ref=K27 kp=PROB-101.C1:reunion confiance=oui titre="50 + 50 = 100, donc il pleuvra"
--- apres ---
Additionner, c'est affirmer que les événements ne se recouvrent jamais. Pose toujours la question : peuvent-ils arriver ensemble ?
:::

:::carte ref=K28 kp=PROB-101.C1:bornes lire=prop-bornes titre="Encadrer sans connaître le lien"
Quand $P(A \cap B)$ manque, on l'encadre :
$$P(A \cap B) \geq P(A) + P(B) - 1$$
$$P(A \cap B) \leq \text{la plus petite des deux}$$
Borne basse : la réunion ne peut pas dépasser $1$. Si le nombre est négatif, prends $0$. Borne haute : « $A$ et $B$ » ne peut pas être plus fréquent que $A$ seul.
:::

:::serie ref=K29 kp=PROB-101.C1:bornes titre="Deux fonds vendent-ils ensemble ?"
Quand plusieurs fonds vendent le même titre le même jour, le cours plonge. Encadre ce risque.
:::

:::pont ref=K30 kp=PROB-101.C1:bornes domaine=finance titre="Deux protections contre un krach"
Payer deux couvertures (*hedges*) ne protège pas toujours deux fois. Quand les mêmes banques sont derrière, on regarde le pire cas.
--- apres ---
Une garantie qui vaut **quel que soit le lien** est ce qu'on demande à un gestionnaire de risques. Multiplier les probabilités donne un chiffre plus flatteur, mais il suppose un lien qu'on n'a pas vérifié.
:::

:::recap refs=K24,P4 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::piege ref=K31 kp=PROB-101.C1:bornes confiance=oui titre="Au pire, tous les trois"
--- apres ---
Compter ce qui manque, plutôt que ce qui arrive : la même idée t'a déjà servi avec « au moins un ».
:::

:::piege ref=K32 kp=PROB-101.C1:reunion confiance=oui titre="Multiples de 3 ou de 5"
--- apres ---
Ajouter, puis retirer le double compte : tu peux le faire de tête, à voix haute, en vingt secondes.
:::

:::piege ref=K33 kp=PROB-101.C1:traduire confiance=oui titre="Le scénario le plus probable"
--- apres ---
Méfie-toi des scénarios détaillés : chaque « et » ajouté à une prévision ne peut que baisser sa probabilité.
:::

:::piege ref=K34 kp=PROB-101.C1:univers confiance=oui titre="Neuf ou dix, avec trois dés"
--- apres ---
$27$ contre $25$ sur $216$ : $12{,}5\ \%$ contre $11{,}6\ \%$. Écrire les cas ne suffit pas, il faut leur donner le bon poids.
:::

:::piege ref=K35 kp=PROB-101.C1:cote confiance=oui titre="Trois cotes, trois sites"
--- apres ---
C'est un **arbitrage** : un gain sans risque né de prix incohérents. Les marchés en laissent peu, et pas longtemps. Mises plafonnées, frais et délais suffisent en général à l'effacer.
:::
