## Deux avenirs {#S1}

:::mission ref=K01 kp=FIN-205.C6:prix-copie retour=S6 titre="Quatorze euros, et tout le monde est d'accord"
Orvelis teste un médicament. Dans un an, on saura. Bastien, l'analyste, a fait ses calculs : « En moyenne, ce call vaut quatorze euros. Je te le laisse à ce prix. » Réponds au jugé, indique ta confiance : la même question t'attend à la fin.
--- apres ---
Personne ne conteste ses $70$ %. Et pourtant, on peut fabriquer exactement la même chose pour bien moins. Reste à la fabriquer. Inès, qui tient le labo où naissent ces produits, te prête une blouse.
:::

:::predire ref=K02 kp=FIN-205.C6:arbre confiance=oui titre="Au milieu, il n'y a personne"
Avant d'entrer au labo, un collègue de Bastien te glisse un raccourci. Une seule moyenne, une seule soustraction. C'est tentant. Méfie-toi : l'action ne finira **jamais** à $51$ €.
--- apres ---
Avec une option, on calcule d'abord dans chaque avenir, et on fait la moyenne ensuite. Dans l'autre ordre, on compte des pertes que personne ne subit. Inès dessine donc toujours les deux avenirs séparément.
:::

:::carte ref=K03 kp=FIN-205.C6:arbre lire=def-arbre figure=arbre titre="Le dessin d'Inès"
Un point, deux branches. Le cours d'aujourd'hui $S_0$ est multiplié par $u$ (*up*, la **fin haute**) ou par $d$ (*down*, la **fin basse**). On obtient $S_u$ et $S_d$. Un call vaut alors $C_u$ ou $C_d$. Ce dessin s'appelle un **arbre binomial à une période** : deux fins, un seul pas de temps.
:::

:::classer ref=K04 kp=FIN-205.C6:arbre titre="Quatre flacons sans étiquette"
Au labo, un produit n'a pas de nom. Il a deux nombres : ce qu'il vaudra si l'essai réussit, ce qu'il vaudra s'il échoue. À toi de recoller les étiquettes.
--- apres ---
Regarde la dernière étiquette : une action et une dette. Ce mélange ne vaut rien en cas d'échec, et beaucoup en cas de succès. Il ressemble déjà à un call.
:::

## Copier l'option {#S2}

:::predire ref=K05 kp=FIN-205.C6:replication titre="Trente à zéro, c'est trop"
Une action et une dette de $30$ € donnent $(30 ; 0)$. Le call de Bastien donne $(21 ; 0)$. Le bon dosage n'est pas loin. Inès n'a que deux bocaux : des actions, que l'on peut couper en morceaux, et de l'argent.
--- apres ---
Les actions fabriquent l'**écart** entre les deux fins. La dette fait descendre les deux fins d'un même bloc. Deux réglages, deux cibles à atteindre : il ne manque que les doses.
:::

:::manipuler ref=K06 kp=FIN-205.C6:replication modele=combinaison ux=60 uy=30 vx=10.5 vy=10.5 wx=21 wy=0 a=0 a_min=0 a_max=1 a_pas=0.1 b=0 b_min=-3 b_max=1 b_pas=0.5 nom_a=Δ nom_b=B x_min=-35 x_max=75 y_min=-35 y_max=45 titre="Les deux bocaux"
Vers la droite, la valeur en cas de succès ; vers le haut, en cas d'échec. $\Delta$ dose les actions, $B$ l'argent, par tranches de $10$ € (négatif : un emprunt). Atteins la cible.
--- apres ---
La cible est touchée **exactement**, dans les deux avenirs à la fois. Tu viens de fabriquer un call sans en acheter un seul, et sans avoir utilisé une seule probabilité.
:::

:::carte ref=K07 kp=FIN-205.C6:replication lire=def-copie figure=atelier titre="La recette tient en un quotient"
On cherche $\Delta$ actions et une somme $B$ placée aujourd'hui (négative : on emprunte). $\Delta$ est un rapport d'écarts :
$$\Delta = \frac{C_u - C_d}{S_u - S_d}.$$
Puis $B$ efface ce qui dépasse en bas. Ce mélange est le **portefeuille de réplication** : nous dirons « la copie ».
:::

