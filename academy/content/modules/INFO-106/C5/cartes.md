## Le même fichier, deux résultats {#S1}

:::mission ref=K01 kp=INFO-106.C5:refaire retour=S4 titre="Le même fichier, deux résultats"
Tu jures que tout marchait hier soir.
--- apres ---
Une analyse vaut quelque chose si une autre personne retrouve le **même résultat** en la relançant.
:::

:::predire ref=K02 kp=INFO-106.C5:refaire figure=carnet titre="Trois cellules, quatre clics"
Le carnet se souvient de tout ce que tu as lancé.
--- apres ---
Un **carnet** garde ses variables en mémoire. L'ordre des clics compte plus que l'ordre de la page.
:::

## Des données propres {#S2}

:::predire ref=K03 kp=INFO-106.C5:lire titre="Un trou dans le fichier"
Que faire d'un jour vide ?
--- apres ---
On commence toujours par les données : dates, doublons, trous, valeurs étranges.
:::

:::estompe ref=K04 kp=INFO-106.C5:lire montrer=0 titre="Lundi, mercredi, mardi"
**L'idée** : le même calcul, avec et sans remettre les jours dans l'ordre.
--- etape but="Mardi" ---
Quel jour le précède ?
--- etape but="Mercredi" ---
Même question.
--- etape but="Sans ranger" ---
La deuxième ligne du fichier suit la première.
:::

:::carte ref=K05 kp=INFO-106.C5:lire titre="Ranger d'abord"
Une seule ligne protège tout le reste.
:::

:::piege ref=K06 kp=INFO-106.C5:lire confiance=oui titre="Fois dix, puis divisé par dix"
Un vrai mouvement, ou une faute de frappe ?
--- apres ---
Peut-on corriger une donnée ? Oui, si on vérifie ailleurs et si on l'écrit.
:::

:::carte ref=K07 kp=INFO-106.C5:lire titre="Une action coupée en trois"
Personne n'a perdu les deux tiers de son argent.
:::

:::recap refs=P1,K08/1 kp=INFO-106.C5:lire titre="Avec le dividende"
:::

## Une fonction pour toutes les actions {#S3}

:::predire ref=K09 kp=INFO-106.C5:resume titre="Cinquante copies"
Une erreur, recopiée partout.
--- apres ---
Une **fonction** : écrite une fois, testée une fois, utilisée partout.
:::

:::estompe ref=K10 kp=INFO-106.C5:resume montrer=0 titre="Sous l'eau"
**L'idée** : la perte de celui qui a acheté au pire moment.
--- etape but="Le plus haut" ---
Regarde en arrière.
--- etape but="La perte" ---
Par rapport à ce plus haut.
--- etape but="Le mois suivant" ---
Le plus haut n'a pas bougé.
:::

:::carte ref=K11 kp=INFO-106.C5:resume titre="La pire perte"
Que garde-t-on en mémoire d'un jour à l'autre ?
:::

:::piege ref=K13 kp=INFO-106.C5:resume confiance=oui titre="Afficher ou rendre"
L'écran n'est pas une variable.
--- apres ---
Que peut-on faire d'un nombre affiché ? Le lire, c'est tout. Avec `return`, on le réutilise.
:::

:::carte ref=K12 kp=INFO-106.C5:resume titre="Un outil, plusieurs actions"
Du plus grand malheur au plus petit.
:::

:::recap refs=P2,K30/1 kp=INFO-106.C5:resume titre="Depuis le plus haut"
:::

## Le même résultat, chez tout le monde {#S4}

:::predire ref=K15 kp=INFO-106.C5:refaire titre="Un hasard qui se répète"
On veut du hasard, mais toujours le même.
--- apres ---
La **graine** fixe la suite des tirages.
:::

:::estompe ref=K16 kp=INFO-106.C5:refaire montrer=0 titre="A, B, B, C"
**L'idée** : ce que la mémoire garde, et ce qu'elle oublie.
--- etape but="Dans l'ordre" ---
Une fois chaque cellule.
--- etape but="Un clic de trop" ---
B retire encore une ligne.
--- etape but="Après un redémarrage" ---
La mémoire est vide.
:::

:::carte ref=K17 kp=INFO-106.C5:refaire titre="Deux fois les mêmes tirages"
Le générateur part d'un nombre que tu choisis.
:::

:::exemple ref=K19/2 kp=INFO-106.C5:refaire pourquoi_apres=1 titre="Une cellule de trop"
Cellule 1 : `x = 7`. Cellule 2 : `x = x + 5`. On lance 1, 2, 2.
--- etape but="Le premier lancement" ---
$7 + 5 = 12$.
--- etape but="Le second" ---
$12 + 5 = 17$ : la cellule repart de la valeur en mémoire.
:::

:::piege ref=K18 kp=INFO-106.C5:refaire confiance=oui titre="La graine qui gagne"
Onze graines perdent, une gagne.
--- apres ---
Reproductible veut-il dire honnête ? Non : il faut aussi dire tout ce qu'on a essayé.
:::

:::recap refs=P3,K19/1 kp=INFO-106.C5:refaire titre="Compter les clics"
:::

## Un rapport qui se lit {#S5}

:::predire ref=K20 kp=INFO-106.C5:rapport titre="Dix secondes"
Que retiendra-t-elle ?
--- apres ---
D'abord la **réponse**, puis le graphique, puis les limites.
:::

:::classer ref=K22 kp=INFO-106.C5:rapport titre="Trois questions d'un client"
Un graphique répond à une question.
:::

:::carte ref=K21 kp=INFO-106.C5:rapport titre="La courbe des pertes"
Elle touche zéro à chaque nouveau plus haut.
:::

:::estompe ref=K24 kp=INFO-106.C5:rapport montrer=0 titre="Vingt pour cent par an ?"
**L'idée** : du total à l'année, puis face à l'indice.
--- etape but="Le total" ---
Du départ à l'arrivée.
--- etape but="Par an" ---
Deux années qui se multiplient.
--- etape but="L'indice" ---
Deux fois 10 %, mais pas 20 %.
:::

:::manipuler ref=K26 kp=INFO-106.C5:rapport modele=fonction famille=exponentielle u0=100 taux=0.08 x=0 x_min=0 x_max=15 x_pas=1 niveau=200 nom_x="années" nom_y="total" unite_y=€ lettre=t sans=formule masquer=antecedent titre="Doubler à 8 %"
Avance, année par année.
:::

:::piege ref=K23 kp=INFO-106.C5:rapport confiance=oui titre="« 18 % par an »"
Aurais-tu tenu dix ans ?
--- apres ---
Un rendement suffit-il ? Jamais sans la pire perte, et sans l'indice à côté.
:::

:::recap refs=P4,K25/1 kp=INFO-106.C5:rapport titre="Deux ans, un taux"
:::

## Comme un quant {#S6}

:::carte ref=K27 kp=INFO-106.C5:lire lire=def-outil titre="Du fichier au rapport"
Quelle erreur coulerait jusqu'en bas ?
:::

:::carte ref=K14 kp=INFO-106.C5:refaire titre="Le même appel, deux réponses"
Où la fonction va-t-elle chercher `seuil` ?
:::

:::carte ref=K28 kp=INFO-106.C5:resume titre="Avant les 300 actions"
Un programme faux tourne très bien.
:::

:::carte ref=K29 kp=INFO-106.C5:resume titre="Un cas facile"
Tu connais déjà la réponse.
:::

:::recap refs=K30/2,K30/3 kp=INFO-106.C5:resume titre="Deux chutes"
:::
