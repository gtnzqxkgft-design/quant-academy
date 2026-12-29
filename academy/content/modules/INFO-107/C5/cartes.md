## Six cents lignes {#S1}

:::mission ref=K01 kp=INFO-107.C5:decouper retour=S6 titre="Un seul fichier pour tout"
Le calcul est bon. Peux-tu l'emporter ?
--- apres ---
Un projet se découpe en pièces : lire, calculer, afficher, vérifier. Chaque pièce doit pouvoir servir seule.
:::

:::predire ref=K03 kp=INFO-107.C5:decouper titre="Rendre, puis afficher"
Deux fonctions qui n'affichent rien.
--- apres ---
Une fonction de calcul **rend** son résultat. C'est l'appelant qui décide de l'afficher, de le tester ou de le réutiliser.
:::

## Un fichier, un rôle {#S2}

:::classer ref=K02 kp=INFO-107.C5:decouper titre="Où ranger cette ligne ?"
Un calcul, une vérification, un affichage.
:::

:::estompe ref=K04 kp=INFO-107.C5:decouper montrer=2 titre="Calculer ici, écrire là"
**L'idée** : le calcul ne sait rien de la façon dont on l'écrira.
--- etape but="Le calcul" ---
`moyenne` rend un nombre.
--- etape but="L'appel" ---
`phrase` demande ce nombre.
--- etape but="Le texte" ---
Le nom, deux points, un chiffre après la virgule.
:::

:::carte ref=K06 kp=INFO-107.C5:decouper lire=def-module titre="Qui connaît qui ?"
Deux fichiers qui s'appellent l'un l'autre.
:::

:::piege ref=K05 kp=INFO-107.C5:decouper confiance=oui titre="Un nom déjà pris"
Un fichier qui s'appelle `random.py`.
--- apres ---
Python regarde d'abord dans ton dossier : ton fichier cache le sien.
:::

:::recap refs=P1,K07/1 kp=INFO-107.C5:decouper titre="Compter les fichiers"
:::

## Le calcul d'abord {#S3}

:::carte ref=K08 kp=INFO-107.C5:coeur lire=def-coeur titre="Par où commencer ?"
Un projet de planètes, cinq étapes.
:::

:::carte ref=K10 kp=INFO-107.C5:coeur titre="Des exemples à la main"
Avant la première ligne de code.
:::

:::estompe ref=K09 kp=INFO-107.C5:coeur montrer=2 titre="L'année d'une planète"
**L'idée** : une petite classe, un calcul, un exemple connu.
--- etape but="Ce qu'elle retient" ---
Un nom et une distance.
--- etape but="Ce qu'elle sait faire" ---
Répondre à la question « combien dure ton année ? ».
--- etape but="Le calcul" ---
La distance, puissance 1,5.
:::

:::carte ref=K11 kp=INFO-107.C5:coeur titre="La plus lente"
Un système contient des planètes.
:::

:::piege ref=K12 kp=INFO-107.C5:coeur confiance=oui titre="Une distance négative"
Une donnée impossible frappe à la porte.
--- apres ---
On refuse à l'entrée : aucune planète impossible n'existe alors dans le programme.
:::

:::recap refs=P2,K14/1 kp=INFO-107.C5:coeur titre="Avancer par petits bouts"
:::

## Lancer, importer, lire {#S4}

:::predire ref=K15 kp=INFO-107.C5:lancer titre="Une ligne étrange"
Deux traits, deux fois.
--- apres ---
`__name__` vaut `'__main__'` pour le fichier que l'on lance, et lui seul.
:::

:::piege ref=K16 kp=INFO-107.C5:lancer confiance=oui titre="Importer, est-ce lancer ?"
Un test importe le fichier de lancement.
--- apres ---
Importer exécute tout le fichier. La ligne `if __name__ == '__main__':` protège le lancement.
:::

:::carte ref=K31 kp=INFO-107.C5:lancer titre="Dans quel ordre ?"
Cinq lignes mélangées.
:::

:::carte ref=K17 kp=INFO-107.C5:lancer lire=def-lancer titre="Un vrai fichier"
Un titre, des données, une ligne vide.
:::

:::classer ref=K19 kp=INFO-107.C5:lancer titre="Dedans ou dehors ?"
Ce qui change, ce qui ne change pas.
:::

:::recap refs=P3,K20/1 kp=INFO-107.C5:lancer titre="Ce qui a été lu"
:::

## Finir et livrer {#S5}

:::predire ref=K21 kp=INFO-107.C5:livrer titre="La première minute"
Ton ami ouvre le dossier.
--- apres ---
Un fichier `README` répond à trois questions : quoi, comment, et que doit-on voir.
:::

:::classer ref=K22 kp=INFO-107.C5:livrer titre="Chez toi, cela marche"
Trois oublis classiques.
:::

:::piege ref=K23 kp=INFO-107.C5:livrer confiance=oui titre="Ranger sans casser"
Une fonction de 80 lignes à découper.
--- apres ---
Les tests d'abord, le rangement ensuite.
:::

:::exemple ref=K26/1 kp=INFO-107.C5:livrer pourquoi_apres=1 titre="Combien de temps ?"
Tu prévois 6 heures. Tes derniers projets : 1, 2 et 3 fois le temps prévu.
--- etape but="Le facteur moyen" ---
$(1 + 2 + 3) \div 3 = 2$.
--- etape but="La prévision" ---
$6 \times 2 = 12$ heures.
:::

:::carte ref=K24 kp=INFO-107.C5:livrer titre="Du texte au résumé"
Toutes les pièces, ensemble.
:::

:::recap refs=P4,K25 kp=INFO-107.C5:livrer titre="Une idée de plus ?"
:::

## Comme un quant {#S6}

:::carte ref=K27 kp=INFO-107.C5:livrer figure=pieces titre="Quel fichier toucher ?"
Trois demandes, quatre pièces.
:::

:::carte ref=K29 kp=INFO-107.C5:livrer titre="Un rapport qui se refait"
Les réglages voyagent avec le résultat.
:::

:::carte ref=K28 kp=INFO-107.C5:livrer titre="12 %, puis 9 %"
Le même programme, trois mois plus tard.
:::

:::carte ref=K18 kp=INFO-107.C5:lancer titre="Un message utile"
Une virgule de trop dans le fichier.
:::

:::recap refs=K13,K30 kp=INFO-107.C5:livrer titre="Prêt à montrer"
:::
