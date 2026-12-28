## Une date, un prix {#S1}

:::mission ref=K01 kp=FIN-203.C2:forward retour=S6 titre="Un prêt qui commence dans deux ans"
Le directeur de Valdorne veut claquer la porte : « $4{,}30$ % pour un an, alors que même sur trois ans l'argent est à $3$ ! » La trésorière, elle, sort sa calculatrice. Réponds au jugé : la même question t'attend à la fin.
--- apres ---
À la fin, tu sauras refaire ce prêt toi-même, sans banquier.
:::

:::predire ref=K02/1 kp=FIN-203.C2:facteur titre="Acheter des euros à l'avance"
Un forfait de ski acheté en septembre coûte moins cher qu'en janvier : tu paies d'avance. Des euros s'achètent de la même façon. Voici leur tarif.
--- apres ---
Tu viens d'évaluer une dette sans écrire un seul taux. Une liste suffit : **un prix par date**. Garde cette idée, tout le chapitre tient dessus.
:::

:::carte ref=K03/1 kp=FIN-203.C2:facteur lire=def-facteur titre="Le prix d'un seul euro"
Un titre qui ne verse rien avant la fin s'appelle un **zéro-coupon**. Son prix, ramené à un seul euro, est le **facteur d'actualisation** $d_t$ : ce que coûte aujourd'hui $1$ € livré dans $t$ ans.
:::

:::manipuler ref=K04 kp=FIN-203.C2:facteur modele=fonction famille=exponentielle u0=90.19 taux=0.01 taux_min=0 taux_max=0.06 taux_pas=0.005 x=3 x_min=0 x_max=4 niveau=100 y_min=85 y_max=115 unite_x=ans unite_y=€ lettre=t sans=formule titre="Le même titre, dit autrement"
Au téléphone, personne n'annonce « zéro virgule neuf zéro ». On parle en taux. Monte le taux jusqu'à ce que $90{,}19$ € deviennent $100$ € au bout de trois ans, sur la ligne pointillée.
--- apres ---
Un prix ou un taux : deux façons de dire la même chose. Tu viens de traduire à l'œil. Et sans curseur ?
:::

:::carte ref=K05/1 kp=FIN-203.C2:facteur lire=def-taux-zero titre="Du prix au taux"
Placé jusqu'à la date $t$, un euro devient $1/d_t$. Une racine ramène ce gain à une seule année :
$$r_t = \left(\frac{1}{d_t}\right)^{1/t} - 1$$
C'est le **taux zéro-coupon** : le taux d'une seule date, sans mélange. À la calculatrice, la racine d'ordre $t$ est la puissance $1/t$.
:::

:::piege ref=K06 kp=FIN-203.C2:facteur confiance=oui titre="Une case vide dans le tarif"
Sur la liste du matin, une seule ligne est remplie. Un collègue pressé complète déjà la suivante.
--- apres ---
$95{,}18$ € et non $96{,}12$ € : quelqu'un demande plus pour la deuxième année que pour la première. Combien, au juste ? C'est la question de la trésorière. Mais il faut d'abord trouver ces prix là où ils se cachent.
:::

## Démonter une obligation {#S2}

:::predire ref=K07 kp=FIN-203.C2:meme-echeance confiance=oui titre="Trois sœurs, trois rendements"
Au-delà d'un an, presque tout ce que vend un État porte des coupons. Les prix que tu cherches sont donc mélangés dans des obligations. Regarde ces trois-là, nées le même jour.
--- apres ---
Un rendement actuariel est un cocktail. Même échéance, mais pas le même dosage : un gros coupon rend plus d'argent tôt. Comparer ces trois chiffres, c'était comparer trois mélanges.
:::

:::carte ref=K08 kp=FIN-203.C2:meme-echeance lire=def-courbe titre="Un taux par date"
La **courbe des taux zéro-coupon** donne un taux par date. Le **rendement actuariel** (*yield to maturity*) écrase toutes ces dates en un seul chiffre, où chaque versement pèse sa part. Retourne la courbe, et regarde ce que deviennent les trois sœurs.
--- apres ---
« Gros coupon, petit rendement » n'est donc pas une loi. Tout dépend de la pente.
:::