:::predire ref=K08 kp=FIN-205.C6:prix-copie titre="La facture"
Ta copie est sur la paillasse. Elle vaudra ce que vaudra le call, quoi qu'il arrive. Inès te tend le ticket de caisse : il ne reste qu'à compter ce que **toi** tu as payé ce matin.
--- apres ---
Le ticket ne contient que des prix visibles ce matin. C'est donc aussi le prix du call : deux choses qui finissent pareil coûtent pareil. Bastien en voulait $14$ €.
:::

:::predire ref=K12 kp=FIN-205.C6:replication confiance=oui titre="Un an plus tard, l'essai a réussi"
Imagine. Tu as vendu ce call à un client, et gardé la copie dans un tiroir. Les journaux titrent sur Orvelis. Le client sonne, tout sourire : il vient chercher son argent. As-tu peur ?
--- apres ---
Le client est ravi, la banque aussi, et tu n'as rien perdu. Si l'essai avait échoué, même solde. Un vendeur qui tient la copie se moque du résultat : on dit qu'il est **couvert**.
:::

:::exemple ref=K10 kp=FIN-205.C6:replication pourquoi_apres=1 titre="Et quand on craint l'échec ?"
Exemple fictif. Orvelis vaut $40$ €, puis $60$ ou $30$ € ; taux $5$ %. Un client inquiet veut un put de prix d'exercice $40{,}50$ €.
--- etape but="Le nombre d'actions" ---
Le put vaudra $0$ ou $10{,}50$ €. $\Delta = (0 - 10{,}50)/(60 - 30) = -0{,}35$.
--- etape but="La somme à placer" ---
En bas, il faut $10{,}50$ € pour le client et $0{,}35 \times 30 = 10{,}50$ € pour racheter les actions vendues : $21$ €. Aujourd'hui, $21/1{,}05 = 20$ €.
--- etape but="La facture" ---
On place $20$ €, dont $0{,}35 \times 40 = 14$ € viennent de la vente. Prix : $6$ €.
:::

:::estompe ref=K11 kp=FIN-205.C6:replication montrer=1 parties=b,c,d titre="La peur au prix fort"
Le même client a mal dormi. Il veut maintenant pouvoir vendre à $51$ €. Vendre des actions qu'on n'a pas, c'est la **vente à découvert** : on les emprunte, et il faudra les racheter.
--- etape but="Le put, en cas d'échec" ---
$51 - 30 = 21$ €. En cas de succès, il ne vaut rien.
--- etape but="Le nombre d'actions" ---
$-21/30 = -0{,}7$ : on vend $0{,}7$ action.
--- etape but="La somme à placer" ---
$(21 + 0{,}7 \times 30)/1{,}05 = 42/1{,}05 = 40$ €.
--- etape but="La facture" ---
$40 - 28 = 12$ €.
:::

:::piege ref=K09 kp=FIN-205.C6:prix-copie confiance=oui titre="Quelqu'un brade"
Le téléphone du labo sonne. Un vendeur se débarrasse du call pour un euro de moins que ta facture. Inès lève un doigt : « Le gagner aujourd'hui, et ne plus rien risquer. Pas l'un ou l'autre. Les deux. »
--- apres ---
Tout le monde peut faire ce montage. Tant que l'écart existe, on achète le call et son prix remonte. S'il était trop cher, on ferait l'inverse. Seul le prix de la copie tient debout.
:::

:::recap refs=K03,P2,K13 titre="Sans regarder"
:::

## Une probabilité qui n'en est pas une {#S3}

:::piege ref=K14 kp=FIN-205.C6:reelle-contre-neutre confiance=oui titre="Bastien ne lâche pas"
« Ta copie, c'est du bricolage. Moi, j'ai une formule. » Il l'écrit au feutre sur la vitre du labo. Inès ne répond pas. Elle lui demande seulement de l'essayer sur autre chose qu'une option.
--- apres ---
La formule n'est pas idiote : ce sont ses **poids** qui ne collent pas. Et s'il existait d'autres poids, avec lesquels elle retomberait juste sur l'action ? On va les chercher à la main.
:::

