## Le cours que personne n'a lu {#S1}

:::mission ref=K01 kp=IA-202.C1:chaine retour=S2 titre="Page 12"
Une question précise, sur un document que toi seul possèdes.
--- apres ---
Un modèle n'a pas lu tes documents. **Ton programme** les lit avant lui : il retrouve les bons passages, les glisse dans la demande, et exige la page.
:::

:::predire ref=K02 kp=IA-202.C1:passages titre="Tout envoyer ?"
La solution la plus simple, d'abord.
--- apres ---
L'idée de tout ce module tient en une ligne : au lieu de trois cents pages, n'envoyer que **les quelques passages qui comptent**.
:::

## De la page à la réponse {#S2}

:::carte ref=K03 kp=IA-202.C1:chaine titre="Cinq gestes"
Remets la chaîne dans l'ordre.
:::

:::classer ref=K04 kp=IA-202.C1:chaine titre="Avant, pendant, après"
Tout ne se fait pas au même moment.
:::

:::carte ref=K05 kp=IA-202.C1:chaine figure=chaine titre="Ne perds pas la page"
Chaque passage part avec son origine.
:::

:::exemple ref=K06/3 kp=IA-202.C1:chaine pourquoi_apres=1 titre="Le cours grossit"
100 pages, 2 passages par page, puis 25 pages de plus.
--- etape but="Combien de pages ?" ---
$100 + 25 = 125$ pages.
--- etape but="Combien de passages ?" ---
$125 \times 2 = 250$ passages dans l'index.
:::

:::carte ref=K08 kp=IA-202.C1:chaine titre="Le plus petit moteur du monde"
Un index, un mot, une boucle.
:::

:::piege ref=K07 kp=IA-202.C1:chaine confiance=oui titre="« Il connaît ton cours »"
La phrase semble juste. Tout le monde la dit.
--- apres ---
Comment le montrer en dix secondes ? **Vide l'index**, puis repose la question. La réponse redevient une invention : le modèle n'avait rien appris.
:::

:::recap refs=P1,K06/1 kp=IA-202.C1:chaine titre="La chaîne"
:::

## Ce que le modèle reçoit {#S3}

:::estompe ref=K09 kp=IA-202.C1:passages montrer=0 titre="Pèse la demande"
**L'idée** : consigne, passages, question. Tout se paie.
--- etape but="Les passages" ---
Commence par le plus lourd.
--- etape but="Toute la demande" ---
Ajoute ce qui part à chaque fois.
--- etape but="Quatre de plus" ---
Que change le nombre de passages ?
:::

:::carte ref=K10 kp=IA-202.C1:passages titre="La page, écrite devant"
Le modèle ne citera que ce qu'il voit.
:::

:::exemple ref=K11/3 kp=IA-202.C1:passages pourquoi_apres=1 titre="La place qui reste"
1 500 jetons au plus, 300 déjà pris, 200 par passage.
--- etape but="Que reste-t-il ?" ---
$1500 - 300 = 1200$ jetons.
--- etape but="Combien de passages ?" ---
$1200 \div 200 = 6$ passages.
:::

:::manipuler ref=K12 kp=IA-202.C1:passages modele=fonction famille=affine m=250 p=300 x=0 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=3500 nom_x="passages" nom_y="jetons envoyés" niveau=2000 sans=formule,racines masquer=antecedent titre="La demande qui gonfle"
Ajoute des passages, un par un.
:::

:::carte ref=K13 kp=IA-202.C1:passages titre="La bonne consigne"
Une seule des trois permet de contrôler.
:::

:::piege ref=K14 kp=IA-202.C1:passages confiance=oui titre="Quarante, pour être sûr"
Plus il en lit, mieux il répond. Non ?
--- apres ---
Combien, alors ? **Mesure** : les mêmes questions avec 3, 5 puis 10 passages. Garde le plus petit nombre qui ne perd rien.
:::

:::recap refs=P2,K11/1 kp=IA-202.C1:passages titre="Le poids des passages"
:::

## Où est la panne ? {#S4}

:::classer ref=K15 kp=IA-202.C1:panne titre="Trois pannes, un seul symptôme"
La réponse est fausse à chaque fois. La cause change.
:::