:::predire ref=K09 kp=FIN-203.C2:bootstrap titre="Le calcul du stagiaire"
Ce matin, aucun zéro-coupon à deux ans n'est en vente. Il n'y a qu'une obligation, avec son coupon. Un stagiaire se lance.
--- apres ---
Un prix, deux livraisons. Il manque un geste : retirer la première. Et celle-là, tu sais déjà ce qu'elle vaut.
:::

:::carte ref=K10 kp=FIN-203.C2:bootstrap lire=def-bootstrap figure=obligation-demontee titre="Étage par étage"
Cette méthode s'appelle le **bootstrap**, du nom de la languette qui aide à enfiler une botte. L'image est celle de quelqu'un qui se hisse en tirant sur ses propres bottes : chaque prix trouvé sert à démonter l'obligation suivante.
:::

:::exemple ref=K11 kp=FIN-203.C2:bootstrap pourquoi_apres=1 titre="Le deuxième étage"
Exemple fictif. $100$ € livrés dans un an coûtent $97{,}47$ €. Une obligation à deux ans, coupon $4$ %, coûte $101{,}55$ €. On cherche $r_2$.
--- etape but="Retirer le coupon connu" ---
$101{,}55 - 4 \times 0{,}9747 \approx 97{,}65$ €.
--- etape but="Lire le prix d'un euro" ---
Le reste paie $104$ € livrés dans deux ans : $d_2 = \dfrac{97{,}65}{104} \approx 0{,}9389$.
--- etape but="En tirer le taux" ---
$r_2 = \left(\dfrac{1}{0{,}9389}\right)^{1/2} - 1 \approx 3{,}20$ %.
:::

:::estompe ref=K12 kp=FIN-203.C2:bootstrap montrer=1 parties=b,c titre="Le troisième étage"
Même matin, obligation suivante. Cette fois, **deux** coupons arrivent avant la fin, et tu connais déjà le prix de leurs dates.
--- etape but="Retirer les deux coupons connus" ---
$106{,}54 - 6 \times (0{,}9747 + 0{,}9389) \approx 95{,}06$ €.
--- etape but="Lire le prix d'un euro" ---
$d_3 = \dfrac{95{,}06}{106} \approx 0{,}8968$.
--- etape but="En tirer le taux" ---
$r_3 = \left(\dfrac{1}{0{,}8968}\right)^{1/3} - 1 \approx 3{,}70$ %.
--- apres ---
Trois prix affichés, trois taux cachés : $2{,}60$, puis $3{,}20$, puis $3{,}70$ %. Tu viens de construire une courbe, sans rien demander à personne.
:::

:::piege ref=K13 kp=FIN-203.C2:meme-echeance confiance=oui titre="Une seule équation, c'est plus court"
Un collègue trouve tout cela bien long. Un autre matin, il pose une seule équation, et sa calculatrice la résout.
--- apres ---
Douze centièmes de point : invisible sur un livret. Sur un milliard, c'est $1{,}2$ million d'euros par an.
:::

:::carte ref=K14/1 kp=FIN-203.C2:bootstrap titre="À toi : de l'affiche au taux"
Cette fois, personne ne découpe le calcul pour toi. Deux prix sont affichés, un taux est caché.
:::

:::carte ref=K15 kp=FIN-203.C2:meme-echeance titre="La feuille du banquier est-elle honnête ?"
Valdorne a reçu cette feuille avec l'offre de prêt. Avant d'accuser le taux, la trésorière contrôle la courbe : elle calcule le prix d'une vraie obligation, puis elle le comparera au marché.
--- apres ---
Le marché affiche $105{,}75$ €, lui aussi. La feuille est honnête. Si l'offre cache quelque chose, c'est ailleurs : dans la troisième année.
:::

