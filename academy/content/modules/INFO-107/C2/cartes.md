## L'ordre sans nom {#S1}

:::mission ref=K01 kp=INFO-107.C2:montrer retour=S6 titre="Un refus dans le journal"
Une ligne, et aucune information.
--- apres ---
Un objet ne se présente pas tout seul. Des méthodes **spéciales** disent à Python comment l'afficher, le comparer, l'additionner.
:::

:::predire ref=K02 kp=INFO-107.C2:montrer titre="Une action se présente"
Une méthode de plus dans la classe.
--- apres ---
`print(a)` appelle `a.__repr__()` et affiche le texte rendu.
:::

## Un objet qui se présente {#S2}

:::estompe ref=K04 kp=INFO-107.C2:montrer montrer=2 titre="Le nom et le prix"
**L'idée** : rendre un texte court qui permet de reconnaître l'objet.
--- etape but="Les données" ---
L'action retient son nom et son prix.
--- etape but="Les lire" ---
On les récupère avec `self`.
--- etape but="Le texte" ---
Le nom, une espace, le prix, puis le signe €.
:::

:::carte ref=K06 kp=INFO-107.C2:montrer lire=def-repr titre="Que mettre dedans ?"
Un ordre et ses 2 000 cours.
:::

:::piege ref=K05 kp=INFO-107.C2:montrer confiance=oui titre="Afficher n'est pas rendre"
Un `print` à la place d'un `return`.
--- apres ---
`__repr__` rend un texte, et c'est `print` qui l'affiche.
:::

:::recap refs=P1,K07/1 kp=INFO-107.C2:montrer titre="Qui appelle qui ?"
:::

## Égaux, ou le même {#S3}

:::predire ref=K08 kp=INFO-107.C2:egal figure=pareils titre="Deux points jumeaux"
La même valeur, deux objets.
--- apres ---
Sans `__eq__`, Python compare les objets eux-mêmes, pas ce qu'ils contiennent.
:::

:::carte ref=K09 kp=INFO-107.C2:egal lire=def-eq titre="Définir l'égalité"
Deux billets, une valeur.
:::

:::classer ref=K10 kp=INFO-107.C2:egal titre="Autant, ou le même ?"
Trois questions, trois écritures.
:::

:::carte ref=K29 kp=INFO-107.C2:egal titre="Chercher dans une liste"
Un billet neuf, une vieille liste.
:::

:::piege ref=K11 kp=INFO-107.C2:egal confiance=oui titre="Un billet et un mot"
On compare un objet à tout autre chose.
--- apres ---
Avant de lire `b.c`, on vérifie que `b` est de la bonne classe, avec `isinstance`.
:::

:::recap refs=P2,K13/1 kp=INFO-107.C2:egal titre="Compter les égaux"
:::

## Donner un sens aux opérateurs {#S4}

:::classer ref=K03 kp=INFO-107.C2:operer titre="La méthode derrière le signe"
Une écriture, une méthode.
:::

:::predire ref=K16 kp=INFO-107.C2:operer titre="Réunir deux paniers"
Un `+`, puis un `len`.
--- apres ---
`a + b` appelle `a.__add__(b)`, qui fabrique un nouvel objet.
:::

:::estompe ref=K17 kp=INFO-107.C2:operer montrer=2 titre="Trier des ordres"
**L'idée** : dire quand un ordre passe avant un autre, et laisser `sort` travailler.
--- etape but="Les ordres" ---
Un nom et un prix.
--- etape but="Le tri" ---
`t.sort()` pose beaucoup de questions « avant ? ».
--- etape but="La réponse" ---
Comparer les deux prix.
:::

:::piege ref=K18 kp=INFO-107.C2:operer confiance=oui titre="Une addition qui abîme"
Deux lignes au lieu d'une.
--- apres ---
Une addition ne touche pas à ses deux côtés. On fabrique un nouvel objet et on le rend.
:::

:::carte ref=K12 kp=INFO-107.C2:operer titre="sum ne veut pas"
L'addition marche, la somme échoue.
:::

:::recap refs=P3,K20/1 kp=INFO-107.C2:operer titre="La taille d'une réunion"
:::

## La classe en trois lignes {#S5}

:::carte ref=K21 kp=INFO-107.C2:courte lire=def-dataclass titre="Moins à écrire"
Une ligne au-dessus de la classe.
:::

:::predire ref=K22 kp=INFO-107.C2:courte titre="Deux points, encore"
Cette fois, avec une dataclass.
--- apres ---
Une dataclass compare tous ses champs. Aucune méthode à écrire.
:::

:::classer ref=K24 kp=INFO-107.C2:courte titre="Quelle forme ?"
Un ordre, un compte, un couple.
:::

:::carte ref=K23 kp=INFO-107.C2:courte titre="Changer sans modifier"
Une ligne figée, un nouveau prix.
:::

:::piege ref=K25 kp=INFO-107.C2:courte confiance=oui titre="La liste vide, encore"
Le même piège qu'au chapitre 1.
--- apres ---
`dc.field(default_factory=list)` fabrique une liste neuve pour chaque objet.
:::

:::exemple ref=K27/1 kp=INFO-107.C2:courte pourquoi_apres=1 titre="Compter ce que l'on n'écrit plus"
3 classes de 4 champs.
--- etape but="Une classe" ---
Quatre lignes `self.x = x`.
--- etape but="Les trois" ---
$3 \times 4 = 12$ lignes.
:::

:::recap refs=P4 kp=INFO-107.C2:courte titre="Trois champs"
:::

## Comme un quant {#S6}

:::carte ref=K19 kp=INFO-107.C2:operer titre="Des euros et des dollars"
Une addition qui doit refuser.
:::

:::carte ref=K26 kp=INFO-107.C2:courte titre="Un ordre envoyé"
Pourquoi le figer ?
:::

:::carte ref=K28 kp=INFO-107.C2:egal titre="Trente centimes"
Deux chemins, un même montant.
:::

:::carte ref=K14 kp=INFO-107.C2:egal titre="Plus d'empreinte"
Une méthode ajoutée, un ensemble cassé.
:::

:::recap refs=K15,K30/1 kp=INFO-107.C2:operer titre="Avant de continuer"
:::
