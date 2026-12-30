## Huit sur dix {#S1}

:::mission ref=K01 kp=IA-201.C2:demander retour=S2 titre="La même note, trois fois"
Un humain lit sans effort. Ton programme, lui, attend un nombre.
--- apres ---
Un programme ne devine pas. Tu fixes donc **un format**, tu lis avec prudence, tu contrôles chaque champ, et tu sais quoi faire quand ça rate.
:::

:::predire ref=K02 kp=IA-201.C2:valider titre="Un client de 230 ans"
Tout est bien rangé, bien ponctué.
--- apres ---
Garde ces trois questions pour tout le chapitre : est-ce **lisible** ? est-ce **possible** ? est-ce **vrai** ?
:::

## Demander un format {#S2}

:::carte ref=K06 kp=IA-201.C2:demander titre="La bonne commande"
Trois demandes pour le même livre.
:::

:::estompe ref=K22 kp=IA-201.C2:demander montrer=0 titre="Ta fiche de cours"
**L'idée** : pense à ce que ton programme fera de chaque champ.
--- etape but="Le titre" ---
Des mots, un seul.
--- etape but="Les notions" ---
Il y en a plusieurs.
--- etape but="La durée" ---
Tu voudras en faire la somme.
:::

:::carte ref=K26 kp=IA-201.C2:demander titre="Trois mots pour dire moyen"
Impossible à trier. Comment l'éviter ?
:::

:::exemple ref=K23/3 kp=IA-201.C2:demander pourquoi_apres=1 titre="Trois champs bavards"
Chaque nom pèse 4 jetons, chaque valeur 36.
--- etape but="Un champ" ---
$4 + 36 = 40$ jetons.
--- etape but="La fiche" ---
$3 \times 40 = 120$ jetons.
:::

:::carte ref=K24 kp=IA-201.C2:demander titre="La date qui n'existe pas"
Le champ est obligatoire. Le document n'aide pas.
:::

:::piege ref=K07 kp=IA-201.C2:demander confiance=oui titre="« Je l'ai demandé »"
La consigne est claire. Les cent premiers essais ont marché.
--- apres ---
Et le mode « format garanti » de certains services ? **Utilise-le** quand il existe : il tient la forme. Les valeurs, elles, restent à contrôler.
:::

:::recap refs=P1,K23/1 kp=IA-201.C2:demander titre="Champs et jetons"
:::

## Lire sans planter {#S3}

:::classer ref=K03 kp=IA-201.C2:lire titre="Du JSON, ou presque ?"
Regarde les accolades et les guillemets.
:::

:::carte ref=K04 kp=IA-201.C2:lire titre="Le filet"
Une mauvaise réponse ne doit pas arrêter les cent suivantes.
:::

:::carte ref=K11 kp=IA-201.C2:lire titre="Le modèle poli"
Il ajoute une petite phrase. Il en ajoute souvent.
:::

:::carte ref=K14 kp=IA-201.C2:lire titre="Garder le milieu"
Deux recherches, une depuis chaque bout.
:::

:::carte ref=K20 kp=IA-201.C2:lire titre="12 et 3"
Les guillemets changent tout.
:::

:::recap refs=P2 kp=IA-201.C2:lire titre="Après la lecture"
:::

## Contrôler chaque champ {#S4}

:::estompe ref=K09 kp=IA-201.C2:valider montrer=0 titre="Trois défauts dans une fiche"
**L'idée** : un champ, une règle, une raison de refuser.
--- etape but="Le titre" ---
Présent, et pourtant…
--- etape but="Les pages" ---
Regarde les guillemets.
--- etape but="La note" ---
Compare aux bornes.
:::

:::carte ref=K10 kp=IA-201.C2:valider titre="Le contrôleur"
Le type, puis la valeur.
:::

:::carte ref=K19 kp=IA-201.C2:valider titre="Zéro n'est pas rien"
Une note de zéro est une vraie note.
:::