:::recap refs=P2,K05/2 kp=FIN-203.C2:bootstrap titre="Sans regarder"
Avant de toucher au prêt de Valdorne, vérifie que les deux premiers outils tiennent tout seuls.
:::

## Le dernier tronçon {#S3}

:::pont ref=K16/1 kp=FIN-203.C2:forward domaine=physique figure=pylones titre="La pente après le pylône"
Ferme la feuille de taux. Un câble, un pylône au deuxième kilomètre, une gare au troisième. On t'a donné deux pentes moyennes, comptées toutes les deux **depuis le départ**.
--- apres ---
La moyenne n'a gagné qu'un demi-mètre. Pour cela, le dernier kilomètre a dû grimper bien plus. Relis maintenant ces deux nombres : $2{,}5$ sur deux, $3$ sur trois. Tu les as déjà vus sur une feuille.
:::

:::manipuler ref=K17 kp=FIN-203.C2:forward modele=fonction famille=affine m=1.02 p=102 x=2 x_min=2 x_max=4 x_pas=0.1 niveau=105.0625 y_min=103 y_max=107 nom_x="taux de la 2e année" nom_y="après deux ans" unite_x=% unite_y=€ sans=racines,formule masquer=antecedent titre="Rattraper l'autre chemin"
Deux amis placent chacun $100$ €. Le premier bloque deux ans. Le second place un an, prend du retard, puis replace tout. Monte le taux de sa deuxième année jusqu'à la ligne pointillée : l'arrivée du premier.
--- apres ---
À ce taux-là, personne ne regrette son choix. Au-dessus, le second gagne. En dessous, c'est le premier. Ce taux d'équilibre porte un nom.
:::

:::carte ref=K18/1 kp=FIN-203.C2:forward lire=def-forward figure=deux-chemins titre="Un taux qui commence plus tard"
Le **taux forward** $f_{2,3}$, ou taux à terme, est celui d'un prêt décidé aujourd'hui, qui court de la fin de l'année 2 à la fin de l'année 3. La courbe le contient déjà. De tête, compte comme pour le câble : le total de trois ans, moins le total de deux ans.
--- apres ---
L'estimation est fidèle tant que les taux restent petits. Pour signer un contrat, on calcule au centième.
:::

:::exemple ref=K19 kp=FIN-203.C2:forward pourquoi_apres=2 titre="Au centième"
Exemple fictif : la courbe que tu as démontée, $r_2 = 3{,}20$ % et $r_3 = 3{,}70$ %. On cherche $f_{2,3}$.
--- etape but="Aller à trois ans d'un coup" ---
$1{,}037^3 \approx 1{,}1152$ € pour $1$ € placé.
--- etape but="Aller à deux ans" ---
$1{,}032^2 \approx 1{,}0650$ €.
--- etape but="Diviser" ---
$\dfrac{1{,}1152}{1{,}0650} \approx 1{,}0471$, donc $f_{2,3} \approx 4{,}71$ %.
--- etape but="Contrôler de tête" ---
$3 \times 3{,}7 - 2 \times 3{,}2 = 4{,}7$.
:::

:::estompe ref=K20 kp=FIN-203.C2:forward montrer=1 parties=b,c titre="Le devis des dameuses"
La trésorière ressort un vieux devis. Valdorne l'avait signé sans discuter. La première ligne du contrôle est faite.
--- etape but="Aller à deux ans d'un coup" ---
$1{,}029^2 \approx 1{,}0588$ €.
--- etape but="Isoler la deuxième année" ---
$\dfrac{1{,}0588}{1{,}022} - 1 \approx 3{,}60$ %.
--- etape but="Chiffrer la marge" ---
$8\,000\,000 \times (3{,}85 - 3{,}60)\ \% \approx 20\,000$ €.
--- apres ---
Personne n'avait vu ces $20\,000$ €. Une marge n'a rien d'illégal, mais elle se discute mieux quand on la connaît.
:::

