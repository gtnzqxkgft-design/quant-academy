## Le plan du métro {#S1}

:::mission ref=K01 kp=IA-502.C2:page retour=S2 titre="Le plan qui ment"
Deux stations semblent voisines. À pied, il faut vingt minutes.
--- apres ---
**Un dessin d'architecture est un plan de métro.** Il montre par où passe la question, où elle change de ligne, et ce qui sort de chez toi. Le reste est vrai aussi, mais il va ailleurs.
:::

:::predire ref=K02 kp=IA-502.C2:chiffres titre="La file s'allonge"
Vingt personnes, un seul tapis roulant.
--- apres ---
**Une chaîne avance à la vitesse de son point le plus lent.** Sur ton dessin, un chiffre par boîte suffit pour le trouver.
:::

## Un dessin, une page {#S2}

:::carte ref=K04 kp=IA-502.C2:page figure=page titre="Que manque-t-il ?"
Cinq boîtes, cinq flèches, un cadre.
:::

:::carte ref=K05 kp=IA-502.C2:page titre="Une seule page"
Le document d'avant en faisait trente-deux.
:::

:::exemple ref=K03/3 kp=IA-502.C2:page pourquoi_apres=1 titre="Tout le monde se parle"
Dix boîtes, et chacune connaît toutes les autres.
--- etape but="Les bouts" ---
Dix boîtes, neuf liens chacune : 90 bouts.
--- etape but="Les liens" ---
$90 / 2 = 45$ liens. Personne ne lit un dessin de 45 traits. Une boîte centrale qui appelle les neuf autres n'en demande que neuf.
:::

:::classer ref=K06 kp=IA-502.C2:page titre="Où le mettre ?"
Trois informations, toutes vraies.
:::

:::carte ref=K07 kp=IA-502.C2:page titre="Le feutre en main"
Le tableau est blanc, et on te regarde.
:::

:::piege ref=K08 kp=IA-502.C2:page confiance=oui titre="« Quatorze boîtes »"
Il a fallu réduire la police.
--- apres ---
Comment savoir si une boîte est utile ? **Enlève-la du dessin, et dis ce qui ne marche plus.** Si tu ne trouves rien, elle peut attendre.
:::

:::recap refs=P1,K03/1 kp=IA-502.C2:page titre="La page"
:::

## Des choix et leurs défauts {#S3}

:::carte ref=K10 kp=IA-502.C2:decisions lire=def-decision titre="Deux phrases, un oubli"
Le compte rendu tient en deux lignes.
:::

:::exemple ref=K09/3 kp=IA-502.C2:decisions pourquoi_apres=1 titre="Le point où tout bascule"
Héberger : 500 € par mois. Louer : 4 centimes la question.
--- etape but="La même unité" ---
500 €, c'est 50 000 centimes.
--- etape but="Le seuil" ---
$50\,000 / 4 = 12\,500$ questions. En dessous, on loue. Ce nombre va dans la décision : c'est lui qui dira quand la rouvrir.
:::

:::manipuler modele=fonction famille=affine ref=K15 kp=IA-502.C2:decisions titre="Quand la location dépasse-t-elle ?" m=15 p=0 x=10 x_min=0 x_max=60 x_pas=1 y_min=0 y_max=900 nom_x="milliers de questions" nom_y="location, €" niveau=600 sans=formule,racines masquer=antecedent
Le trait horizontal est le prix de l'hébergement. Où la location le croise-t-elle ?
--- apres ---
**Un choix d'architecture est souvent un croisement.** Avant, on loue. Après, on héberge. Le bon choix dépend de l'endroit où tu es, pas de la mode.
:::

:::estompe ref=K11 kp=IA-502.C2:decisions montrer=2 titre="Le choix, en code"
**L'idée** : on calcule le prix de la location, puis on compare.
--- etape but="Le prix" ---
Toutes les questions, en euros.
--- etape but="La comparaison" ---
À égalité, on garde le plus simple.
--- etape but="Sinon" ---
L'autre choix.
:::

:::estompe ref=K12 kp=IA-502.C2:decisions montrer=0 titre="Le jour de travail oublié"
**L'idée** : une machine demande aussi quelqu'un pour s'en occuper.
--- etape but="Louer" ---
Le nombre de questions, fois le prix.
--- etape but="Héberger" ---
La machine, et la personne.
--- etape but="Le seuil" ---
Le prix complet, partagé en questions.
:::

:::classer ref=K13 kp=IA-502.C2:decisions titre="Quel défaut ?"
Trois choix, trois prix à payer.
:::