:::manipuler ref=K15 kp=FIN-205.C6:proba-neutre modele=fonction famille=affine m=30 p=30 x=0 x_min=0 x_max=1 x_pas=0.1 niveau=42 nom_x="poids du succès" nom_y="cours moyen" unite_y=€ sans=racines,formule masquer=antecedent,m lettre=q y_min=20 y_max=65 titre="Le bouton caché"
Oublie les $70$ %. Le curseur donne au succès le poids que tu veux ; la droite montre le cours moyen dans un an. La ligne horizontale, c'est la banque. Monte jusqu'à elle.
--- apres ---
Avec ce poids, l'action ne rapporte ni plus ni moins qu'un placement. Personne n'y croit, et personne ne l'a voté. Garde-le pourtant : il va te rendre un service étonnant.
:::

:::carte ref=K16 kp=FIN-205.C6:proba-neutre lire=prop-q figure=planche titre="Ce poids a un nom"
Placé entre les deux fins, le cours capitalisé fixe un seul poids :
$$q = \frac{(1+r) - d}{u - d}.$$
C'est la **probabilité risque-neutre** de la hausse. Avec elle, le prix d'une option est sa moyenne, ramenée à aujourd'hui :
$$C = \frac{qC_u + (1-q)C_d}{1+r}.$$
:::

:::pont ref=K17 kp=FIN-205.C6:proba-neutre domaine=physique titre="Une planche, deux masses"
Inès pose une règle sur une gomme et cherche l'équilibre. « Tu connais déjà cette formule. Tu l'as apprise avec des kilos. »
--- apres ---
Les deux fins sont les bouts de la planche, le cours placé à la banque est le support. $q$ est la masse à mettre en haut pour que rien ne bascule. Il dépend de l'endroit du support, pas de ce que l'on espère.
:::

:::exemple ref=K18 kp=FIN-205.C6:proba-neutre pourquoi_apres=1 titre="Le prix en quatre lignes"
Exemple fictif. Une action vaut $50$ €, puis $60$ ou $40$ € dans un an ; taux $4$ %. Quel est le prix d'un call de prix d'exercice $47$ € ?
--- etape but="Le poids de la hausse" ---
$q = (52 - 40)/(60 - 40) = 0{,}6$.
--- etape but="Le call dans chaque fin" ---
$60 - 47 = 13$ € en haut, $0$ en bas.
--- etape but="La moyenne, dans un an" ---
$0{,}6 \times 13 + 0{,}4 \times 0 = 7{,}80$ €.
--- etape but="Aujourd'hui" ---
$7{,}80/1{,}04 = 7{,}50$ €. Par la copie : $0{,}65 \times 50 - 25 = 7{,}50$ €.
:::

:::carte ref=K19 kp=FIN-205.C6:proba-neutre lire=prop-q titre="Une formule pour toutes les options"
Pourquoi les deux méthodes donnent-elles toujours le même nombre ? Range tes deux premières options côte à côte : l'une ne paie qu'en cas de succès, l'autre qu'en cas d'échec. Avec ces deux briques, on construit **n'importe quel** produit de l'arbre.
--- apres ---
$8/21$ est le prix d'un euro de succès : $0{,}4/1{,}05$. $12/21$ est celui d'un euro d'échec : $0{,}6/1{,}05$. La « probabilité » $q$ est un **prix** déguisé. Voilà pourquoi elle marche.
:::

:::piege ref=K20 kp=FIN-205.C6:proba-neutre confiance=oui titre="Pile ou face"
L'action peut gagner dix ou perdre dix. Rien ne penche d'un côté. Bastien a déjà noté sa réponse sur la vitre, sans calculer.
--- apres ---
La symétrie des branches ne suffit pas : c'est la place de la banque entre les deux qui compte. Plus le taux est haut, plus le poids de la hausse doit être lourd.
:::

