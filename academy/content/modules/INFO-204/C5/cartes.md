## Un seul prix {#S1}

:::mission ref=K01 kp=INFO-204.C5:limites retour=S4 titre="Un seul prix"
Trois lettres à la place d'un rendement. Le rapport part dans une heure.
--- apres ---
**Une seule valeur manquante suffit à tout perdre, sans un message.** Un bon programme vérifie ce qui entre, et une bonne méthode retrouve la ligne en douze essais.
:::

:::predire ref=K02 kp=INFO-204.C5:corriger titre="« C'est réparé »"
L'erreur rouge a disparu de l'écran.
--- apres ---
**Cacher n'est pas corriger.** Corriger, c'est supprimer la cause, et laisser derrière soi un test qui crierait si elle revenait.
:::

## Refaire l'erreur {#S2}

:::exemple ref=K03/3 kp=INFO-204.C5:reproduire pourquoi_apres=1 titre="Dix essais sans rien"
Une erreur sur vingt lancements, en moyenne. Dix essais, aucun problème.
--- etape but="Ce que l'on attendait" ---
$10 / 20 = 0{,}5$ erreur.
--- etape but="Ce que cela prouve" ---
Presque rien : même sans correction, on n'aurait sans doute rien vu. Il faut une façon sûre de la refaire.
:::

:::carte ref=K04 kp=INFO-204.C5:reproduire titre="« Ça ne marche pas »"
Un message de quatre mots, un vendredi soir.
:::

:::carte ref=K06 kp=INFO-204.C5:reproduire titre="Le second appel"
Cinq lignes, sans aucune erreur à l'écran.
:::

:::estompe ref=K07 kp=INFO-204.C5:reproduire montrer=2 titre="A-t-elle touché à l'entrée ?"
**L'idée** : on photographie l'entrée, on lance, on compare.
--- etape but="Le lancement" ---
La fonction travaille sur `x`.
--- etape but="La comparaison" ---
`x` a-t-il changé ?
--- etape but="La photo" ---
Une vraie copie, prise avant.
:::

:::carte ref=K05 kp=INFO-204.C5:reproduire titre="Une fois sur dix"
Elle se cache dès que tu regardes.
:::

:::piege ref=K08 kp=INFO-204.C5:reproduire confiance=oui titre="« Elle a disparu »"
Une semaine sans la revoir. Tout le monde l'a oubliée.
--- apres ---
Que mettre dans le journal ? **L'heure, l'entrée, la version, et le résultat.** Quatre informations, et la prochaine fois, tu pourras la refaire.
:::

:::recap refs=P1,K03/1 kp=INFO-204.C5:reproduire titre="Refaire l'erreur"
:::

## Couper le problème en deux {#S3}

:::exemple ref=K09/3 kp=INFO-204.C5:isoler pourquoi_apres=1 titre="Quatre mille lignes"
4 096 lignes, une seule fausse.
--- etape but="Le premier essai" ---
Il en innocente 2 048.
--- etape but="La suite" ---
$2^{12} = 4\,096$ : douze essais. Relire ligne par ligne prendrait la nuit.
:::

:::classer ref=K10 kp=INFO-204.C5:isoler titre="Où est l'erreur ?"
Trois étapes, et un contrôle entre chacune.
:::

:::manipuler modele=fonction famille=exponentielle ref=K13 kp=INFO-204.C5:isoler titre="La moitié, encore" u0=800 taux=-0.5 x=0 x_min=0 x_max=6 x_pas=1 y_min=0 y_max=900 nom_x="essais" nom_y="lignes suspectes" niveau=100 sans=formule masquer=antecedent
Ajoute des essais. Quand reste-t-il cent lignes ?
--- apres ---
**Les premiers essais font presque tout le travail.** Couper en deux marche sur un fichier, sur les étapes d'un calcul, et sur l'histoire d'un projet.
:::

:::estompe ref=K12 kp=INFO-204.C5:isoler montrer=2 titre="Le coupable"
**L'idée** : on garde toujours la moitié malade.
--- etape but="La coupe" ---
Le milieu de la liste.
--- etape but="La fin" ---
On s'arrête quand il ne reste qu'un élément.
--- etape but="La question" ---
La première moitié est-elle malade ?
:::

:::carte ref=K11 kp=INFO-204.C5:isoler titre="Seize fois trop"
Ce nombre n'est pas là par hasard.
:::

:::piege ref=K14 kp=INFO-204.C5:isoler confiance=oui titre="« Ça marche »"
Quatre fichiers modifiés, un grand sourire.
--- apres ---
Comment en sortir ? **Reviens en arrière, et remets les changements un par un.** Celui qui fait passer le test est le bon. Les autres doivent se justifier seuls.
:::