:::carte ref=K16 kp=IA-202.C1:panne titre="L'enquête"
Remonte la chaîne sans sauter de maillon.
:::

:::exemple ref=K17/3 kp=IA-202.C1:panne pourquoi_apres=1 titre="Deux étapes, deux taux"
50 questions, 40 bons passages, 75 % de bonnes lectures.
--- etape but="Quelles questions peuvent réussir ?" ---
Celles qui ont leur passage : 40.
--- etape but="Combien réussissent ?" ---
75 % de 40, soit 30 réponses justes sur 50.
:::

:::estompe ref=K18 kp=IA-202.C1:panne montrer=0 titre="Que réparer d'abord ?"
**L'idée** : calcule ce que rapporte chaque réparation.
--- etape but="Aujourd'hui" ---
Seuls les bons passages comptent.
--- etape but="Mieux chercher" ---
Change le premier nombre.
--- etape but="Mieux répondre" ---
Change seulement le second.
:::

:::carte ref=K19 kp=IA-202.C1:panne titre="Le programme accuse"
Deux questions suffisent pour trouver l'étape.
:::

:::piege ref=K20 kp=IA-202.C1:panne confiance=oui titre="Le modèle plus fort"
Plus cher, plus récent, mieux noté partout.
--- apres ---
Par où commencer, alors ? **La recherche** : elle cause trente-cinq erreurs sur quarante. Aucun modèle ne lit une page qu'on ne lui donne pas.
:::

:::recap refs=P3,K17/1 kp=IA-202.C1:panne titre="Trouver l'étape"
:::

## Moins d'inventions, pas zéro {#S5}

:::classer ref=K21 kp=IA-202.C1:limites titre="Trois phrases, une page"
Toutes citent la page 12. Relis le passage chaque fois.
:::

:::carte ref=K22 kp=IA-202.C1:limites titre="Savoir se taire"
Le refus se programme.
:::

:::carte ref=K26 kp=IA-202.C1:limites titre="La coupe d'hier"
Les mots se ressemblent. Le sujet, non.
:::

:::exemple ref=K24/3 kp=IA-202.C1:limites pourquoi_apres=1 titre="Le taux d'ajout"
50 réponses relues, 4 avec une phrase sans source.
--- etape but="Quelle part ?" ---
$4 \div 50 = 0.08$.
--- etape but="En pourcentage" ---
8 % des réponses ajoutent quelque chose.
:::

:::carte ref=K23 kp=IA-202.C1:limites titre="Les silences manqués"
Certaines questions n'avaient aucune réponse chez toi.
:::

:::piege ref=K25 kp=IA-202.C1:limites confiance=oui titre="Il cite, donc c'est vrai"
Une page, un numéro, un ton sûr.
--- apres ---
Que fait un bon programme ? Il affiche **le passage lui-même** sous la réponse. Tu compares en trois secondes, sans ouvrir le document.
:::

:::recap refs=P4,K24/1 kp=IA-202.C1:limites titre="Ce qui dépasse"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-202.C1:chaine titre="Une phrase, un client"
La personne en face n'est pas informaticienne.
--- apres ---
Le nom technique viendra ensuite, si on te le demande : **RAG**, de l'anglais *retrieval-augmented generation*, « générer en s'aidant d'une recherche ».
:::

:::predire ref=K28 kp=IA-202.C1:panne titre="Une fois sur quatre"
Le client attend un plan, pas une excuse.
--- apres ---
Prépare la suite : « et si c'est la recherche ? » **Tu auras trois leviers**, un par chapitre à venir : le découpage, les mots, le sens.
:::

:::carte ref=K29 kp=IA-202.C1:limites titre="La promesse tentante"
Dire oui ferait plaisir à tout le monde.
:::

:::piege ref=K30 kp=IA-202.C1:passages confiance=oui titre="Le document qui donne des ordres"
La phrase est cachée au milieu d'un rapport.
--- apres ---
Qui peut déposer un document chez toi ? Si c'est n'importe qui, **un passage piégé finira par arriver**. Donne au modèle le droit de lire, jamais celui d'agir seul.
:::

:::recap refs=K17/2,K11/2 kp=IA-202.C1:panne titre="Avant de promettre"
:::
