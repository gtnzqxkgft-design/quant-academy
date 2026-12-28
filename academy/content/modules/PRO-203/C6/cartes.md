## 95 % de quoi ? {#S1}

:::mission ref=K01 kp=PRO-203.C6:agir retour=S6 titre="« Il vient de sonner : fouillez ! »"
Trois heures du matin. Tu es responsable d'un réseau d'eau. Le vendeur du capteur est au téléphone, la pelleteuse attend en bas. Décide, et dis à quel point tu es sûr de toi.
--- apres ---
Une alarme fiable se trompe souvent quand ce qu'elle cherche est rare. Compte sur dix mille cas les alarmes justes et les fausses, puis compare les deux coûts.
:::

:::predire ref=K02 kp=PRO-203.C6:quatre-cas confiance=oui titre="Une boîte vide contre un capteur"
Un concurrent vend un boîtier sans rien dedans : il ne sonne jamais. Calcule son score avant de rire.
--- apres ---
Notre capteur n'a raison que $95$ fois sur $100$ : moins souvent que la boîte vide. « Avoir souvent raison » ne dit donc pas si un appareil sert à quelque chose. Il faut regarder **où** il se trompe.
:::

:::carte ref=K03 kp=PRO-203.C6:quatre-cas lire=def-quatre-cas figure=quatre-cases titre="Deux façons d'avoir raison, deux façons de se tromper"
Si ça sonne : **alarme juste** quand la vanne fuit, **fausse alarme** sinon. Si ça se tait : **silence juste** quand la vanne est saine, **manqué** quand elle fuit.
:::

:::classer ref=K04 kp=PRO-203.C6:quatre-cas titre="Quatre nuits, quatre cases"
Chaque fois, deux questions. Le capteur a-t-il sonné ? La vanne fuyait-elle ?
--- apres ---
Débrancher un appareil qui sonne trop ne supprime pas les erreurs : cela les change de case. Retiens cette nuit-là, elle reviendra à la fin.
:::

:::estompe ref=K05 kp=PRO-203.C6:quatre-cas montrer=2 titre="Une nuit, dix mille vannes"
Remplis les cases de ton réseau. Les fuites sont faites ; les vannes saines sont pour toi.
--- etape but="Séparer deux groupes" ---
$1$ % de $10\,000$ : $100$ vannes fuient, les $9\,900$ autres sont saines.
--- etape but="Chez les fuites" ---
$95$ % sonnent : $95$ alarmes justes. Il reste $5$ manqués.
--- etape but="Les vannes saines qui sonnent" ---
$5$ % de $9\,900$ : $9\,900 \times 0{,}05 = 495$ fausses alarmes.
--- etape but="Les vannes saines qui se taisent" ---
$9\,900 - 495 = 9\,405$ silences justes.
--- etape but="Toutes les alarmes" ---
$95 + 495 = 590$.
:::

:::piege ref=K06 kp=PRO-203.C6:quatre-cas confiance=oui titre="La vanne qui n'a rien dit"
La vanne $214$ passe sous une école. Elle n'a pas sonné. Le directeur veut savoir s'il peut ouvrir demain.
--- apres ---
Ton capteur **accuse** mal, mais il **innocente** très bien : son silence fait passer le risque de $1$ sur $100$ à $1$ sur $1\,900$ environ. C'est déjà un service : plus de neuf mille vannes que personne n'ira écouter cette nuit.
:::

:::recap refs=K02,P1 kp=PRO-203.C6:quatre-cas titre="Sans regarder"
:::

## Fouiller, ou attendre ? {#S2}

:::predire ref=K07 kp=PRO-203.C6:alarmes-justes confiance=oui titre="Cent trous dans la rue"
Une équipe trop zélée creuse partout où ça a sonné. Combien de fois trouve-t-elle de l'eau ?
--- apres ---
$16$ fois sur cent, alors que le capteur signale bien $95$ % des fuites. Les deux nombres sont vrais. Ils ne répondent pas à la même question.
:::

:::carte ref=K08 kp=PRO-203.C6:alarmes-justes lire=def-deux-parts titre="Même numérateur, deux totaux"
- **Part détectée** : alarmes justes ÷ vrais cas. C'est ce que le vendeur annonce.
- **Part d'alarmes justes** : alarmes justes ÷ toutes les alarmes. C'est ce que l'équipe vit.

Essaie sur un appareil que tu connais : le portique d'un magasin.
:::

:::piege ref=K09 kp=PRO-203.C6:alarmes-justes titre="Le calcul du stagiaire"
Quatre lignes, une seule faute de raisonnement. La suite en hérite. Trouve la ligne où elle commence.
--- apres ---
Une fausse alarme vient d'une vanne **saine**. Ici l'écart est mince, car presque tout est sain. Si une vanne sur trois fuyait, le stagiaire en compterait moitié plus que la réalité.
:::

