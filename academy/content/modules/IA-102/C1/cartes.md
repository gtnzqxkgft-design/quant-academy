## Trois essais réussis, et une panne {#S1}

:::mission ref=K01 kp=IA-102.C1:limites retour=S3 titre="La fonction qui marchait"
Le code est court, lisible, et l'IA l'a écrit en cinq secondes.
--- apres ---
L'IA a respecté ta demande. **Ta demande ne parlait pas de la liste vide.** Une consigne solide dit ce qui entre, ce qui sort, et ce qui se passe aux bords.
:::

:::predire ref=K02 kp=IA-102.C1:limites titre="Un arrondi tout simple"
Un mot que tout le monde comprend. Presque.
--- apres ---
Un mot courant peut cacher **deux règles**. Dès que le résultat compte, écris la règle, ou donne l'exemple qui la montre.
:::

## Le contrat {#S2}

:::estompe ref=K03 kp=IA-102.C1:contrat montrer=0 figure=contrat titre="Ce qui entre, ce qui sort"
**L'idée** : une fonction est une boîte. Le contrat décrit ses deux côtés.
--- etape but="Ce qui entre" ---
Lis les parenthèses.
--- etape but="Ce qui sort" ---
Lis ce qui suit « renvoie ».
--- etape but="Un exemple" ---
15 % de 200, retirés.
:::

:::carte ref=K04 kp=IA-102.C1:contrat titre="Le contrat en code"
Tout est déjà décidé : il reste une ligne.
:::

:::classer ref=K05 kp=IA-102.C1:contrat titre="Entrée, sortie, interdit"
Range chaque morceau de la consigne.
:::

:::exemple ref=K06/3 kp=IA-102.C1:contrat pourquoi_apres=1 titre="300 € et 5 %"
Le contrat dit : prix hors taxe, puis taux en %.
--- etape but="La taxe" ---
$300 \times 5 \div 100 = 15$ €.
--- etape but="Ce que la fonction renvoie" ---
$300 + 15 = 315$ €.
:::

:::carte ref=K08 kp=IA-102.C1:contrat titre="Afficher n'est pas renvoyer"
Lis le code comme Python : ligne par ligne.
:::

:::piege ref=K07 kp=IA-102.C1:contrat confiance=oui titre="Propre, efficace, professionnel"
La demande la plus fréquente de toutes.
--- apres ---
Par quoi remplacer ces mots ? Par **une mesure** : « moins d'une seconde pour 10 000 factures ». Là, tu peux vérifier.
:::

:::recap refs=P1,K06/1 kp=IA-102.C1:contrat titre="Lire un contrat"
:::

## Les bords {#S3}

:::estompe ref=K09 kp=IA-102.C1:limites montrer=0 titre="Trois listes pour une moyenne"
**L'idée** : essayer le cas banal, puis le plus petit, puis le vide.
--- etape but="Le cas banal" ---
Trois éléments.
--- etape but="Le plus petit" ---
Un seul élément.
--- etape but="Le vide" ---
Zéro élément.
:::

:::carte ref=K10 kp=IA-102.C1:limites titre="Décider pour la liste vide"
Une ligne de consigne, deux lignes de code.
:::

:::carte ref=K11 kp=IA-102.C1:limites titre="Autour de 25 ans"
Tu n'as que deux essais. Choisis-les bien.
:::

:::exemple ref=K12/1 kp=IA-102.C1:limites pourquoi_apres=1 titre="Pile 50 €"
Livraison offerte à partir de 50 €, sinon 6 €.
--- etape but="Le seuil est-il atteint ?" ---
« À partir de 50 » : 50 compte.
--- etape but="Le total" ---
50 €, sans livraison.
:::

:::carte ref=K13 kp=IA-102.C1:limites titre="Du banal au dangereux"
Une fonction, quatre essais.
:::

:::piege ref=K14 kp=IA-102.C1:limites confiance=oui titre="Trois essais, trois réussites"
Le vert partout. On livre ?
--- apres ---
Quels essais ajouter ? **Vide, un seul, énorme, négatif, mal écrit.** Cinq mots à garder près du clavier.
:::

:::recap refs=P2,K12/2 kp=IA-102.C1:limites titre="Juste au seuil"
:::

## L'exemple qui départage {#S4}

:::estompe ref=K15 kp=IA-102.C1:exemples montrer=0 figure=lectures titre="Deux lectures d'un même mot"
**L'idée** : chercher un exemple où les deux lectures se séparent.
--- etape but="Première liste" ---
La moyenne de 1, 2, 3.
--- etape but="Deuxième liste" ---
La moyenne de 1, 2, 9.
--- etape but="Le bon exemple" ---
Où la moyenne et le centre diffèrent-ils ?
:::

:::carte ref=K16 kp=IA-102.C1:exemples titre="Respecter l'exemple"
Un seul exemple, choisi pour enlever deux doutes.
:::