:::piege ref=K14 kp=IA-502.C2:decisions confiance=oui titre="« Que des avantages »"
La diapositive a une colonne « pour ». L'autre est vide.
--- apres ---
Comment remplir la colonne vide ? **Demande-toi ce que dirait quelqu'un qui a choisi l'autre solution.** Il avait ses raisons, et l'une d'elles est ton défaut.
:::

:::recap refs=P2,K09/1 kp=IA-502.C2:decisions titre="Les décisions"
:::

## Les chiffres du dessin {#S4}

:::exemple ref=K16/3 kp=IA-502.C2:chiffres pourquoi_apres=1 titre="En même temps, puis à la suite"
Deux recherches ensemble, 300 et 350 ms, puis 1 250 ms de rédaction.
--- etape but="Ensemble" ---
On attend la plus lente : 350 ms.
--- etape but="À la suite" ---
$350 + 1\,250 = 1\,600$ ms. La recherche la plus rapide ne coûte rien : elle a fini avant l'autre.
:::

:::carte ref=K17 kp=IA-502.C2:chiffres titre="Deux fois plus vite, vraiment ?"
Trois semaines de travail sur la recherche.
:::

:::carte ref=K19 kp=IA-502.C2:chiffres titre="Combien par minute ?"
Des places, et une durée.
:::

:::carte ref=K18 kp=IA-502.C2:chiffres titre="Le débit, en code"
La liste est prête. Il manque la dernière ligne.
:::

:::classer ref=K20 kp=IA-502.C2:chiffres titre="Quelle boîte agrandir ?"
Le budget permet d'en agrandir une.
:::

:::piege ref=K21 kp=IA-502.C2:chiffres confiance=oui titre="« En moyenne »"
Le chiffre est vrai. Les plaintes aussi.
--- apres ---
Où écrire ce chiffre ? **Sur le dessin, à côté de la boîte la plus lente.** Une attente par boîte, et l'on voit d'un coup d'œil où travailler.
:::

:::recap refs=P3,K16/1 kp=IA-502.C2:chiffres titre="Les chiffres"
:::

## Si une boîte tombe {#S5}

:::carte ref=K23 kp=IA-502.C2:panne titre="Dix heures du matin"
La moitié du moteur marche encore.
:::

:::exemple ref=K22/3 kp=IA-502.C2:panne pourquoi_apres=1 titre="Un secours"
0,95 pour le premier, 0,9 pour le secours.
--- etape but="Aucun des deux" ---
$0{,}05 \times 0{,}1 = 0{,}005$.
--- etape but="Au moins un" ---
$1 - 0{,}005 = 0{,}995$. Attention : si les deux modèles viennent du même fournisseur, ils tombent ensemble, et le calcul ne vaut plus rien.
:::

:::classer ref=K24 kp=IA-502.C2:panne titre="Que voit l'utilisateur ?"
Trois pannes, trois écrans.
:::

:::carte ref=K25 kp=IA-502.C2:panne titre="Lente, pas morte"
Elle répond encore, au bout de deux minutes.
:::

:::piege ref=K26 kp=IA-502.C2:panne confiance=oui titre="« 99,9 % »"
Le contrat est signé, le chiffre est en gras.
--- apres ---
Que faire de ces quarante-trois minutes ? **Une ligne par boîte : si elle tombe, voici ce que l'on montre.** Puis on coupe la boîte exprès, et on regarde.
:::

:::recap refs=P4,K22/1 kp=IA-502.C2:panne titre="Les pannes"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-502.C2:page titre="« Dessinez-moi votre moteur »"
On te tend un feutre.
--- apres ---
Parle en dessinant, et **dis ce qui passe sur chaque flèche**. Laisse de la place : l'autre voudra ajouter une boîte, et c'est bon signe.
:::

:::predire ref=K28 kp=IA-502.C2:decisions titre="« Pourquoi pas chez vous ? »"
C'est une vraie question, pas un reproche.
--- apres ---
**Le seuil vaut mieux que l'opinion.** Celui qui sait quand il changerait d'avis a compris son choix.
:::

:::carte ref=K29 kp=IA-502.C2:chiffres titre="« Dix fois plus »"
Il regarde ton dessin, pas toi.
:::

:::carte ref=K30 kp=IA-502.C2:panne titre="« Que voit l'utilisateur ? »"
La question que presque personne n'a préparée.
:::

:::recap refs=K09/2,K22/2 kp=IA-502.C2:decisions titre="Avant de partir"
:::
