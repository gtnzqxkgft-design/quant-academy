## La feuille de corrections {#S1}

:::mission ref=K01 kp=IA-501.C3:corriger retour=S3 titre="La feuille de corrections"
L'auteur a changé d'avis. L'imprimeur, lui, a déjà livré.
--- apres ---
**On ne touche pas au livre, on ajoute une feuille.** Un grand modèle se corrige ainsi : ses poids restent gelés, et l'on apprend à côté une petite table. Cette idée s'appelle LoRA.
:::

:::predire ref=K02 kp=IA-501.C3:servir titre="Vingt tons"
Une seule machine, et vingt contrats à signer.
--- apres ---
**Un seul gros modèle, vingt petites feuilles.** On glisse la bonne à chaque demande. C'est ce qui a rendu l'ajustement abordable.
:::

## Compter les nombres {#S2}

:::exemple ref=K03/3 kp=IA-501.C3:compter figure=correction pourquoi_apres=1 titre="Deux tables étroites"
Une table de 600 sur 400. Une correction de rang 8.
--- etape but="A et B" ---
$8 \times 600 = 4\,800$, et $8 \times 400 = 3\,200$.
--- etape but="En tout" ---
8 000 nombres, au lieu de 240 000. Trente fois moins. Et A × B retrouve la taille de la grande table : on peut l'ajouter.
:::

:::carte ref=K05 kp=IA-501.C3:compter titre="La bonne taille"
Deux tables maigres, un produit bien plus grand.
:::

:::estompe ref=K04 kp=IA-501.C3:compter montrer=0 titre="Une vraie couche"
**L'idée** : un produit d'un côté, une somme de l'autre.
--- etape but="La grande table" ---
Lignes fois colonnes.
--- etape but="La correction" ---
Le rang, fois la somme.
--- etape but="Le rapport" ---
Attention : des millions, puis des milliers.
:::

:::carte ref=K06 kp=IA-501.C3:compter titre="Le gain, en code"
Une fonction à garder pour toutes tes couches.
:::

:::carte ref=K07 kp=IA-501.C3:compter titre="Le point où l'on perd"
Et si la correction devenait trop grosse ?
:::

:::piege ref=K08 kp=IA-501.C3:compter confiance=oui titre="« Donc 250 fois moins bon »"
Le raisonnement a l'air honnête.
--- apres ---
Quand a-t-il un peu raison ? **Quand tout doit changer.** Une langue inconnue, un métier entier : la feuille devient trop petite. On monte le rang, ou on ajuste tout.
:::

:::recap refs=P1,K03/1 kp=IA-501.C3:compter titre="Le compte"
:::

## Corriger sans toucher {#S3}

:::exemple ref=K10/3 kp=IA-501.C3:corriger pourquoi_apres=1 titre="Une couche d'un seul nombre"
W vaut 4. A vaut 3, B vaut −1. L'entrée vaut 2.
--- etape but="La correction" ---
$3 \times (-1) = -3$.
--- etape but="La sortie" ---
$(4 - 3) \times 2 = 2$, au lieu de 8. W n'a pas bougé. Retire A et B, et tu retrouves 8, exactement.
:::

:::carte ref=K09 kp=IA-501.C3:corriger lire=prop-zero titre="Le premier jour"
Rien n'a encore été appris.
:::

:::estompe ref=K11 kp=IA-501.C3:corriger montrer=2 titre="La couche corrigée"
**L'idée** : l'entrée prend deux chemins, puis on additionne.
--- etape but="Préparer l'entrée" ---
Une liste devient un tableau.
--- etape but="Rendre une liste" ---
Le dernier geste, pour l'affichage.
--- etape but="Les deux chemins" ---
Par W, et par A puis B.
:::

:::carte ref=K12 kp=IA-501.C3:corriger titre="Les gestes, dans l'ordre"
Le grand modèle dort. Presque tout est prêt.
:::

:::piege ref=K14 kp=IA-501.C3:corriger confiance=oui titre="« C'est plus sûr »"
Deux tables à zéro. Tout est propre.
--- apres ---
Comment le verrais-tu sur l'écran ? **Une courbe d'erreur toute plate, dès le premier pas.** Une courbe qui descend trop lentement a une autre cause.
:::

:::carte ref=K13 kp=IA-501.C3:corriger titre="Deux parenthèses"
Le même résultat, deux factures.
:::

:::carte ref=K15 kp=IA-501.C3:corriger titre="Fondre la feuille"
Le livre est réimprimé, une fois pour toutes.
:::