:::exemple ref=K17/3 kp=IA-102.C1:exemples pourquoi_apres=1 titre="Prévu 200, réel 160"
La consigne : réel moins prévu.
--- etape but="L'ordre" ---
Le réel vient en premier.
--- etape but="Le résultat" ---
$160 - 200 = -40$.
:::

:::predire ref=K18 kp=IA-102.C1:exemples titre="Un seul panier pour trancher"
Trois paniers. Un seul sépare les deux règles.
--- apres ---
C'est la même idée que le cas limite : **les règles se séparent aux bords**. Un essai loin du bord ne dit rien.
:::

:::piege ref=K19 kp=IA-102.C1:exemples confiance=oui titre="Le texte contre l'exemple"
Vingt pour cent, écrit de deux façons.
--- apres ---
Comment l'éviter ? Relis ta consigne en **calculant toi-même l'exemple**. S'il ne tombe pas juste, l'IA ne pourra pas faire mieux.
:::

:::recap refs=P3,K17/1 kp=IA-102.C1:exemples titre="Le bon exemple"
:::

## Un morceau à la fois {#S5}

:::manipuler ref=K20 kp=IA-102.C1:decouper modele=fonction famille=exponentielle u0=100 taux=-0.02 x=0 x_min=0 x_max=60 x_pas=1 y_min=0 y_max=105 nom_x="lignes de code" nom_y="tout est juste (%)" niveau=50 sans=formule masquer=antecedent lettre=n titre="Quand le programme s'allonge"
Une ligne presque toujours juste. Et cinquante lignes ?
:::

:::estompe ref=K21 kp=IA-102.C1:decouper montrer=0 titre="Deux fonctions, puis trois"
**L'idée** : pour que tout soit juste, chaque morceau doit l'être.
--- etape but="Deux morceaux" ---
90 % de 90 %.
--- etape but="Trois morceaux" ---
Encore 90 % du résultat.
--- etape but="La décision" ---
Où veux-tu chercher l'erreur ?
:::

:::carte ref=K22 kp=IA-102.C1:decouper titre="Compter les morceaux"
Une phrase, et plusieurs verbes.
:::

:::carte ref=K24 kp=IA-102.C1:decouper titre="Une brique sur l'autre"
Le premier morceau est sûr. Sers-t'en.
:::

:::exemple ref=K26/2 kp=IA-102.C1:decouper pourquoi_apres=1 titre="120 lignes à relire"
À 4 lignes par minute.
--- etape but="La durée" ---
$120 \div 4 = 30$ minutes.
--- etape but="La décision" ---
Deux fois trop long : demande deux morceaux.
:::

:::piege ref=K25 kp=IA-102.C1:decouper confiance=oui titre="Deux cents lignes d'un coup"
Tout y est, même ce que tu n'as pas demandé.
--- apres ---
Et si tu veux garder ce code ? Demande-lui **la liste des fonctions et leurs contrats**, puis essaie-les une par une.
:::

:::recap refs=P4,K26/1 kp=IA-102.C1:decouper titre="Petit, puis suivant"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-102.C1:contrat titre="Du code avec une IA"
La question arrive dans presque tous les métiers de la donnée.
--- apres ---
Garde **un vrai exemple** en tête : ta consigne, le cas limite oublié, et l'essai qui l'a montré.
:::

:::carte ref=K28 kp=IA-102.C1:exemples titre="Trier par importance"
Un mot de la consigne en cache trois.
:::

:::carte ref=K29 kp=IA-102.C1:decouper titre="Pourquoi découper"
On te teste sur ta méthode.
:::

:::carte ref=K23 kp=IA-102.C1:decouper titre="Le plan de travail"
Raconte-le dans l'ordre.
:::

:::piege ref=K30 kp=IA-102.C1:decouper confiance=oui titre="Qui a écrit ce code ?"
La question est posée avec le sourire.
--- apres ---
Et la question d'après ? **« Expliquez-moi cette ligne. »** Ne montre jamais un code dont tu ne sais pas expliquer chaque ligne.
:::

:::travail duree=40 titre="Ton outil, sur une page"
Choisis un petit outil utile pour toi, à lancer dans un terminal. N'écris aucun code : écris seulement ses contrats.
--- grille ---
- Le résultat final tient en une phrase, avec un exemple de ce qui s'affiche.
- L'outil est découpé en trois à cinq morceaux.
- Chaque morceau a ses entrées, sa sortie et ses unités.
- Chaque morceau a deux cas limites, avec la réponse attendue.
- Au moins un exemple départage deux lectures possibles.
--- apres ---
C'est la première page du projet de ce module. Au chapitre suivant, tu reliras le code que l'IA propose pour elle.
:::

:::recap refs=K06/2,K17/2 kp=IA-102.C1:contrat titre="Avant de demander"
:::