:::carte ref=K21/1 kp=FIN-203.C2:forward titre="À toi : la troisième année seule"
Deux taux, un quotient, aucune étape affichée. Estime d'abord de tête : cela t'évitera un résultat absurde.
--- apres ---
Si tu pars des prix plutôt que des taux, c'est encore plus court : $1 + f_{2,3} = \dfrac{d_2}{d_3}$.
:::

:::piege ref=K22 kp=FIN-203.C2:forward confiance=oui titre="Un quotient qui paraît juste"
Un collègue a retenu « on divise l'un par l'autre ». Il relit son résultat, et rien ne le choque.
--- apres ---
Un réflexe pour la suite : quand la courbe monte, le dernier tronçon dépasse le taux le plus long. Ici, il devait donc dépasser $3{,}60$ %.
:::

:::recap refs=P3,K14/2 kp=FIN-203.C2:forward titre="Sans regarder"
La trésorière sait chiffrer l'offre. Mais le directeur demande : « Et pourquoi une banque obéirait-elle à ton calcul ? »
:::

## La banque distraite {#S4}

:::predire ref=K23 kp=FIN-203.C2:arbitrage confiance=oui titre="Et si elle n'obéit pas ?"
Bonne question : aucune loi n'impose ce calcul à une banque. Supposons donc qu'elle affiche autre chose.
--- apres ---
Tu n'as rien avancé, et le gain est connu dès le premier jour. Avec $100$ €, il paie un bonbon. Et avec dix millions ?
:::

:::estompe ref=K24 kp=FIN-203.C2:arbitrage montrer=1 parties=b,c titre="La machine, pièce par pièce"
Même banque, plus gros montant. Ta dette est déjà calculée. Reste à savoir ce que rapporte l'autre chemin.
--- etape but="Ce que tu rendras" ---
$10 \times 1{,}025^2 = 10{,}50625$ M€.
--- etape but="Ce que tu recevras" ---
$10 \times 1{,}02 \times 1{,}035 = 10{,}557$ M€.
--- etape but="Ce qui te reste" ---
$10\,557\,000 - 10\,506\,250 = 50\,750$ €.
--- apres ---
Et rien n'empêche de recommencer avec cent millions. Combien de temps cette banque gardera-t-elle son taux affiché ?
:::

:::carte ref=K25 kp=FIN-203.C2:arbitrage lire=def-arbitrage titre="Elle corrige… trop fort"
Un gain certain, sans mise et sans risque, s'appelle un **arbitrage**. Dès qu'il apparaît, on s'y précipite, et le prix bouge. Notre banque a compris : elle baisse son taux de $3{,}5$ à $2{,}5$ %.
--- apres ---
Taux trop haut : on lui confie de l'argent. Taux trop bas : on lui en emprunte. Il ne reste qu'un seul endroit où elle est tranquille.
:::

:::estompe ref=K26 kp=FIN-203.C2:arbitrage montrer=0 titre="Prouve-le en trois lignes"
Voici la réponse au directeur. Pas d'opinion, pas de prévision : seulement deux chemins vers la même date. À toi d'écrire la preuve.
--- etape but="Si le chemin en deux étapes rapporte plus" ---
On emprunte sur deux ans et on place en deux étapes. Gain certain : la banque corrige.
--- etape but="S'il rapporte moins" ---
On emprunte en deux étapes et on place sur deux ans. Gain certain encore : elle corrige dans l'autre sens.
--- etape but="Il ne reste que l'égalité" ---
$(1+r_2)^2 = (1+r_1)(1+f)$, donc $1+f = \dfrac{(1+r_2)^2}{1+r_1}$.
:::

:::piege ref=K27 kp=FIN-203.C2:arbitrage confiance=oui titre="Un guichet, deux taux"
Dans la vraie vie, une banque n'affiche pas un taux, mais deux. Un ami y voit déjà une fortune.
--- apres ---
Cette fourchette n'est pas une erreur : c'est ce que gagne la banque. L'arbitrage commence seulement quand ses deux taux sont **du même côté** du juste prix.
:::