:::python kp=FIN-205.C6:proba-neutre titre="La machine du labo"
```python
s0, su, sd = 40, 60, 30
r = 0.05
place = s0 * (1 + r)
q = (place - sd) / (su - sd)

def prix(haut, bas):
    m = q*haut + (1 - q)*bas
    return round(m/(1+r), 2)

print(prix(21, 0))
print(prix(0, 21))
print(prix(60, 30))
```
```sortie
8.0
12.0
40.0
```
--- apres ---
Le call, le put, puis un titre qui paie $60$ ou $30$ € : c'est l'action elle-même. Voilà le test que la formule de Bastien ratait. Avec $q$, l'action retrouve ses $40$ €. Et nulle part la machine ne demande une opinion.
:::

:::recap refs=K16,P4,P3 titre="Sans regarder"
:::

## Pourquoi 70 % n'entre pas {#S4}

:::predire ref=K22 kp=FIN-205.C6:reelle-contre-neutre confiance=oui titre="Le professeur a parlé"
Onze heures. Un grand professeur annonce dans une interview que l'essai va réussir, presque à coup sûr. Bastien court dans le couloir : « Double tes prix ! » L'écran, lui, n'a pas bougé.
--- apres ---
Un prix de copie est une liste de courses. Ce que pense le client n'est pas sur la liste. Mais avoue que c'est agaçant : une vraie bonne nouvelle, et rien ne se passe ?
:::

:::estompe ref=K23 kp=FIN-205.C6:reelle-contre-neutre montrer=1 parties=b,c titre="L'opinion entre par une autre porte"
Midi. D'autres ont lu l'interview, et eux achètent. L'action s'envole. Les deux fins possibles, elles, n'ont pas changé.
--- etape but="La copie" ---
$21/30 = 0{,}7$ action, et toujours $20$ € empruntés.
--- etape but="Le nouveau prix du call" ---
$0{,}7 \times 50 - 20 = 15$ €.
--- etape but="Le nouveau poids" ---
$q = (52{,}50 - 30)/30 = 0{,}75$.
:::

:::classer ref=K24 kp=FIN-205.C6:reelle-contre-neutre titre="Cinq coups de téléphone"
Tu tiens le téléphone du labo. Les nouvelles tombent une par une. Pour chacune, une seule question : est-ce que ma liste de courses change ?
--- apres ---
La dernière surprend toujours : la mauvaise fin s'aggrave, et le call monte. Le cours est resté à $40$ € malgré ce risque ; pour l'équilibre, le poids du succès doit grossir.
:::

:::piege ref=K21 kp=FIN-205.C6:reelle-contre-neutre confiance=oui titre="Dix euros si ça rate"
Une cliente veut deux billets, un pour chaque avenir. Même montant, même date. Bastien les affiche déjà sur la vitre, le « succès » plus de deux fois plus cher que l'autre.
--- apres ---
Un euro touché quand tout va mal coûte cher : c'est là qu'on en manque. $q$ mélange les chances **et** cette crainte, sans jamais dire combien pèse chacune. Il sert à calculer un prix. Il ne prévoit rien.
:::

:::recap refs=P5,K13,K16 titre="Sans regarder"
:::

## Quand le modèle casse {#S5}

:::predire ref=K25 kp=FIN-205.C6:condition confiance=oui titre="Moins douze et demi pour cent"
Quelqu'un a tapé de nouveaux cours dans la machine du labo. Elle ne s'arrête pas, elle ne se plaint pas. Elle affiche tranquillement une probabilité négative.
--- apres ---
Une machine qui affiche un nombre impossible essaie de te dire quelque chose. Ici, elle crie qu'il y a de l'argent par terre. Va le ramasser.
:::

:::estompe ref=K26 kp=FIN-205.C6:condition montrer=1 parties=b,c titre="Ramasser l'argent"
Pas un euro à toi dans l'histoire. La banque te prête $40$ €, tu achètes l'action, tu attends.
--- etape but="La dette, dans un an" ---
$40 \times 1{,}05 = 42$ €.
--- etape but="Dans la mauvaise fin" ---
$44 - 42 = 2$ €.
--- etape but="Dans la bonne fin" ---
$60 - 42 = 18$ €.
:::