:::predire ref=K10 kp=PRO-203.C6:agir confiance=oui titre="« Une fuite coûte quatre fois plus cher ! »"
L'argument du vendeur est sérieux : mieux vaut un trou pour rien qu'une rue inondée. Vérifie-le sur cent alarmes à la fois.
--- apres ---
Une fuite coûte bien quatre fois une fouille. Mais il faut creuser environ six trous, soit $12\,000$ €, pour en trouver une. On compare des **totaux**, pas deux prix à l'unité.
:::

:::exemple ref=K11 kp=PRO-203.C6:agir pourquoi_apres=3 titre="Le point où les deux décisions se valent"
Fouiller coûte $2\,000$ €, réparation comprise. Attendre coûte $8\,000$ €, mais seulement s'il y a une fuite.
--- etape but="Cent alarmes : on fouille tout" ---
$100 \times 2\,000 = 200\,000$ €, quoi que l'on trouve.
--- etape but="Cent alarmes : on attend" ---
$8\,000$ € par fuite. S'il y en a $16$ : $128\,000$ €. S'il y en a $30$ : $240\,000$ €.
--- etape but="L'équilibre" ---
$\dfrac{200\,000}{8\,000} = 25$ fuites sur $100$. C'est le rapport des deux prix, $\dfrac{2\,000}{8\,000}$.
--- etape but="Décider" ---
À $16$ %, on ne creuse pas. À $30$ %, on creuse.
:::

