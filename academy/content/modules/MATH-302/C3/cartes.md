## Un million de pixels {#S1}

:::mission ref=K01 kp=MATH-302.C3:compresser retour=S6 titre="Un million de pixels"
Tu dois envoyer cette photo avec une très mauvaise connexion.
--- apres ---
Toute table de nombres est une somme de couches, rangées de la plus importante à la moins importante. On garde les premières, et l'on connaît exactement l'erreur.
:::

:::predire ref=K02 kp=MATH-302.C3:etirer figure=cercle titre="Que devient le cercle ?"
Chaque flèche part du centre, et mesure 1.
--- apres ---
Ses deux demi-axes portent un nom : les **valeurs singulières** de la matrice.
:::

## Le cercle s'étire {#S2}

:::carte ref=K04/1 kp=MATH-302.C3:etirer titre="Tourner et étirer"
Une matrice peut faire les deux à la fois.
:::

:::carte ref=K03/1 kp=MATH-302.C3:etirer lire=def-sing figure=ellipse-sing titre="Le plus grand étirement"
Le demi-axe le plus long mesure $\sigma_1$, le plus court $\sigma_2$.
:::

:::piege ref=K05 kp=MATH-302.C3:etirer confiance=oui titre="Et les valeurs propres ?"
Tu sais déjà calculer 2 et −2. Est-ce la réponse ?
--- apres ---
Une valeur propre cherche une flèche qui **garde** sa direction. Une valeur singulière cherche la flèche qui **s'allonge** le plus.
:::

:::carte ref=K30/1 kp=MATH-302.C3:etirer titre="Un cercle plus grand"
Change le rayon de départ : que devient l'arrivée ?
:::

:::recap refs=P1,K03/2 kp=MATH-302.C3:etirer titre="Le plus long demi-axe"
:::

## Les calculer {#S3}

:::carte ref=K08 kp=MATH-302.C3:calculer lire=prop-calcul titre="Un détour utile"
On connaît déjà les matrices symétriques. On s'y ramène.
:::

:::estompe ref=K06 kp=MATH-302.C3:calculer montrer=0 titre="Du début à la fin"
**L'idée** : multiplier les colonnes entre elles, puis lire les valeurs propres.
--- etape but="La diagonale" ---
$2 \times 2 + (-1) \times (-1) = 5$.
--- etape but="À côté" ---
$2 \times 1 + (-1) \times (-2) = 4$.
--- etape but="La racine" ---
$\sqrt{5 + 4} = 3$.
:::

:::carte ref=K31 kp=MATH-302.C3:calculer lire=prop-svd titre="D'où, et vers où ?"
Une direction de départ, une direction d'arrivée, un étirement.
:::

:::carte ref=K07/1 kp=MATH-302.C3:calculer titre="La racine, à la fin"
$A^{T}A$ est déjà calculée pour toi.
:::

:::classer ref=K18 kp=MATH-302.C3:calculer titre="Propres ou singulières ?"
Trois phrases, deux familles de nombres.
:::

:::recap refs=P2,K07/2,K09/1 kp=MATH-302.C3:calculer titre="Racines et déterminant"
:::

## Une colonne, une ligne {#S4}

:::predire ref=K10 kp=MATH-302.C3:rang titre="Neuf cases, combien d'idées ?"
Regarde comment chaque ligne se déduit de la première.
--- apres ---
Neuf nombres écrits, une seule idée. C'est une table de **rang 1** : une couche.
:::

:::carte ref=K11/1 kp=MATH-302.C3:rang lire=def-couche titre="Fabriquer une couche"
Colonne d'abord, ligne ensuite : le résultat est une table.
:::

:::carte ref=K12/1 kp=MATH-302.C3:rang titre="Le nombre qui manque"
Une seule valeur garde les lignes proportionnelles.
:::

:::carte ref=K28 kp=MATH-302.C3:rang titre="Trois lignes, combien de nouveautés ?"
Compte ce qui ne se déduit pas du reste.
:::

:::carte ref=K13 kp=MATH-302.C3:rang lire=prop-somme titre="Une somme de couches"
Voici la découverte centrale de ce chapitre.
:::