:::carte ref=K27 kp=FIN-205.C6:condition lire=prop-condition figure=condition titre="La banque doit tomber entre les deux"
Un arbre est **sans arbitrage** quand le placement fait mieux que la fin basse et moins bien que la fin haute : $d < 1 + r < u$. C'est exactement la condition pour que $q$ soit strictement entre $0$ et $1$. À vérifier avant tout calcul de prix.
:::

:::piege ref=K28 kp=FIN-205.C6:condition confiance=oui titre="Et si la banque gagne à tous les coups ?"
L'inverse, maintenant : même la bonne fin de l'action rapporte moins que l'argent placé. Personne n'a envie de cette action. C'est précisément ce qui la rend utile à quelqu'un.
--- apres ---
Trop bonne, on l'achète à crédit. Trop mauvaise, on la vend et on place. Dans les deux cas, les ordres affluent et le cours bouge, jusqu'à ce que la banque revienne au milieu.
:::

:::piege ref=K29 kp=FIN-205.C6:condition confiance=oui titre="Le jour où le dessin a menti"
Ton call est vendu, ta copie est dans le tiroir, tu es couvert. Tu dors bien. Un an plus tard, l'essai a réussi, et un géant du médicament rachète Orvelis. Personne n'avait dessiné cette branche.
--- apres ---
Le calcul était exact, le monde ne l'était pas. **Un modèle à deux états n'est pas le monde** : la copie ne protège que des fins qu'on a dessinées. Dans la réalité, il y en a beaucoup d'autres.
:::

:::carte ref=K35 kp=FIN-205.C6:condition lire=def-limites figure=deux-points titre="Juste à deux endroits"
La copie est une droite, le call une ligne brisée. Elles ne se touchent qu'aux deux cours prévus.
--- apres ---
Remède des professionnels : découper l'année en petits pas, et refaire la copie à chaque pas. Ces arbres à plusieurs périodes, puis la formule de Black-Scholes, viendront dans un prochain module.
:::

:::travail duree=35 titre="Ta machine à prix"
Dans un tableur, prépare six cases à remplir : $S_0$, $S_u$, $S_d$, $r$, et les deux valeurs de l'option. Fais calculer $\Delta$, $B$, le prix par la copie, $q$ et le prix par la moyenne. Aucun ordre, aucun argent.
--- grille ---
- Les deux prix sont égaux au centime sur trois options différentes.
- Avec les valeurs de l'action à la place de l'option, je retrouve $S_0$.
- Une case affiche « arbitrage » quand $q$ n'est pas strictement entre 0 et 1.
- J'ai écrit en deux lignes ce que ma machine ne sait pas faire.
--- apres ---
Garde le fichier : il montre un modèle, son contrôle et sa limite. C'est plus rare qu'un modèle seul.
:::

:::recap refs=P6,K28,K07 titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K30 kp=FIN-205.C6:proba-neutre titre="À toi : cent euros si ça marche"
Une vraie table, un vrai recruteur, une feuille blanche. Il commence doucement. Dis ton raisonnement à voix haute avant de taper le résultat.
:::

:::carte ref=K31 kp=FIN-205.C6:reelle-contre-neutre titre="À toi : quarante contre soixante-dix"
Il fronce les sourcils devant ton $q$. C'est la question la plus posée sur ce modèle, et celle où l'on s'emmêle le plus. Deux phrases doivent suffire.
:::

:::carte ref=K32 kp=FIN-205.C6:reelle-contre-neutre titre="À toi : et si Bastien avait raison ?"
Il change de ton : « D'accord, votre prix est juste. Mais moi, j'achète. Qu'est-ce que j'espère gagner ? » Cette fois, ce n'est plus un prix qu'on te demande.
:::

:::carte ref=K33 kp=FIN-205.C6:condition titre="À toi : la troisième branche"
Il prend ton stylo et ajoute un trait au milieu de ton arbre. Puis il se tait. Il veut voir ce que tu fais d'un modèle qui ne suffit plus.
:::

:::carte ref=K34 kp=FIN-205.C6:proba-neutre titre="À toi : un contrat sans nom"
Dernière question, et il sourit : tu ne trouveras ce produit dans aucun chapitre sous ce nom. Tu as pourtant déjà tout ce qu'il faut pour en donner le prix.
:::