:::carte ref=K12 kp=PRO-203.C6:agir lire=prop-seuil-agir titre="Le seuil d'action"
Agir devient rentable quand la chance d'un vrai problème dépasse :
$$\frac{\text{prix pour agir}}{\text{prix d'un problème ignoré}}.$$
Ni $50$ %, ni « presque sûr » : un rapport de deux prix. Trouve celui d'une pompe de sous-sol.
:::

:::pont ref=K13 kp=PRO-203.C6:agir domaine=finance titre="La banque qui refuse de bons clients"
Cent demandes de petits prêts qui se ressemblent toutes. Presque tous ces clients rembourseront. Accepter tout le monde paraît raisonnable.
--- apres ---
À $4$ mauvais clients sur cent, le groupe rapporte encore ; à $5$, il perd. La banque refuse donc dès $4{,}8$ % de risque environ, loin de $50$ %. Vue du guichet, chaque bon client refusé est une fausse alarme.
:::

:::recap refs=K08,K12 titre="Sans regarder"
:::

## Plus c'est rare, plus elle ment {#S3}

:::predire ref=K14 kp=PRO-203.C6:rarete confiance=oui titre="Même appareil, vieux quartier"
Tu emportes le capteur dans le vieux quartier, là où les tuyaux ont cent ans. Rien d'autre ne change.
--- apres ---
Une alarme sur deux est juste, contre une sur six ailleurs. Personne n'a touché au capteur. C'est le **quartier** qui a changé la valeur d'une alarme.
:::

:::manipuler modele=fonction famille=affine ref=K15 kp=PRO-203.C6:rarete titre="Quand vaut-elle mieux qu'une pièce lancée ?" m=0.9 p=0 compare=affine compare_m=-0.1 compare_p=1000 x=0 x_min=0 x_max=2000 x_pas=100 y_min=0 y_max=2000 nom_x="fuites sur 10 000" nom_y=alarmes nom_a=justes nom_b=fausses sans=racines,formule
Un capteur bon marché signale $90$ % des fuites et sonne pour $10$ % des vannes saines. Augmente le nombre de fuites, et surveille le moment où les alarmes justes rattrapent les fausses.
--- apres ---
Les fausses alarmes baissent à peine : il reste toujours une foule de vannes saines. Ce sont les alarmes **justes** qui grimpent. Quand le problème est bien plus rare que les erreurs de l'appareil, l'alarme a le plus souvent tort.
:::

:::carte ref=K16 kp=PRO-203.C6:rarete lire=prop-rarete figure=trois-quartiers titre="Cent alarmes dans chaque quartier"
La part d'alarmes justes dépend de l'appareil **et** de la fréquence du problème là où on le pose. Le même capteur, trois quartiers : calcule la dernière barre.
:::

:::piege ref=K17 kp=PRO-203.C6:rarete confiance=oui titre="Le maire qui veut se faire rembourser"
--- apres ---
Avant d'accuser un appareil, demande où il est posé. On améliore souvent une alarme sans y toucher : en écoutant d'abord là où les problèmes sont fréquents.
:::

:::carte ref=K18 kp=PRO-203.C6:rarete titre="À toi : où creuser dès l'alarme ?"
Deux idées à réunir : la fréquence des fuites, et le seuil d'action. Commence par le quartier qui te paraît le plus près de la limite.
:::

:::recap refs=K16,P4 kp=PRO-203.C6:rarete titre="Sans regarder"
:::

## Un seul bouton {#S4}

:::predire ref=K19 kp=PRO-203.C6:reglage titre="L'élu qui ne veut rien rater"
Tu ouvres le boîtier : un micro, et un seul bouton. Si le bruit atteint le **seuil** choisi, ça sonne. Un élu exige de le tourner vers le bas, pour ne plus rater une seule fuite.
--- apres ---
Presque cinq mille réveils pour rien, en une nuit. Rater moins de fuites se paie en fausses alarmes. Reste à savoir combien.
:::

:::carte ref=K20 kp=PRO-203.C6:reglage lire=def-reglage figure=deux-cloches titre="Deux cloches, un trait"
Le bruit des vannes saines tourne autour de $40$ décibels (dB), celui des fuites autour de $60$. Écart-type : $6$ dB pour les deux, donc presque toutes à moins de $12$ dB de leur centre. Le seuil est un trait vertical : à droite, ça sonne. Les deux zones foncées sont les deux erreurs.
:::

:::manipuler modele=loi famille=binomiale ref=K21 kp=PRO-203.C6:reglage titre="Cherche le réglage équitable" n=41 p=0.4 p_min=0.4 p_max=0.6 p_pas=0.2 seuil=16 seuil_min=14 seuil_max=28 seuil_pas=1 nom_x="sifflements entendus" sans=esperance,ecart_type
$p = 0{,}4$ : une vanne saine. Les bâtons colorés sonnent : ce sont ses fausses alarmes. $p = 0{,}6$ : une fuite. Les bâtons gris se taisent : les manqués, soit $1$ moins le nombre affiché. Cherche le seuil où ces deux erreurs se valent.
--- apres ---
Au milieu : $9{,}7$ % d'erreurs de chaque côté. Un cran plus haut, $5{,}3$ % de fausses alarmes, mais $16{,}1$ % de manqués. Aucun cran ne réduit les deux à la fois.
:::

:::exemple ref=K22 kp=PRO-203.C6:reglage pourquoi_apres=2 titre="Lire les deux erreurs à 50 dB"
Retour au capteur du réseau. Le tableur connaît la courbe en cloche : dis-lui seulement où tombe le trait.
--- etape but="Fausses alarmes : à droite du trait" ---
`=1-LOI.NORMALE.N(50;40;6;VRAI)` donne $0{,}048$ : $4{,}8$ % des vannes saines sonnent.
--- etape but="Manqués : à gauche du trait" ---
`=LOI.NORMALE.N(50;60;6;VRAI)` donne $0{,}048$ : $4{,}8$ % des fuites se taisent.
--- etape but="En nombre de vannes" ---
$9\,900 \times 0{,}0478 \approx 473$ fausses alarmes ; $100 \times 0{,}0478 \approx 5$ manqués. Le « $95$ % » du vendeur, c'était ce réglage, arrondi.
:::

:::estompe ref=K23 kp=PRO-203.C6:reglage montrer=1 titre="Monte le bouton à 54 dB"
Le tableur a répondu. À toi de traduire ses nombres en vannes.
--- etape but="Ce que dit le tableur" ---
`LOI.NORMALE.N(54;40;6;VRAI)` donne $0{,}9902$. `LOI.NORMALE.N(54;60;6;VRAI)` donne $0{,}1587$.
--- etape but="Fausses alarmes" ---
$9\,900 \times (1 - 0{,}9902) \approx 97$.
--- etape but="Manqués" ---
$100 \times 0{,}1587 \approx 16$.
--- etape but="Part d'alarmes justes" ---
$\dfrac{84}{84 + 97} \approx 46$ %.
:::

:::fichier nom=ecoute-5000-vannes.csv ref=K24 kp=PRO-203.C6:reglage titre="Une nuit d'écoute, vanne par vanne" corrige=ecoute-5000-vannes-corrige.xlsx
Données simulées. Une ligne par vanne : son bruit, puis ce que la fouille a révélé. Avec `NB.SI.ENS`, compte les alarmes, puis les alarmes justes, pour un seuil de $52$ dB.
--- apres ---
Les deux cloches annonçaient $28{,}7$ % à ce seuil. Avec cinquante fuites seulement, chaque nuit donne un peu plus ou un peu moins. Ne choisis donc pas un réglage sur une seule nuit.
:::

:::recap refs=K19,P5 kp=PRO-203.C6:reglage titre="Sans regarder"
:::

## Le prix de chaque erreur {#S5}

:::predire ref=K25 kp=PRO-203.C6:cout-reglage confiance=oui titre="Un appareil qui se trompe cinq fois sur six"
Une technicienne propose autre chose qu'une pelleteuse : elle va écouter la vanne à pied, et elle sait. Avec elle, le capteur mérite-t-il sa place ?
--- apres ---
Cinq alarmes sur six sont fausses, et c'est une très bonne affaire. Le capteur n'a pas changé. C'est l'**erreur** qui est devenue bon marché : $120$ € au lieu d'un trou à $2\,000$ €.
:::

:::carte ref=K26 kp=PRO-203.C6:cout-reglage lire=def-cout-reglage titre="Combien coûte un réglage ?"
Fausses alarmes × prix d'une vérification, **plus** manqués × prix d'un manqué. Range d'abord ces quatre réglages au jugé, puis vérifie chaque total de tête.
--- apres ---
Le réglage qui ne rate rien est le plus cher. Celui qui se trompe le moins souvent n'arrive que troisième. Aucun des deux n'est un bon but en soi.
:::

:::estompe ref=K27 kp=PRO-203.C6:cout-reglage montrer=1 titre="Faut-il monter le bouton ?"
Vérifier coûte maintenant $120$ €. Une fuite trouvée coûte $2\,000$ €, une fuite manquée $8\,000$ : la rater coûte donc $6\,000$ € **de plus**. Le premier total est fait.
--- etape but="À 50 dB : 473 fausses alarmes, 5 manqués" ---
$473 \times 120 + 5 \times 6\,000 = 86\,760$ €.
--- etape but="À 52 dB : 225 fausses alarmes, 9 manqués" ---
$225 \times 120 + 9 \times 6\,000 = 81\,000$ €.
--- etape but="À 54 dB : 97 fausses alarmes, 16 manqués" ---
$97 \times 120 + 16 \times 6\,000 = 107\,640$ €.
:::

:::piege ref=K28 kp=PRO-203.C6:cout-reglage confiance=oui titre="« Presque plus aucune erreur ! »"
Tu viens de choisir $52$ dB. Le vendeur rappelle, tout content : il a mieux.
--- apres ---
Additionner des erreurs, c'est donner le même prix à un réveil inutile et à une rue inondée. Avant de compter des erreurs, demande ce que coûte **chacune**.
:::

:::carte ref=K29 kp=PRO-203.C6:cout-reglage titre="À toi : d'autres prix, un autre réglage"
Mêmes vannes, mêmes cloches. Mais rater une fuite sous un hôpital n'a pas le même prix qu'au milieu d'un champ. Un raccourci : en montant d'un cran, combien de fausses alarmes disparaissent, et combien de fuites passent en plus ?
--- apres ---
Un réglage n'est pas bon ou mauvais tout seul. Il faut deux prix pour le choisir, et le vendeur ne connaît ni l'un ni l'autre.
:::

:::recap refs=K29,P6 kp=PRO-203.C6:cout-reglage titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K30 kp=PRO-203.C6:alarmes-justes titre="À toi : une seule amélioration"
Le vendeur peut améliorer un seul de ses deux nombres. On attend de toi un calcul, pas une préférence.
:::

:::piege ref=K31 kp=PRO-203.C6:quatre-cas confiance=oui titre="Un modèle qui a raison 97 fois sur 100"
Entretien dans une banque. Ta future responsable pose un rapport sur la table et attend ton avis.
--- apres ---
« Meilleur que quoi ? » : c'est la première question à poser devant un score. Et la comparaison la moins chère, c'est de ne rien faire.
:::

:::piege ref=K32 kp=PRO-203.C6:rarete confiance=oui titre="Le banc d'essai du vendeur"
Sa brochure montre un vrai essai, fait sérieusement. Personne n'a triché.
:::

:::carte ref=K33 kp=PRO-203.C6:reglage titre="À toi : cent vérifications par nuit"
L'équipe ne peut pas tout vérifier : elle prend les alarmes comme elles viennent. Calcule ce qu'elle trouve avec chaque réglage.
--- apres ---
Une équipe noyée sous les alarmes finit par ne plus les écouter, ou par débrancher l'appareil. C'est un défaut de **réglage**, pas un manque de sérieux.
:::

:::carte ref=K34 kp=PRO-203.C6:agir titre="À toi : deux phrases au téléphone"
Trois heures du matin, encore. Le vendeur insiste. Une seule de ces réponses est juste d'un bout à l'autre.
:::