:::recap refs=P3,K12/2 kp=MATH-302.C3:rang titre="Combien de couches ?"
:::

## Garder l'essentiel {#S5}

:::estompe ref=K16 kp=MATH-302.C3:approcher montrer=0 titre="Deux couches, une matrice"
**L'idée** : reconstruire $A$ en deux fois, puis oublier la seconde.
--- etape but="La grosse couche" ---
$4 \times \frac{1}{2} = 2$, partout.
--- etape but="La petite couche" ---
1 et −1, en damier.
--- etape but="L'erreur" ---
C'est la couche jetée : elle étire de 2, au plus.
:::

:::carte ref=K14/1 kp=MATH-302.C3:approcher lire=prop-approche titre="Le prix de l'oubli"
Avant même de jeter, on connaît l'erreur.
:::

:::manipuler modele=fonction famille=exponentielle u0=100 taux=-0.5 x=0 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=120 niveau=10 nom_x="couches" nom_y="erreur" sans=formule masquer=antecedent lettre=n ref=K20 kp=MATH-302.C3:approcher titre="Une couche de plus"
Ajoute les couches une à une.
--- apres ---
Chaque couche coûte autant à noter que la précédente, mais elle rapporte moins. On s'arrête donc vite.
:::

:::exemple ref=K15/1 kp=MATH-302.C3:approcher pourquoi_apres=1 titre="Compter l'énergie"
Une matrice a pour valeurs singulières 4 et 2.
--- etape but="Les énergies" ---
$4^2 = 16$ et $2^2 = 4$.
--- etape but="Le total" ---
20.
--- etape but="La part gardée" ---
$16 \div 20 = 80$ % avec une seule couche.
:::

:::piege ref=K17 kp=MATH-302.C3:approcher confiance=oui titre="Faire encore mieux ?"
Même nombre de couches, mais choisies autrement.
--- apres ---
Quand tu gardes les premières couches, tu peux arrêter de chercher : c'est la meilleure réponse possible.
:::

:::recap refs=P4,K15/2 kp=MATH-302.C3:approcher titre="Erreur et énergie"
:::

## Compresser {#S6}

:::carte ref=K19/1 kp=MATH-302.C3:compresser titre="Le prix d'une photo"
Tu peux maintenant vérifier la réponse de la mission.
:::

:::piege ref=K21 kp=MATH-302.C3:compresser confiance=oui titre="Une image de neige"
Un vieil écran sans signal : des points au hasard.
--- apres ---
La vitesse à laquelle les valeurs singulières chutent mesure l'**ordre** caché dans une table.
:::

:::predire ref=K22 kp=MATH-302.C3:compresser titre="Personne n'a tout vu"
Personne ne les a programmées. Elles sortent du calcul.
--- apres ---
La même idée sert à analyser des textes, des gènes, et des marchés.
:::

:::recap refs=P5,K19/2 kp=MATH-302.C3:compresser titre="Une colonne, une ligne, un nombre"
:::

## Comme un quant {#S7}

:::carte ref=K26 kp=MATH-302.C3:compresser titre="Cinq cents actions, trois couches"
Que reste-t-il quand on enlève l'essentiel ?
:::

:::carte ref=K24 kp=MATH-302.C3:approcher titre="Où s'arrêter ?"
La question que l'on se pose devant de vraies données.
:::

:::carte ref=K23 kp=MATH-302.C3:calculer titre="Trois lignes, deux colonnes"
Elle n'a pas de valeurs propres. Elle a pourtant des étirements.
:::

:::carte ref=K25 kp=MATH-302.C3:etirer titre="Un signe qui disparaît"
Une question courte, souvent ratée en entretien.
:::

:::carte ref=K29/1 kp=MATH-302.C3:approcher titre="L'erreur totale"
Cette fois, toutes les couches jetées comptent.
:::

:::carte ref=K27/1 kp=MATH-302.C3:calculer titre="À la main"
Une matrice sans symétrie, choisie avec soin.
:::

:::recap refs=K27/2,K29/2,K09/2 kp=MATH-302.C3:calculer titre="Trois calculs d'entretien"
:::
