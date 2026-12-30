## Le bon passage, sans le bon mot {#S1}

:::mission ref=K01 kp=IA-202.C4:vecteur retour=S2 titre="Arrêter, résilier"
Un humain voit la réponse en une seconde.
--- apres ---
Les mots trompent : **le sens de deux phrases peut être le même sans une lettre commune**. Pour le voir, on place chaque texte sur une carte, puis on mesure qui est voisin de qui.
:::

:::predire ref=K02 kp=IA-202.C4:vecteur titre="La carte des mots"
Deux nombres suffisent pour placer un mot.
--- apres ---
Tu viens de lire un ***embedding*** : une liste de nombres qui place un texte près de ceux qui lui ressemblent. Les vraies listes sont plus longues, l'idée est la même.
:::

## Un texte devient des nombres {#S2}

:::classer ref=K03 kp=IA-202.C4:vecteur titre="Argent, ou animaux ?"
Donne à chaque phrase ses deux nombres.
:::

:::exemple ref=K04/3 kp=IA-202.C4:vecteur pourquoi_apres=1 titre="Deux cents passages"
Un modèle donne 800 nombres par texte.
--- etape but="Un passage" ---
Une liste de 800 nombres.
--- etape but="Tous les passages" ---
$200 \times 800 = 160\,000$ nombres à ranger.
:::

:::carte ref=K05 kp=IA-202.C4:vecteur titre="Dix mots, quatre cents mots"
La longueur du texte change. Et celle de la liste ?
:::

:::estompe ref=K06 kp=IA-202.C4:vecteur montrer=0 titre="Qui est le plus proche ?"
**L'idée** : on compare nombre par nombre, sans signe.
--- etape but="L'écart avec A" ---
Un écart par nombre, puis la somme.
--- etape but="L'écart avec B" ---
Même geste.
--- etape but="Le choix" ---
Le plus petit écart gagne.
:::

:::piege ref=K07 kp=IA-202.C4:vecteur confiance=oui titre="Le douzième nombre"
Ta carte avait deux axes faciles à nommer.
--- apres ---
Alors, que peut-on lire dans une vraie liste ? **Rien, prise seule.** On ne fait que comparer deux listes entre elles.
:::

:::recap refs=P1,K04/1 kp=IA-202.C4:vecteur titre="Des listes de nombres"
:::

## Mesurer une direction {#S3}

:::carte ref=K08 kp=IA-202.C4:cosinus titre="Terme à terme"
Un geste que tu connais des vecteurs.
:::

:::carte ref=K09 kp=IA-202.C4:cosinus titre="La longueur d'une flèche"
C'est le théorème de Pythagore.
:::

:::exemple ref=K10/3 kp=IA-202.C4:cosinus figure=fleches pourquoi_apres=1 titre="Deux flèches"
Produit : 45. Longueurs : 10 et 5.
--- etape but="Les longueurs" ---
$10 \times 5 = 50$.
--- etape but="Le cosinus" ---
$45 \div 50 = 0.9$ : deux directions très proches.
:::

:::estompe ref=K11 kp=IA-202.C4:cosinus montrer=0 titre="Deux fois plus long"
**L'idée** : un texte qui insiste n'est pas un texte plus proche.
--- etape but="Le produit" ---
Terme à terme.
--- etape but="Le cosinus" ---
Divise par les deux longueurs.
--- etape but="Et si B double A ?" ---
Regarde le haut et le bas de la fraction.
:::

:::carte ref=K12 kp=IA-202.C4:cosinus titre="Le cosinus, programmé"
Tout est prêt, sauf la dernière ligne.
:::

:::piege ref=K13 kp=IA-202.C4:cosinus confiance=oui titre="0,80, donc 80 % ?"
Le nombre ressemble à un pourcentage.
--- apres ---
Comment le lire, alors ? **Compare-le aux notes de tes propres exemples** : des questions avec réponse, et des questions hors sujet.
:::

:::recap refs=P2,K08/2 kp=IA-202.C4:cosinus titre="Le cosinus"
:::

## Construire l'index {#S4}

:::carte ref=K14 kp=IA-202.C4:usage titre="Une fois, ou à chaque fois ?"
Cinq étapes, à remettre dans l'ordre.
:::

:::carte ref=K15 kp=IA-202.C4:usage titre="Des nombres, et quoi d'autre ?"
La recherche te donne une liste de nombres gagnante.
:::

