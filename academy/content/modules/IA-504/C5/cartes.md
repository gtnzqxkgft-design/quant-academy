## L'apprenti et le maître {#S1}

:::mission ref=K01 kp=IA-504.C5:gain retour=S4 titre="Trop lent"
Les réponses sont bonnes, mais elles s'affichent trop lentement. Tu as un second modèle sous la main.
--- apres ---
**Écrire est lent, relire est rapide.** Le petit propose, le grand relit en un passage. Le gain dépend de trois nombres : combien de propositions passent, ce que coûte le petit, ce que coûte la relecture.
:::

:::predire ref=K02 kp=IA-504.C5:accepter titre="Trois justes sur quatre"
Le grand rend sa copie corrigée.
--- apres ---
**On garde tout jusqu'au premier refus.** À la place du jeton refusé, le grand met le sien. Ce tour écrit donc trois jetons, pour un seul passage du grand.
:::

## Combien de jetons passent {#S2}

:::exemple ref=K03/3 kp=IA-504.C5:accepter pourquoi_apres=1 titre="Deux propositions"
Chaque proposition passe avec une chance de 0,8, si la précédente est passée.
--- etape but="Le premier rang" ---
Il compte avec une chance de 0,8.
--- etape but="Le deuxième rang" ---
Il faut que les deux passent : $0{,}8 \times 0{,}8 = 0{,}64$.
--- etape but="La moyenne" ---
$0{,}8 + 0{,}64 = 1{,}44$ jeton accepté. Le second rapporte moins que le premier, pour le même travail du petit.
:::

:::carte ref=K04 kp=IA-504.C5:accepter titre="La place vide"
Deux propositions gardées, puis un trou.
:::

:::carte ref=K06 kp=IA-504.C5:accepter lire=def-tour titre="Un tour complet"
Deux modèles, un seul texte.
:::

:::manipuler ref=K05 kp=IA-504.C5:accepter modele=fonction famille=exponentielle u0=100 taux=-0.2 x=8 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=100 niveau=51.2 nom_x="rang" nom_y="chance en %" sans=formule masquer=antecedent titre="De moins en moins utile"
Déplace le rang de la proposition. Où la courbe croise-t-elle la ligne ?
--- apres ---
**Chaque rang sert moins que le précédent.** Au rang 8, une proposition n'est gardée que 17 fois sur 100, mais elle coûte autant que la première.
:::

:::carte ref=K07 kp=IA-504.C5:accepter titre="Compter, en code"
Le jeton du grand est déjà dans `total`.
:::

:::estompe ref=K08 kp=IA-504.C5:accepter montrer=0 titre="Une formule courte"
**L'idée** : fabriquer deux sommes presque pareilles, puis les soustraire.
--- etape but="Décaler la somme" ---
Multiplie chaque terme par $a$.
--- etape but="Soustraire" ---
Les termes communs s'en vont.
--- etape but="Calculer" ---
Il reste à isoler $S$.
:::

:::piege ref=K09 kp=IA-504.C5:accepter confiance=oui titre="Une moyenne qui cache deux mondes"
Le tableau de bord affiche : « acceptation, 50 % ».
--- apres ---
**La formule suppose la même chance partout.** Avec 0,5, elle annonce 0,94 accepté par tour. Ici, il y en a plus du double, car les succès arrivent ensemble. Compte les acceptés par tour, sur de vrais textes.
:::

:::recap refs=P1,K03/1 kp=IA-504.C5:accepter titre="Les jetons acceptés"
:::

## Refuser sans changer le texte {#S3}

:::predire ref=K10 kp=IA-504.C5:loi titre="Deux avis sur « chat »"
Les deux modèles n'ont pas les mêmes habitudes.
--- apres ---
**On ne refuse que ce qui est proposé trop souvent.** Si le petit donne plus de chances que le grand, on n'en garde qu'une part. Sinon, on accepte.
:::

:::exemple ref=K11/3 kp=IA-504.C5:loi pourquoi_apres=1 titre="Garder la bonne part"
Le grand donne 0,1 à ce jeton, le petit 0,4.
--- etape but="Trop, ou pas assez ?" ---
Le petit le propose quatre fois trop souvent.
--- etape but="La part gardée" ---
$0{,}1 / 0{,}4 = 0{,}25$. Proposé 4 fois sur 10, gardé une fois sur 4 : il sort par ce chemin 1 fois sur 10, comme chez le grand.
:::

:::carte ref=K12 kp=IA-504.C5:loi titre="Trois jetons possibles"
La règle s'applique à chacun d'eux.
:::

:::carte ref=K15 kp=IA-504.C5:loi titre="Le taux, en code"
Deux listes de chances, un seul nombre.
:::

:::estompe ref=K13 kp=IA-504.C5:loi montrer=0 titre="La loi ne bouge pas"
**L'idée** : suivre chaque chemin qui mène à A ou à B.
--- etape but="Le refus" ---
Seul A est proposé trop souvent.
--- etape but="Le remplaçant" ---
À qui manque-t-il quelque chose ?
--- etape but="Le total" ---
Additionne les deux chemins vers B.
:::

