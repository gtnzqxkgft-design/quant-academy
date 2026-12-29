## Deux portefeuilles qui se mélangent {#S1}

:::mission ref=K01 kp=INFO-107.C1:partage retour=S6 titre="Un achat, deux portefeuilles"
Le programme tourne, sans erreur.
--- apres ---
Deux objets peuvent partager sans le vouloir la même liste. Ce chapitre montre qui possède quoi, et comment donner à chacun la sienne.
:::

:::predire ref=K02 kp=INFO-107.C1:creer titre="Deux comptes"
Un moule, deux objets.
--- apres ---
Chaque appel `Compte(…)` fabrique un objet, avec ses propres valeurs.
:::

## Un moule, des objets {#S2}

:::classer ref=K03 kp=INFO-107.C1:creer figure=moule titre="Le nom de chaque morceau"
Le moule, ce qui en sort, ce qu'il retient.
:::

:::estompe ref=K04 kp=INFO-107.C1:creer montrer=2 titre="Écrire un constructeur"
**L'idée** : `__init__` reçoit des valeurs et les range dans l'objet.
--- etape but="Recevoir" ---
Le nom et la somme arrivent entre parenthèses.
--- etape but="Le nom" ---
`self.nom = nom` : l'objet retient son titulaire.
--- etape but="Le solde" ---
La même chose, pour la somme.
:::

:::carte ref=K05 kp=INFO-107.C1:creer lire=def-classe titre="Du moule à l'affichage"
Six lignes mélangées.
:::

:::piege ref=K06 kp=INFO-107.C1:creer confiance=oui titre="Le mot oublié"
Une ligne presque juste.
--- apres ---
Sans `self.`, la valeur reste dans le constructeur et disparaît avec lui.
:::

:::recap refs=P1,K29/1 kp=INFO-107.C1:creer titre="Compter les objets"
:::

## Des méthodes {#S3}

:::predire ref=K08 kp=INFO-107.C1:agir titre="Deux dépôts"
Le même objet, deux appels.
--- apres ---
Un objet garde son **état** d'un appel à l'autre. C'est ce qui le distingue d'une fonction.
:::

:::carte ref=K07 kp=INFO-107.C1:agir lire=def-methode titre="Qui est self ?"
Un appel, deux valeurs reçues.
:::

:::classer ref=K09 kp=INFO-107.C1:agir titre="Changer ou répondre"
Trois méthodes d'un portefeuille.
:::

:::carte ref=K10 kp=INFO-107.C1:agir titre="La valeur d'une ligne"
L'objet connaît son nombre de titres et son prix.
:::

:::piege ref=K11 kp=INFO-107.C1:agir confiance=oui titre="Ce que rend un dépôt"
Le solde a bien changé.
--- apres ---
Une méthode qui change l'objet rend souvent `None`. Pour lire le résultat, on regarde l'attribut.
:::

:::exemple ref=K13/1 kp=INFO-107.C1:agir pourquoi_apres=1 titre="Suivre un objet pas à pas"
Un compte à 30 €, deux dépôts de 10 €, un retrait de 5 €.
--- etape but="Premier dépôt" ---
Le solde passe à 40 €.
--- etape but="Second dépôt" ---
On repart de 40 € : 50 €.
--- etape but="Le retrait" ---
$50 - 5 = 45$ €.
:::

:::carte ref=K12 kp=INFO-107.C1:agir titre="Refuser un retrait"
La règle est dans l'objet.
:::

:::recap refs=P2 kp=INFO-107.C1:agir titre="L'état change"
:::

## Un objet, plusieurs noms {#S4}

:::predire ref=K14 kp=INFO-107.C1:partage titre="Un second nom"
`b = a`, puis un dépôt.
--- apres ---
`b = a` ne copie rien : les deux noms désignent le même objet.
:::

:::classer ref=K15 kp=INFO-107.C1:partage figure=noms titre="Combien d'objets ?"
Cherche les parenthèses.
:::

:::estompe ref=K16 kp=INFO-107.C1:partage montrer=2 titre="À chacun sa liste"
**L'idée** : la liste doit être fabriquée **pendant** la création de chaque panier.
--- etape but="Ajouter" ---
La méthode range un titre dans la liste de l'objet.
--- etape but="Deux paniers" ---
On les remplit l'un après l'autre.
--- etape but="La liste" ---
Où l'écrire, pour en avoir une par panier ?
:::

:::piege ref=K17 kp=INFO-107.C1:partage confiance=oui titre="La liste par défaut"
Une écriture très répandue.
--- apres ---
Une liste par défaut est fabriquée une fois pour toutes. On écrit `None`, puis on crée la liste dans le constructeur.
:::

:::recap refs=P3,K18/1 kp=INFO-107.C1:partage titre="Quel compte change ?"
:::

## Quand écrire une classe {#S5}

:::predire ref=K19 kp=INFO-107.C1:choisir titre="Une faute de frappe"
Un compte, rangé dans un dictionnaire.
--- apres ---
Un dictionnaire accepte tout. Une classe place les règles à côté des données.
:::

:::classer ref=K20 kp=INFO-107.C1:choisir titre="Tuple, dictionnaire ou classe ?"
Le plus simple qui suffit.
:::

:::carte ref=K23 kp=INFO-107.C1:choisir lire=met-classe titre="Par où commencer ?"
Cinq étapes, un seul bon ordre.
:::

:::carte ref=K21 kp=INFO-107.C1:choisir titre="Une position"
Des achats à des prix différents.
:::

:::piege ref=K22 kp=INFO-107.C1:choisir confiance=oui titre="Passer par la fenêtre"
La méthode refuse. L'attribut, lui…
--- apres ---
Python ne verrouille rien. Un `_` devant un nom demande de passer par les méthodes.
:::

:::recap refs=P4,K30/1 kp=INFO-107.C1:choisir titre="Le prix moyen"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=INFO-107.C1:choisir titre="Un petit simulateur"
De l'argent, des titres, des achats.
:::

:::carte ref=K26 kp=INFO-107.C1:partage titre="8 % ou 21 % ?"
Deux tests à la suite.
:::

:::carte ref=K27 kp=INFO-107.C1:partage titre="Dans la classe, ou dans l'objet"
Un même nom à deux endroits.
:::

:::carte ref=K28 kp=INFO-107.C1:choisir titre="900 lignes"
Une classe qui fait tout.
:::

:::recap refs=K24/1 kp=INFO-107.C1:creer titre="À chacun ses attributs"
:::
