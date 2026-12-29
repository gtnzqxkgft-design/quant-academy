## Dix mille ordres, et des doublons {#S1}

:::mission ref=K01 kp=INFO-103.C2:doublons retour=S4 titre="Dix mille ordres, et des doublons"
Certains ordres sont partis deux fois. Combien y en a-t-il vraiment ?
--- apres ---
Python a un objet qui refuse les doublons : l'ensemble. Bien choisir où l'on range ses données évite des dizaines de lignes.
:::

:::predire ref=K02 kp=INFO-103.C2:deballer titre="L'échange en une ligne"
Deux noms, deux valeurs, une virgule.
--- apres ---
Dans beaucoup de langages, il faut une troisième variable. En Python, la virgule suffit.
:::

## Plusieurs valeurs d'un coup {#S2}

:::exemple ref=K06/1 kp=INFO-103.C2:deballer pourquoi_apres=1 titre="Déballer une paire"
`q, p = (4, 25)`. Que vaut `q * p` ?
--- etape but="Déballer" ---
`q` reçoit 4, `p` reçoit 25.
--- etape but="Calculer" ---
$4 \times 25 = 100$.
:::

:::carte ref=K03 kp=INFO-103.C2:deballer titre="Deux réponses à la fois"
Une fonction, un appel, deux résultats.
:::

:::carte ref=K04 kp=INFO-103.C2:deballer lire=def-tuple titre="À toi de renvoyer deux valeurs"
Une seule ligne à compléter.
:::

:::classer ref=K05 kp=INFO-103.C2:deballer titre="Lire un tuple"
Un élément, ou une longueur ?
:::

:::estompe ref=K07 kp=INFO-103.C2:deballer montrer=2 titre="Le gain de toutes les opérations"
**L'idée** : une paire par opération, un total qui grandit.
--- etape but="Partir de zéro" ---
`s = 0` : rien n'est encore gagné.
--- etape but="Additionner" ---
À chaque tour, `s` augmente de `v - a`.
--- etape but="Déballer dans la boucle" ---
La boucle donne un nom à chaque nombre de la paire.
:::

:::recap refs=P1,K29/1 kp=INFO-103.C2:deballer titre="Première et seconde valeur"
:::

## Ce qui ne change plus {#S3}

:::predire ref=K08 kp=INFO-103.C2:fige titre="Modifier un ordre envoyé"
Un tuple, une nouvelle valeur.
--- apres ---
Une liste est un tableau blanc. Un tuple est gravé.
:::

:::classer ref=K09 kp=INFO-103.C2:fige titre="Liste ou tuple ?"
Demande-toi si cela doit changer.
:::

:::piege ref=K10 kp=INFO-103.C2:fige confiance=oui titre="Une virgule de trop ?"
Deux lignes presque identiques.
--- apres ---
Cette virgule oubliée est une erreur classique, même chez les professionnels.
:::

:::carte ref=K11 kp=INFO-103.C2:fige titre="Trier des paires"
Par quoi Python commence-t-il ?
:::

:::carte ref=K31/1 kp=INFO-103.C2:fige titre="Coller deux tuples"
`t` ne bouge pas. `u` est un nouveau tuple.
:::

:::recap refs=P2,K31/2 kp=INFO-103.C2:fige titre="Ancien et nouveau"
:::

## Chaque valeur une seule fois {#S4}

:::predire ref=K12 kp=INFO-103.C2:doublons titre="Trois fois le même nombre"
On range une liste dans un ensemble.
--- apres ---
C'est la même idée qu'en mathématiques : un élément est dedans, ou il n'y est pas.
:::

:::carte ref=K14 kp=INFO-103.C2:doublons lire=def-ensemble titre="Compter sans doublon"
La réponse à la mission, écrite par toi.
:::

:::exemple ref=K13/1 kp=INFO-103.C2:doublons pourquoi_apres=1 titre="Combien en reste-t-il ?"
Une liste a 12 éléments, dont 3 répètent une valeur déjà vue.
--- etape but="Ce que l'ensemble jette" ---
Les 3 répétitions.
--- etape but="Ce qu'il garde" ---
$12 - 3 = 9$ valeurs.
:::

:::estompe ref=K15 kp=INFO-103.C2:doublons montrer=2 titre="Y a-t-il un doublon ?"
**L'idée** : comparer la longueur avant, et après.
--- etape but="Avant" ---
`len(l)` compte tout.
--- etape but="Après" ---
`d` compte les valeurs différentes.
--- etape but="Comparer" ---
S'il manque quelque chose, il y avait un doublon.
:::

:::piege ref=K16 kp=INFO-103.C2:doublons confiance=oui titre="Et l'ordre ?"
Trois nombres entrent dans un ensemble.
--- apres ---
Sur ta machine, l'ordre semblera peut-être régulier. Un autre jour, il changera.
:::

:::carte ref=K25 kp=INFO-103.C2:doublons titre="L'ensemble vide"
Un petit piège d'écriture.
:::

:::carte ref=K26 kp=INFO-103.C2:doublons titre="Remets en ordre"
Fabriquer, ajouter, compter.
:::

:::recap refs=P3,K13/2 kp=INFO-103.C2:doublons titre="Valeurs différentes"
:::

## Comparer deux ensembles {#S5}

:::predire ref=K17 kp=INFO-103.C2:comparer titre="Des deux côtés"
Un nouveau signe : `&`.
--- apres ---
Une seule opération remplace une boucle, une condition et une liste.
:::

:::classer ref=K18 kp=INFO-103.C2:comparer figure=deux-cercles titre="Et, ou, sans"
Trois signes, trois morceaux du dessin.
:::

:::carte ref=K19 kp=INFO-103.C2:comparer lire=prop-operations titre="Qui sort de l'indice ?"
L'ancienne liste, et la nouvelle.
:::

:::carte ref=K20/1 kp=INFO-103.C2:comparer titre="La taille de la réunion"
Attention aux éléments communs.
:::

:::carte ref=K21 kp=INFO-103.C2:comparer titre="Est-il dedans ?"
Regarde bien les lettres.
:::

:::recap refs=P4,K20/2 kp=INFO-103.C2:comparer titre="Communs et réunis"
:::

## Comme un quant {#S6}

:::carte ref=K22 kp=INFO-103.C2:doublons titre="Cent mille recherches"
Le choix du rangement change la vitesse.
:::

:::carte ref=K30 kp=INFO-103.C2:comparer titre="Compter le travail"
Deux programmes justes, et pourtant…
:::

:::carte ref=K24 kp=INFO-103.C2:doublons titre="L'ordre envoyé deux fois"
Se souvenir de ce que l'on a déjà vu.
:::

:::piege ref=K23 kp=INFO-103.C2:doublons confiance=oui titre="Dans la boîte"
Tout n'entre pas dans un ensemble.
--- apres ---
C'est une raison de plus d'aimer les tuples : ils entrent partout.
:::

:::carte ref=K27 kp=INFO-103.C2:comparer titre="Changer de portefeuille"
De l'ancien au nouveau, sans rien oublier.
:::

:::carte ref=K28 kp=INFO-103.C2:deballer titre="Une stratégie en deux nombres"
Ce qu'elle rapporte, et ce qu'elle fait subir.
:::

:::recap refs=K29/2,K13/3 kp=INFO-103.C2:deballer titre="Deux comptes rapides"
:::
