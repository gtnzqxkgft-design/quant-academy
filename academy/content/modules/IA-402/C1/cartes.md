## Le télégramme {#S1}

:::mission ref=K01 kp=IA-402.C1:jetons retour=S2 titre="Le télégramme"
Chaque symbole coûte un franc. Tu écris beaucoup.
--- apres ---
**Ce qui revient souvent mérite son propre symbole.** Les modèles de langage lisent ainsi : ni des lettres, ni des mots, mais des morceaux fréquents. C'est aussi en morceaux qu'on te les facture.
:::

:::predire ref=K02 kp=IA-402.C1:predire titre="Après « bon »"
Tu as lu mille pages, et tenu tes comptes.
--- apres ---
**Un modèle de langage est une machine à suites.** Il ne garde pas une réponse, mais une chance pour chaque mot possible. Écrire, c'est ensuite tirer au sort.
:::

## Découper en jetons {#S2}

:::exemple ref=K03/3 kp=IA-402.C1:jetons figure=fusion pourquoi_apres=1 titre="Une fusion"
250 symboles, une paire remplacée 40 fois.
--- etape but="Ce qui change" ---
À chaque fois, deux symboles deviennent un : on en gagne un.
--- etape but="Le reste" ---
$250 - 40 = 210$. Le texte n'a rien perdu : le nouveau symbole contient les deux anciens. On recommence des milliers de fois.
:::

:::estompe ref=K04 kp=IA-402.C1:jetons montrer=0 titre="À la main"
**L'idée** : compter la paire, la remplacer, regarder le résultat.
--- etape but="Compter" ---
Avance d'une lettre à la fois.
--- etape but="Remplacer" ---
Écris le nouveau texte sur ton brouillon.
--- etape but="Recommencer" ---
Un symbole neuf est-il un symbole ?
:::

:::carte ref=K05 kp=IA-402.C1:jetons titre="La recette"
Elle tient en cinq gestes.
:::

:::carte ref=K06 kp=IA-402.C1:jetons titre="La paire gagnante"
La moitié d'un vrai découpeur.
:::

:::carte ref=K07 kp=IA-402.C1:jetons titre="Un mot jamais vu"
Un nom de médicament, sorti hier.
:::

:::manipuler modele=fonction famille=affine ref=K19 kp=IA-402.C1:jetons titre="La facture" m=0.75 p=0 x=100 x_min=0 x_max=600 x_pas=20 y_min=0 y_max=450 nom_x="jetons" nom_y="mots" niveau=300 sans=formule,racines masquer=antecedent
Avance. Combien de jetons pour couvrir 300 mots ?
--- apres ---
**On paie des jetons, pas des mots.** Un texte plein de noms rares, de chiffres ou de code coûte plus cher que sa longueur ne le laisse croire.
:::

:::piege ref=K08 kp=IA-402.C1:jetons confiance=oui titre="« Il ne sait pas lire »"
Tout le monde rit devant l'écran.
--- apres ---
Comment l'aider ? **Fais-lui d'abord écrire le mot lettre par lettre**, ou fais compter un programme. Chacun son métier.
:::

:::carte ref=K09 kp=IA-402.C1:jetons titre="Plus de symboles ?"
Tout a un prix, même un symbole.
:::

:::recap refs=P1,K03/1 kp=IA-402.C1:jetons titre="Les jetons"
:::

## Deviner le suivant {#S3}

:::exemple ref=K10/3 kp=IA-402.C1:predire pourquoi_apres=1 titre="Des comptes aux chances"
Une suite vue 18 fois, les autres 6 fois.
--- etape but="Le total" ---
$18 + 6 = 24$.
--- etape but="La part" ---
$18 / 24 = 75\,\%$. Rien de plus : compter, puis diviser. Un grand modèle fait la même chose avec un réseau, qui sait aussi répondre pour des suites jamais vues.
:::

:::estompe ref=K12 kp=IA-402.C1:predire montrer=2 titre="Un premier modèle"
**L'idée** : regarder chaque paire de voisins, garder celles qui commencent par notre mot.
--- etape but="Les paires" ---
Le texte, et le même décalé d'un mot.
--- etape but="Compter" ---
On ajoute 1 au compte de la suite.
--- etape but="Choisir" ---
Quelle condition garde seulement notre mot ?
:::

:::classer ref=K13 kp=IA-402.C1:predire titre="Sûr, ou pas ?"
Mets-toi à sa place.
:::