:::recap refs=P2,K09/1 kp=INFO-204.C5:isoler titre="Couper en deux"
:::

## Les cas limites {#S4}

:::exemple ref=K15/3 kp=INFO-204.C5:limites pourquoi_apres=1 titre="Un seul prix"
Une action vient d'entrer en bourse. Elle a un seul prix.
--- etape but="Les rendements" ---
$1 - 1 = 0$ rendement.
--- etape but="La suite" ---
La moyenne divise par zéro. Un bord ne casse pas toujours là où on le crée : ici, l'erreur apparaît deux fonctions plus loin.
:::

:::classer ref=K16 kp=INFO-204.C5:limites titre="Que se passe-t-il ?"
Trois entrées, trois destins.
:::

:::carte ref=K17 kp=INFO-204.C5:limites titre="Pas un nombre"
Une valeur qui ne se reconnaît pas elle-même.
:::

:::carte ref=K18 kp=INFO-204.C5:limites titre="Le tri"
On garde tout, sauf ce qui n'est pas un nombre.
:::

:::carte ref=K19 kp=INFO-204.C5:limites titre="Compter les poteaux"
Une clôture, et toujours un poteau de plus.
:::

:::carte ref=K20 kp=INFO-204.C5:limites lire=def-limite titre="Dix millions"
La même fonction, une autre échelle.
:::

:::piege ref=K21 kp=INFO-204.C5:limites confiance=oui titre="« Zéro à la place »"
Le tableau n'a plus de trous. Il est même assez joli.
--- apres ---
Et recopier le prix de la veille ? **Parfois acceptable, à condition de le dire** : le rendement du jour devient nul, et le risque paraît plus petit qu'il n'est.
:::

:::recap refs=P3,K15/1 kp=INFO-204.C5:limites titre="Les bords"
:::

## Corriger, puis garder {#S5}

:::exemple ref=K22/3 kp=INFO-204.C5:corriger pourquoi_apres=1 titre="Dix copies"
La même formule, collée dans dix fichiers.
--- etape but="Ce qui est corrigé" ---
Un endroit sur dix.
--- etape but="Ce qui reste" ---
$9 / 10 = 90$ %. Mets la formule dans une seule fonction, teste-la une fois, et appelle-la partout.
:::

:::carte ref=K23 kp=INFO-204.C5:corriger titre="Dans l'ordre"
Cinq gestes, toujours les mêmes.
:::

:::estompe ref=K24 kp=INFO-204.C5:corriger montrer=0 titre="Un taux nul, deux durées"
**L'idée** : avec un taux nul, un prix d'obligation se calcule de tête.
--- etape but="Le cas le plus court" ---
Combien fallait-il ?
--- etape but="Un second cas" ---
Le manque a-t-il grandi ?
--- etape but="La cause" ---
Quelle erreur donne toujours le même manque ?
:::

:::carte ref=K25 kp=INFO-204.C5:corriger titre="Un test utile"
Rouge avant, vert après.
:::

:::piege ref=K26 kp=INFO-204.C5:corriger confiance=oui titre="« Le test passe »"
Une ligne de plus, et la barre est verte.
--- apres ---
Comment l'attraper en relecture ? **Cherche les nombres du test dans le code.** Une fonction n'a aucune raison de connaître les réponses de son examen.
:::

:::recap refs=P4,K22/1 kp=INFO-204.C5:corriger titre="Corriger"
:::

## Comme un quant {#S6}

:::predire ref=K27 kp=INFO-204.C5:isoler titre="« Une erreur difficile »"
Il pose son stylo. Il veut une histoire vraie.
--- apres ---
Prépare la tienne ce soir : une erreur de tes exercices suffit. **Quatre phrases** : ce que l'on voyait, comment tu as coupé, la cause, le test ajouté.
:::

:::predire ref=K28 kp=INFO-204.C5:limites titre="« Quels cas limites ? »"
La fonction tient en trois lignes. La liste, un peu plus.
--- apres ---
Range-les par famille, à voix haute : **la taille, la valeur, l'ordre, le format**. On oublie moins avec quatre tiroirs qu'avec une longue liste.
:::

:::carte ref=K29 kp=INFO-204.C5:corriger titre="« C'est fini ? »"
Tu viens de poser le crayon.
:::

:::carte ref=K30 kp=INFO-204.C5:reproduire titre="« Chez vous, c'est juste »"
Deux écrans, deux nombres différents.
:::

:::recap refs=K03/2,K15/2 kp=INFO-204.C5:reproduire titre="Avant de partir"
:::