:::piege ref=K14 kp=IA-504.C5:loi confiance=oui titre="Un raccourci tentant"
« Refusé ? Je demande au grand, et c'est réglé. »
--- apres ---
**B sort 35 fois sur 100 au lieu de 50.** Le raccourci redonne une part à A, qui avait déjà la sienne. Aucun message d'erreur ne s'affiche : le texte est seulement un peu faux.
:::

:::carte ref=K16 kp=IA-504.C5:loi lire=prop-loi titre="« 70 % écrits par le petit »"
Le chiffre circule dans l'équipe, et il inquiète.
:::

:::recap refs=P2,K11/1 kp=IA-504.C5:loi titre="La règle d'acceptation"
:::

## Le temps par jeton {#S4}

:::carte ref=K18 kp=IA-504.C5:gain titre="Cinq pour le prix d'une"
Le chronomètre affiche presque la même durée.
:::

:::exemple ref=K17/3 kp=IA-504.C5:gain pourquoi_apres=1 titre="Un tour au chronomètre"
Petit : 4 propositions à 3 ms. Grand : 48 ms. Un tour écrit 2,5 jetons.
--- etape but="Le tour" ---
$4 \times 3 + 48 = 60$ ms.
--- etape but="Par jeton" ---
$60 / 2{,}5 = 24$ ms. Le grand seul en mettait 48 : on va deux fois plus vite, pas 2,5 fois, car le petit a pris son temps.
:::

:::carte ref=K19 kp=IA-504.C5:gain titre="Le gain, en code"
Au-dessus de 1, on accélère. En dessous, on ralentit.
:::

:::carte ref=K20 kp=IA-504.C5:gain titre="Le plafond"
Un petit modèle de rêve.
:::

:::piege ref=K21 kp=IA-504.C5:gain confiance=oui titre="« Trois fois plus vite »"
Le graphique est en première page.
--- apres ---
Que demander en plus ? **Le taux d'acceptation, le nombre de propositions et la charge du serveur.** Ils disent dans quel cas le 3 a été obtenu. Pour ton service, mesure ton propre taux et tes propres durées.
:::

:::recap refs=P3,K17/1 kp=IA-504.C5:gain titre="Le temps par jeton"
:::

## Quand l'astuce ralentit {#S5}

:::predire ref=K22 kp=IA-504.C5:ralentir titre="Un petit pas si petit"
Le nouveau modèle est installé. Tu relances le chronomètre.
--- apres ---
**C'est plus lent que le grand seul.** Le tour écrit un peu plus d'un jeton, mais les propositions ont coûté plus que ce qu'elles rapportent.
:::

:::estompe ref=K23 kp=IA-504.C5:ralentir montrer=0 titre="Le taux à dépasser"
**L'idée** : comparer ce qu'un tour écrit et ce qu'il dure.
--- etape but="Une proposition" ---
Le grand seul : un jeton par passage.
--- etape but="Plusieurs propositions" ---
Remplace chaque puissance par la plus grande.
--- etape but="La conclusion" ---
Compare $1 + ka$ et $1 + kc$.
--- etape but="Un cas" ---
Calcule $c$.
:::

:::carte ref=K24 kp=IA-504.C5:ralentir titre="Combien proposer ?"
Trop peu, on gagne peu. Trop, on jette.
:::

:::carte ref=K25 kp=IA-504.C5:ralentir titre="Midi, serveur plein"
L'astuce marchait bien cette nuit, avec un seul utilisateur.
:::

:::piege ref=K26 kp=IA-504.C5:ralentir confiance=oui titre="« Encore plus petit »"
La proposition semble évidente.
--- apres ---
Comment trancher ? **Mesure le taux d'acceptation de chaque petit modèle sur tes textes**, puis calcule le temps par jeton. Le meilleur n'est souvent ni le plus rapide, ni le plus juste.
:::

:::recap refs=P4,K22/2 kp=IA-504.C5:ralentir titre="Le seuil"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-504.C5:accepter titre="« D'où vient la formule ? »"
Elle te tend le feutre.
--- apres ---
Donne aussi l'hypothèse : **« Je suppose la même chance à chaque rang. Sur de vrais textes, je compte les acceptés par tour. »**
:::

:::carte ref=K28 kp=IA-504.C5:loi titre="« Et si votre code a une erreur ? »"
Rien ne plante, tout s'affiche.
:::

:::carte ref=K29 kp=IA-504.C5:gain titre="« Sans calculatrice »"
Trois nombres, dix secondes.
:::

:::carte ref=K30 kp=IA-504.C5:ralentir titre="« Quand la couper ? »"
Il veut un critère, pas une opinion.
:::

:::recap refs=K03/2,K17/2 kp=IA-504.C5:accepter titre="Avant de partir"
:::