:::carte ref=K11 kp=IA-402.C1:predire titre="Une phrase entière"
Trois mots, trois paris à la suite.
:::

:::carte ref=K14 kp=IA-402.C1:predire titre="Un seul mot de mémoire"
Il ne se souvient que du dernier.
:::

:::piege ref=K15 kp=IA-402.C1:predire confiance=oui titre="« Il ne fait que deviner »"
La phrase est vraie. La conclusion l'est-elle ?
--- apres ---
Peut-on lui faire confiance pour autant ? **Non : il a retenu ce qui était écrit souvent, vrai ou faux.** Ce qui est rare, il le devine aussi, avec le même aplomb.
:::

:::recap refs=P2,K10/1 kp=IA-402.C1:predire titre="Le mot suivant"
:::

## Mesurer la surprise {#S4}

:::exemple ref=K16/3 kp=IA-402.C1:mesurer pourquoi_apres=1 titre="Entre combien de mots ?"
Le vrai mot avait une chance de 0,05.
--- etape but="L'inverse" ---
$1 / 0{,}05 = 20$.
--- etape but="Le sens" ---
C'est comme s'il avait hésité entre 20 mots aussi probables. Sur un texte entier, on fait une moyenne. Plus elle est basse, mieux il devine.
:::

:::carte ref=K20 kp=IA-402.C1:mesurer titre="Des bits de surprise"
Une chance sur deux : un bit.
:::

:::carte ref=K17 kp=IA-402.C1:mesurer lire=prop-perplexite titre="Deux mots à la suite"
On passe par les bits, puis on revient.
:::

:::carte ref=K18 kp=IA-402.C1:mesurer titre="Le point de départ"
Avant d'avoir lu une seule ligne.
:::

:::piege ref=K21 kp=IA-402.C1:mesurer confiance=oui titre="« Il est très bon »"
Trois ! Le chiffre fait le tour du bureau.
--- apres ---
Comment s'en assurer ? **Mesure sur des documents écrits après l'entraînement.** Ceux-là, il n'a pas pu les lire.
:::

:::recap refs=P3,K16/1 kp=IA-402.C1:mesurer titre="La surprise"
:::

## Écrire un texte {#S5}

:::exemple ref=K23/3 kp=IA-402.C1:ecrire figure=chaud pourquoi_apres=1 titre="La température"
Favori à 2, six autres à 0, température 2.
--- etape but="Diviser" ---
$2 / 2 = 1$, puis $2^1 = 2$.
--- etape but="La part" ---
$2 / (2 + 6) = 25\,\%$. Sans division, il aurait eu $4 / 10 = 40\,\%$. Une température haute donne leur chance aux autres.
:::

:::carte ref=K24 kp=IA-402.C1:ecrire titre="Plus chaud"
Un seul bouton, deux effets possibles.
:::

:::classer ref=K22 kp=IA-402.C1:ecrire titre="Chaud ou froid ?"
Que veut celui qui lira ?
:::

:::carte ref=K25 kp=IA-402.C1:ecrire titre="Couper la queue"
Il y a cinquante mille mots possibles à chaque pas.
:::

:::piege ref=K26 kp=IA-402.C1:ecrire confiance=oui titre="« Il ne peut plus inventer »"
La même réponse, dix fois de suite. Rassurant.
--- apres ---
Alors, que faire contre les inventions ? **Lui donner la source, exiger la citation, vérifier.** Aucun réglage ne remplace ces trois gestes.
:::

:::recap refs=P4,K23/1 kp=IA-402.C1:ecrire titre="Écrire"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-402.C1:jetons titre="« Pourquoi des jetons ? »"
Pense au télégramme.
--- apres ---
Prends un exemple : **« Un mot nouveau comme un nom de produit se coupe en morceaux connus. Rien n'est jamais hors du vocabulaire. »**
:::

:::predire ref=K28 kp=IA-402.C1:predire titre="« En une phrase »"
Il veut savoir si tu as compris, pas si tu connais les noms.
--- apres ---
Puis la suite : **« Écrire, c'est tirer un mot, l'ajouter au texte, et recommencer. »** Avec ces deux phrases, tu as tout dit.
:::

:::carte ref=K29 kp=IA-402.C1:mesurer titre="« Deux fois mieux ? »"
Le directeur financier est dans la salle.
:::

:::carte ref=K30 kp=IA-402.C1:ecrire titre="« Deux réponses différentes »"
Un client s'est plaint ce matin.
:::

:::recap refs=K11/2,K16/2 kp=IA-402.C1:predire titre="Avant de partir"
:::