## Ce que dessine la courbe {#S5}

:::predire ref=K28 kp=FIN-203.C2:formes confiance=oui titre="Le pays où rien ne bouge"
Jusqu'ici, la courbe était donnée. Mais pourquoi monte-t-elle ? Voici un pays où personne n'attend le moindre changement.
--- apres ---
La courbe monte, et pourtant personne ne prévoit de hausse. Ce supplément, exigé pour s'engager longtemps, a un nom.
:::

:::carte ref=K29/1 kp=FIN-203.C2:formes lire=def-prime titre="Deux ingrédients dans un taux"
Un taux forward additionne le taux que le marché **attend** et une **prime de terme** : ce que les prêteurs exigent pour s'engager d'avance. Elle se compte en **points de base** ; cent points de base font un point. Elle devient négative quand beaucoup de prêteurs cherchent les échéances longues.
--- apres ---
Sur une courbe, on ne lit que la somme. La part de chaque ingrédient reste une estimation.
:::

:::classer ref=K30 kp=FIN-203.C2:formes figure=quatre-courbes titre="Quatre silhouettes"
On nomme une courbe d'après son dessin. Ce que l'on paie, c'est chaque tronçon. Calcule-le de tête avant de choisir.
--- apres ---
Une courbe inversée accompagne souvent l'attente d'une baisse des taux. Souvent : le dessin seul ne le prouve pas.
:::

:::piege ref=K31 kp=FIN-203.C2:formes confiance=oui titre="Le directeur change d'avis"
Il trouvait ton calcul inutile. Maintenant il l'adore. Un peu trop.
--- apres ---
Un forward n'est pas une prévision. C'est un prix : celui auquel on règle la question dès aujourd'hui.
:::

:::pont ref=K32/1 kp=FIN-203.C2:formes domaine=pro titre="Deux ans, ou un an puis on verra ?"
La saison a été bonne, la caisse est pleine. Autour de la table, chacun a son avis sur les taux de l'an prochain. Donne-leur un seul nombre.
--- apres ---
Le débat change de forme. On ne demande plus « que feront les taux ? », mais « dépasseront-ils ce seuil ? ». Ce seuil est le taux forward.
:::

:::recap refs=P4,K21/2 kp=FIN-203.C2:formes titre="Sans regarder"
Dernière vérification. Ensuite, l'offre à $4{,}30$ % revient sur la table.
:::

## Comme en entretien {#S6}

:::carte ref=K33 kp=FIN-203.C2:arbitrage titre="« Faites-le sans banquier »"
L'offre est un peu chère, tu sais maintenant de combien. Le directeur veut mieux qu'un avis : il veut s'en passer.
:::

:::carte ref=K34 kp=FIN-203.C2:meme-echeance titre="« Fixez-moi un coupon »"
Le recruteur te tend trois prix et se tait. Avant de calculer, demande-toi ce que perd un nominal qui attend trois ans, et qui le rembourse.
:::

:::carte ref=K35 kp=FIN-203.C2:bootstrap titre="« Fabriquez-moi un zéro-coupon »"
Le bootstrap était un calcul. Ici, on te demande de le faire avec de vrais titres.
:::

:::carte ref=K36 kp=FIN-203.C2:arbitrage confiance=oui titre="« Cette feuille vous paraît normale ? »"
Deux taux, tous deux positifs. Et pourtant, quelque chose grince. Commence par la deuxième année.
:::

:::carte ref=K37 kp=FIN-203.C2:formes titre="« Que prévoit le marché ? »"
La dernière question est la plus dangereuse : elle a l'air d'appeler un seul nombre.
--- apres ---
Un prix par date, un tronçon par année, pas d'argent gratuit : tu peux refaire toute une courbe sur un coin de nappe. Reste une question. Que perd-on, le jour où elle bouge ?
:::