:::exemple ref=K08/3 kp=IA-201.C2:valider pourquoi_apres=1 titre="Mille réponses, deux filtres"
2 % illisibles, puis 80 fiches refusées.
--- etape but="Le premier filtre" ---
Il reste 98 % de 1 000, soit 980.
--- etape but="Le deuxième" ---
$980 - 80 = 900$ fiches enregistrées.
:::

:::classer ref=K12 kp=IA-201.C2:valider figure=niveaux titre="Qui voit quoi ?"
Trois niveaux de contrôle, du moins cher au plus cher.
:::

:::piege ref=K25 kp=IA-201.C2:valider confiance=oui titre="Tout est vert"
Mille fiches, aucun refus. Tu peux dormir ?
--- apres ---
Combien de fiches comparer ? Quelques dizaines, **tirées au hasard**, donnent déjà une idée du taux d'erreur. Un module entier t'apprend à le mesurer.
:::

:::recap refs=P3,K08/1 kp=IA-201.C2:valider titre="Combien en reste-t-il ?"
:::

## Réessayer, puis refuser {#S5}

:::carte ref=K05 kp=IA-201.C2:refuser titre="La chaîne complète"
Du modèle à la base de données.
:::

:::manipuler ref=K21 kp=IA-201.C2:refuser modele=fonction famille=affine m=12 p=0 x=0 x_min=0 x_max=12 x_pas=0.5 y_min=0 y_max=150 nom_x="heures" nom_y="fiches relues" niveau=90 sans=formule,racines masquer=antecedent titre="Le prix d'un refus"
Quelqu'un reprend chaque fiche refusée. Avance les heures.
:::

:::estompe ref=K15 kp=IA-201.C2:refuser montrer=0 titre="Deux essais, pas plus"
**L'idée** : chaque réponse a une sortie prévue.
--- etape but="Un premier échec" ---
Il reste un essai.
--- etape but="Un deuxième échec" ---
Il n'en reste plus.
--- etape but="Une réussite" ---
Rien ne la retient.
:::

:::carte ref=K17 kp=IA-201.C2:refuser titre="La deuxième demande"
Ne relance pas les mêmes dés.
:::

:::exemple ref=K13/3 kp=IA-201.C2:refuser pourquoi_apres=1 titre="2 500 documents, 4 % de refus"
Tu redemandes une fois.
--- etape but="Ceux qui repassent" ---
$2500 \times 4 \div 100 = 100$.
--- etape but="Tous les appels" ---
$2500 + 100 = 2600$.
:::

:::carte ref=K16 kp=IA-201.C2:refuser titre="Rater à chaque fois"
Les chances se multiplient.
:::

:::piege ref=K18 kp=IA-201.C2:refuser confiance=oui titre="Jusqu'à ce que ça marche"
Une boucle simple, trois lignes, et tu vas te coucher.
--- apres ---
Quelle limite choisir ? **Deux ou trois essais** suffisent en général. Au-delà, le problème vient du document ou de ta demande.
:::

:::recap refs=P4,K13/1 kp=IA-201.C2:refuser titre="Le coût des refus"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-201.C2:valider titre="Le modèle et la base"
Une question d'architecture, posée simplement.
--- apres ---
Ajoute un détail qui rassure : **chaque refus garde sa raison**. On peut alors rejouer, compter et corriger.
:::

:::predire ref=K28 kp=IA-201.C2:refuser titre="Les 2 % qui restent"
On regarde si tu caches les échecs.
--- apres ---
Donne toujours **le nombre de refus à côté du nombre de réussites**. Un résultat sans ses échecs n'est pas un résultat.
:::

:::carte ref=K29 kp=IA-201.C2:lire titre="Le raccourci dangereux"
Une ligne, très pratique, à refuser.
:::

:::piege ref=K30 kp=IA-201.C2:demander confiance=oui titre="Vingt-cinq champs"
« On ne sait jamais, ça pourrait servir. »
--- apres ---
Comment trancher en réunion ? Demande, pour chaque champ : **« quelle décision change grâce à lui ? »** Sans réponse, il sort.
:::

:::recap refs=K08/2,K16/2 kp=IA-201.C2:refuser titre="Avant de lancer mille appels"
:::