:::exemple ref=K31/3 kp=IA-202.C4:usage pourquoi_apres=1 titre="La place d'un index"
10 000 passages, 1 500 nombres chacun.
--- etape but="Les nombres" ---
$10\,000 \times 1\,500 = 15\,000\,000$.
--- etape but="Les octets" ---
Quatre par nombre : 60 millions, donc 60 Mo.
:::

:::manipuler ref=K16 kp=IA-202.C4:usage modele=fonction famille=affine m=4 p=0 x=0 x_min=0 x_max=20 x_pas=1 y_min=0 y_max=85 nom_x="milliers de passages" nom_y="place en Mo" niveau=60 sans=formule,racines masquer=antecedent titre="Jusqu'à soixante Mo"
Ajoute des passages, mille par mille.
:::

:::carte ref=K18 kp=IA-202.C4:usage titre="Ta recherche par le sens"
Dix lignes, et une seule qui manque.
:::

:::estompe ref=K17 kp=IA-202.C4:usage montrer=0 titre="Ce que coûte l'index"
**L'idée** : on paie les jetons lus, une seule fois.
--- etape but="Les jetons" ---
Passages fois jetons, en millions.
--- etape but="Le prix" ---
Millions fois prix.
--- etape but="Ensuite" ---
Qu'est-ce qui est nouveau ?
:::

:::piege ref=K19 kp=IA-202.C4:usage confiance=oui titre="Un nouveau modèle"
Il est meilleur, tous les tests le disent.
--- apres ---
Comment changer sans casser ? Refais **tout l'index** avec le nouveau modèle, à côté de l'ancien. Compare sur tes questions, puis bascule d'un coup.
:::

:::recap refs=P3,K31/1 kp=IA-202.C4:usage titre="L'index"
:::

## Ce que le sens rate {#S5}

:::carte ref=K21 kp=IA-202.C4:limites titre="La recette des crêpes"
Aucun passage n'en parle. Pas un seul.
:::

:::carte ref=K20 kp=IA-202.C4:limites titre="Un seuil"
Assez proche, ou pas assez.
:::

:::estompe ref=K24 kp=IA-202.C4:limites montrer=0 titre="Régler le seuil"
**L'idée** : on essaie sur des questions dont on connaît la réponse.
--- etape but="Un seuil haut" ---
Combien de vraies questions passent ?
--- etape but="Un seuil bas" ---
Combien de hors sujet passent ?
--- etape but="La décision" ---
Quelle erreur coûte le plus ?
:::

:::carte ref=K22 kp=IA-202.C4:limites titre="« Peut », « ne peut pas »"
Deux petits mots, et le contrat change.
:::

:::carte ref=K23 kp=IA-202.C4:limites titre="Presque le bon code"
Un chiffre a changé de place.
:::

:::carte ref=K25/3 kp=IA-202.C4:limites titre="Compter les réussites"
Le seul nombre qui départage deux recherches.
:::

:::piege ref=K26 kp=IA-202.C4:limites confiance=oui titre="Jeter l'ancienne"
Tu as deux moteurs. Un collègue veut n'en garder qu'un.
--- apres ---
Et si on gardait les deux ? C'est le chapitre suivant : **deux classements, un seul résultat**.
:::

:::recap refs=P4,K25/1 kp=IA-202.C4:limites titre="Seuil et mesure"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-202.C4:vecteur titre="Une adresse"
Tu as une phrase pour le faire comprendre.
--- apres ---
S'il demande « et à quoi ça sert ? », continue : **« à trouver la bonne page même quand la personne n'emploie pas les mots du document »**.
:::

:::predire ref=K28 kp=IA-202.C4:usage titre="L'achat"
Un vendeur attend dans le couloir.
--- apres ---
Donne aussi la limite : « je changerai quand la recherche deviendra trop lente, ou quand plusieurs personnes modifieront l'index en même temps ». **Une décision, et la condition qui la renverse.**
:::

:::carte ref=K29 kp=IA-202.C4:limites titre="La preuve"
« Ça a l'air mieux » ne suffit pas.
:::

:::piege ref=K30 kp=IA-202.C4:limites confiance=oui titre="Le premier du classement"
Il gagne partout. En tout cas, sur ce comparatif.
--- apres ---
Que dire au recruteur ? « Le comparatif m'a donné **trois candidats**. Mes vingt questions ont choisi. »
:::

:::recap refs=K10/2,K31/2 kp=IA-202.C4:cosinus titre="Avant de chercher"
:::