:::recap refs=P2,K10/1 kp=IA-501.C3:corriger titre="La correction"
:::

## Choisir le rang {#S4}

:::exemple ref=K16/3 kp=IA-501.C3:rang pourquoi_apres=1 titre="Une colonne fois une ligne"
La colonne : 4 puis 5. La ligne : 2 puis 3.
--- etape but="La première ligne" ---
$4 \times 2 = 8$ et $4 \times 3 = 12$.
--- etape but="La seconde" ---
$5 \times 2 = 10$ et $5 \times 3 = 15$. Quatre nombres, mais une seule idée : les deux lignes ont la même direction. Voilà une table de rang 1.
:::

:::carte ref=K17 kp=IA-501.C3:rang titre="Une seule direction"
Pose ton doigt sur la seconde ligne.
:::

:::classer ref=K18 kp=IA-501.C3:rang titre="Petit, grand, ou stop ?"
Trois projets, un seul après-midi.
:::

:::manipuler modele=fonction famille=affine ref=K19 kp=IA-501.C3:rang titre="Le budget de la machine" m=0.5 p=1 x=2 x_min=0 x_max=16 x_pas=1 y_min=0 y_max=9.5 nom_x="rang" nom_y="millions" niveau=6 sans=formule,racines masquer=antecedent
Monte le rang. Quand la machine est-elle pleine ?
--- apres ---
**Le rang se paie en mémoire et en récitation.** La machine fixe un maximum. Les exemples mis de côté, eux, disent où s'arrêter avant.
:::

:::carte ref=K20 kp=IA-501.C3:rang titre="Au bout du compte"
Tout le monde a un avis. Personne n'a mesuré.
:::

:::piege ref=K21 kp=IA-501.C3:rang confiance=oui titre="« Plus c'est grand… »"
Rang 128, cent exemples.
--- apres ---
Quel signe surveiller ? **L'écart entre les exemples vus et les autres.** S'il grandit avec le rang, redescends.
:::

:::recap refs=P3,K16/1 kp=IA-501.C3:rang titre="Le rang"
:::

## Un modèle, vingt métiers {#S5}

:::exemple ref=K22/3 kp=IA-501.C3:servir pourquoi_apres=1 titre="Le calcul de mémoire"
Un modèle de 24 Go, 20 clients, 0,2 Go chacun.
--- etape but="Les corrections" ---
$20 \times 0{,}2 = 4$ Go.
--- etape but="En tout" ---
28 Go, au lieu de 480. Un client de plus coûte 0,2 Go. C'est ce prix-là qui rend le service rentable.
:::

:::classer ref=K24 kp=IA-501.C3:servir titre="Fondue, ou à part ?"
Trois services, trois besoins.
:::

:::carte ref=K23 kp=IA-501.C3:servir titre="Nouvelle version"
Une bonne nouvelle, et une mauvaise.
:::

:::carte ref=K25 kp=IA-501.C3:servir titre="Un tout petit fichier"
Où le ranges-tu, ce soir ?
:::

:::piege ref=K26 kp=IA-501.C3:servir confiance=oui titre="« Ça marche chez vous »"
Une pièce jointe, et un pouce levé.
--- apres ---
Que joins-tu avec le fichier ? **Le nom et la version du modèle, le rang, la date, et le score sur ton test.** Sans cela, personne ne saura s'en servir dans six mois.
:::

:::recap refs=P4,K22/1 kp=IA-501.C3:servir titre="Le service"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-501.C3:compter titre="« LoRA, en deux phrases ? »"
Le chronomètre est lancé.
--- apres ---
Un chiffre rend la réponse solide : **« Pour une table de 4 000 sur 4 000, un rang 8 fait 250 fois moins de nombres. »** Tu sais le recalculer au tableau.
:::

:::predire ref=K28 kp=IA-501.C3:corriger titre="« Pourquoi B ? »"
Il a souri en posant la question.
--- apres ---
Écris les deux pentes : **celle de A contient B, celle de B contient A.** Avec cela, tu réponds à toutes les variantes.
:::

:::carte ref=K29 kp=IA-501.C3:rang titre="« Quel rang ? »"
Un seul mot ne suffira pas.
:::

:::carte ref=K30 kp=IA-501.C3:servir titre="« Vingt clients ? »"
Le directeur technique compte déjà les machines.
:::

:::recap refs=K03/2,K22/2 kp=IA-501.C3:compter titre="Avant de partir"
:::
