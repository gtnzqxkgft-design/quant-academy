## Une flèche par colis {#S1}

:::mission ref=K01 kp=MATH-108.C5:injective-surjective retour=S5 figure=code-court titre="Trois chiffres au lieu de douze"
Le livreur en a assez de taper des numéros à rallonge. Sa trouvaille : ne garder que la fin. La responsable du dépôt a $1\,200$ colis en rayon, et une minute pour dire oui ou non.
--- apres ---
La responsable signera, ou pas, à la fin. Avant, elle a une soirée à passer : des colis, des casiers, une averse, deux équipes et trois camions.
:::

:::predire ref=K02 kp=MATH-108.C5:application figure=quatre-plans titre="Le livreur hésite"
$18$ h. Quatre plans de rangement sont affichés au mur. Avant d'en choisir un, mets-toi à la place de celui qui porte les colis : a-t-il de quoi hésiter ?
--- apres ---
Tu viens de juger les flèches qui **partent**. Celles qui arrivent, deux au même casier ou aucune, n'ont gêné personne. Pas encore.
:::

:::carte ref=K03 kp=MATH-108.C5:application lire=def-application figure=plan-du-soir titre="Le mot : application"
Une **application** $f$ donne à **chaque** élément du **départ** une seule **image** dans l'**arrivée**. Au bout de la flèche, l'image ; en la remontant, un **antécédent**. Voici $f$, le plan du soir : garde-le en tête, tout le chapitre va le lire dans les deux sens.
:::

:::classer ref=K04 kp=MATH-108.C5:application titre="La règle tient-elle debout ?"
Plus de colis : des nombres. $\mathbb{N}$ contient les entiers $0, 1, 2, \dots$ et $\mathbb{Z}$ y ajoute les négatifs. Le contrôle reste celui du livreur : chacun a-t-il **une** destination, et une seule ?
:::

## Deux flèches au même endroit, un casier oublié {#S2}

:::predire ref=K06 kp=MATH-108.C5:injective-surjective confiance=oui titre="Deux plaintes, le même soir"
« J'ouvre un casier, je ne sais pas lequel des deux colis est le bon. » « Et moi, je paie des casiers vides ! » La responsable pense régler les deux d'un coup. A-t-elle raison ?
--- apres ---
Ce sont deux ennuis **différents**, et l'un peut exister sans l'autre. Il leur faut deux noms.
:::

:::carte ref=K07 kp=MATH-108.C5:injective-surjective lire=def-injective figure=quatre-rangements titre="Les mots : injective, surjective, bijective"
**Injective** : jamais deux flèches sur le même casier. **Surjective** : aucun casier oublié. **Bijective** : les deux à la fois. Donne son étiquette à chaque dessin.
:::

:::piege ref=K08 kp=MATH-108.C5:injective-surjective confiance=oui titre="Une phrase vraie, une preuve ratée"
Un étudiant a retenu : « injective, c'est une seule flèche ». Il manque un détail : une seule flèche **où** ?
--- apres ---
Pour casser l'injectivité, il faut **deux** éléments différents de même image. Pour casser la surjectivité, **un** élément jamais atteint suffit.
:::

:::classer ref=K09 kp=MATH-108.C5:injective-surjective titre="Même règle, quatre verdicts"
Élever au carré, est-ce injectif ? Mauvaise question : il manque le départ et l'arrivée. Garde la règle, change les ensembles, et regarde le verdict tourner.
:::

:::manipuler modele=fonction famille=trinome a=-1 b=6 c=0 x_min=0 x_max=7 niveau=5 niveau_min=-7 niveau_max=10 niveau_pas=1 lettre=h sans=racines,delta,sommet nom_y="T" ref=K10 kp=MATH-108.C5:injective-surjective titre="La panne de la chambre froide"
Une nuit, le froid tombe en panne, puis repart. Au matin, on lit une température : à quelle heure était-ce ? Déplace la ligne et compte ses rencontres avec la courbe.
--- apres ---
Dès que la ligne coupe la courbe **deux** fois, deux heures ont la même température : l'application n'est pas injective.
:::

:::exemple ref=K11 kp=MATH-108.C5:injective-surjective pourquoi_apres=3 titre="Prouver que 2x + 1 est bijective"
Un dessin ne suffit plus. Injective : on part de deux nombres de même image. Surjective : on fabrique l'antécédent.
--- etape but="Injective : partir d'une égalité" ---
Soient $x$ et $x'$ dans $\mathbb{R}$ tels que $2x + 1 = 2x' + 1$. Alors $2x = 2x'$, donc $x = x'$.
--- etape but="Surjective : prendre un élément de l'arrivée" ---
Soit $y \in \mathbb{R}$. Posons $x = \dfrac{y - 1}{2}$, qui est un élément du départ.
--- etape but="Vérifier que c'est bien un antécédent" ---
$2 \times \dfrac{y - 1}{2} + 1 = y$. Donc $f(x) = y$.
--- etape but="Conclure" ---
$f$ est injective et surjective : elle est bijective de $\mathbb{R}$ vers $\mathbb{R}$.
:::

:::pont ref=K13 kp=MATH-108.C5:injective-surjective domaine=info titre="Quel Petit ?"
Toutes les bases de données se posent la question du livreur. « Client $\mapsto$ nom » est une application, d'accord. Mais permet-elle de remonter à **un** client ?
--- apres ---
Un groupe d'informations qui ne se répète jamais s'appelle une **clé unique**. C'est une injection, sous un nom d'informaticien.
:::

:::python kp=MATH-108.C5:injective-surjective titre="Le livreur fait un essai"
```python
# six numéros de suivi
colis = ["60418", "71305",
         "22947", "85512",
         "39305", "10660"]
# [-3:] : les 3 derniers signes
codes = [c[-3:] for c in colis]
# set oublie les doublons
sans = set(codes)
# len compte les éléments
print(len(codes), len(sans))
print(len(codes) == len(sans))
```
```sortie
6 5
False
```
--- apres ---
Six colis, cinq codes différents : l'application n'est pas injective. Mais ce sont **ces** six numéros. Pour parler de tous les numéros possibles, il faudra une raison, pas un essai.
:::

:::recap refs=P1,P2,K12 titre="Remonter et juger, sans regarder"
:::

## Images à l'aller, images au retour {#S3}

:::predire ref=K14 kp=MATH-108.C5:image-directe figure=plan-du-soir titre="Haut et bas"
$20$ h. La responsable veut coller une étiquette « fragile » sur les bons casiers. Pas un colis à la fois : **tout le groupe** d'un coup.
--- apres ---
Trois colis, deux casiers. Un groupe d'arrivée peut être plus petit que le groupe de départ, jamais plus grand.
:::

:::carte ref=K15 kp=MATH-108.C5:image-directe lire=def-image-directe titre="Le mot : image d'un ensemble"
$f(A)$ est l'ensemble de **toutes** les images des éléments de $A$. C'est donc une partie de l'arrivée, et rien ne s'y écrit deux fois. Dire $y \in f(A)$, c'est dire : il existe $x \in A$ tel que $y = f(x)$.
:::

:::manipuler modele=fonction famille=trinome a=1 b=0 c=0 x=-2 x_min=-2 x_max=3 x_pas=0.5 trace=complet sans=racines,delta,sommet ref=K16 kp=MATH-108.C5:image-directe titre="Regarde le chemin, pas les bouts"
Au départ, tout un intervalle. On est tenté de ne calculer que ses deux bouts. Promène $x$ de gauche à droite, et surveille **toutes** les hauteurs traversées.
--- apres ---
Les bouts donnent $4$ et $9$. En chemin, la courbe est descendue plus bas. L'image d'un intervalle se lit sur le trajet entier.
:::

:::estompe ref=K17 kp=MATH-108.C5:image-directe montrer=1 titre="Le prouver, dans les deux sens"
Une lecture sur un dessin n'est pas une preuve. $f(A) = [0\,;4]$ est une égalité d'ensembles : il faut deux inclusions. La première est faite.
--- etape but="Rien ne sort" ---
Si $-1 \leq x \leq 2$, alors $0 \leq x^2 \leq 4$. Donc $f(A) \subset [0\,;4]$.
--- etape but="Tout est atteint" ---
Soit $y \in [0\,;4]$. Posons $x = \sqrt{y}$. Alors $0 \leq x \leq 2$, donc $x \in A$, et $f(x) = y$.
--- etape but="Conclure" ---
Donc $[0\,;4] \subset f(A)$. Avec la première inclusion : $f(A) = [0\,;4]$.
:::

:::predire ref=K18 kp=MATH-108.C5:image-reciproque figure=plan-du-soir titre="L'averse"
$21$ h. Le toit fuit. Trois casiers trempés, et la responsable ne veut pas ouvrir un carton de trop. Cette fois, il faut remonter.
--- apres ---
Le casier vide n'a rien ajouté, le casier partagé a compté pour deux. En remontant, un groupe peut grandir ou disparaître.
:::

:::carte ref=K19 kp=MATH-108.C5:image-reciproque lire=def-image-reciproque titre="Le mot : image réciproque"
$f^{-1}(B)$ est l'ensemble des éléments du **départ** dont l'image tombe dans $B$. Dire $x \in f^{-1}(B)$, c'est dire $f(x) \in B$. On lit « $f$ moins un de $B$ ». C'est une seule écriture : on ne calcule aucun inverse.
:::

:::piege ref=K20 kp=MATH-108.C5:image-reciproque confiance=oui titre="Un casier où personne ne va"
Carré toujours, mais la cible est négative. Beaucoup lisent le petit $-1$ et s'arrêtent là.
--- apres ---
Pour **toute** application, on peut demander « qui arrive ici ? ». La réponse est parfois : personne.
:::

:::manipuler modele=fonction famille=trinome a=1 b=0 c=0 x_min=-3 x_max=3 niveau=1 niveau_min=0 niveau_max=9 niveau_pas=1 sans=racines,delta,sommet ref=K21 kp=MATH-108.C5:image-reciproque titre="Toute une zone d'arrivée"
La cible n'est plus un seul nombre, mais tout un intervalle. Fais monter la ligne, du bas de la cible jusqu'en haut, et suis ses points de rencontre avec la courbe : quels morceaux balaient-ils sur l'axe des $x$ ?
--- apres ---
La ligne ne descend jamais jusqu'à $0$ : le milieu n'est pas balayé. Une seule zone à l'arrivée, deux morceaux au départ.
:::

:::pont ref=K22 kp=MATH-108.C5:image-reciproque domaine=finance titre="Quels scénarios font mal ?"
Une équipe de risque ne prédit pas demain. Elle dresse une liste de scénarios, calcule le résultat dans chacun, puis pose la question de l'averse : lesquels tombent dans la mauvaise zone ?
--- apres ---
Départ : les scénarios. Arrivée : les résultats. « Perdre plus de $5$ % » est une zone de l'arrivée, et l'on remonte. Compter ces scénarios, c'est déjà mesurer un risque.
:::

:::predire ref=K23 kp=MATH-108.C5:images-operations figure=plan-du-soir titre="À qui la faute ?"
$22$ h. Un colis a été écrasé. Seuls les casiers utilisés par **les deux** équipes sont suspects. On croise les listes. Mais lesquelles : celles des colis, ou celles des casiers ?
--- apres ---
Croiser puis envoyer, envoyer puis croiser : deux résultats. Le casier $11$ a reçu un colis de chaque équipe, mais pas **le même**.
:::

:::piege ref=K24 kp=MATH-108.C5:images-operations confiance=oui titre="La preuve qui prouve trop"
Un stagiaire n'y croit pas : il a une preuve que les deux ensembles sont égaux, pour toute application. Le casier $11$ dit le contraire. Trouve où sa copie déraille.
--- apres ---
« Il existe » donne **un** élément, sans dire lequel. La seconde fois, c'est peut-être un autre : il lui faut une autre lettre.
:::

:::estompe ref=K25 kp=MATH-108.C5:images-operations montrer=2 titre="Au retour, tout va bien"
Et en remontant ? Croiser deux zones de casiers, puis chercher les colis, est-ce pareil que chercher puis croiser ? On traduit, sans perdre l'équivalence.
--- etape but="Traduire" ---
$x \in f^{-1}(C \cap D)$ équivaut à $f(x) \in C \cap D$.
--- etape but="Couper en deux" ---
Cela équivaut à : $f(x) \in C$ et $f(x) \in D$.
--- etape but="Retraduire" ---
Cela équivaut à : $x \in f^{-1}(C)$ et $x \in f^{-1}(D)$, donc à $x \in f^{-1}(C) \cap f^{-1}(D)$.
:::

:::recap refs=P3,K23/2,K05/2 titre="Aller, retour, sans regarder"
:::

## Enchaîner et revenir {#S4}

:::predire ref=K26 kp=MATH-108.C5:composee figure=deux-etapes titre="Trois camions à minuit"
Minuit. Les camions vident les casiers. Un client appelle : « dans quel camion est mon colis ? » Un chauffeur demande : « qu'est-ce que je transporte ? » Une question à l'aller, une au retour.
--- apres ---
Tu as sauté par-dessus les casiers. Deux flèches bout à bout en font **une seule**, du colis au camion.
:::

:::carte ref=K27 kp=MATH-108.C5:composee lire=def-composee titre="Le mot : composée"
$g \circ f$ se lit « $g$ rond $f$ » et veut dire $g(f(x))$ : $f$ agit **d'abord**, bien qu'elle soit écrite en second. Repère la fonction collée à $x$. Puis essaie dans l'autre sens, pour voir si l'ordre compte.
:::

:::carte ref=K28 kp=MATH-108.C5:composee titre="Deux étapes sans mélange"
Aucun casier partagé, aucun camion partagé : chaque colis finit-il seul dans son camion ? Oui, et cela se prouve en quatre lignes. Elles sont tombées par terre.
:::

:::travail duree=12 titre="Une copie de plus au carnet"
Sur papier. $f : E \to F$ et $g : F \to G$ sont **surjectives**. Prouve que $g \circ f$ est surjective. Un indice : la première ligne présente un élément de $G$, et tout le reste sert à lui trouver un antécédent dans $E$.
--- grille ---
- Chaque lettre est présentée (« Soit… », « il existe… ») avant de servir.
- Je peux montrer du doigt la ligne où sert chacune des deux hypothèses.
- L'élément trouvé est bien dans $E$, pas dans $F$.
- J'ai vérifié que $g(f(x))$ redonne l'élément de départ.
- La dernière ligne redit l'énoncé.
--- apres ---
Garde ta feuille : la carte suivante montre une copie possible, à comparer ligne par ligne.
:::

:::estompe ref=K29 kp=MATH-108.C5:composee montrer=1 titre="Une copie possible"
Compare, sans recopier. Deux copies différentes peuvent être justes ; l'ordre des étapes, lui, est imposé.
--- etape but="Partir de l'arrivée" ---
Soit $z \in G$. On cherche $x \in E$ tel que $g(f(x)) = z$.
--- etape but="Remonter la dernière flèche" ---
$g$ est surjective : il existe $y \in F$ tel que $g(y) = z$.
--- etape but="Remonter la première" ---
$f$ est surjective : il existe $x \in E$ tel que $f(x) = y$.
--- etape but="Vérifier et conclure" ---
$g(f(x)) = g(y) = z$. Donc $g \circ f$ est surjective.
:::

:::manipuler modele=fonction famille=affine m=2 p=1 x_min=0 x_max=11 niveau=3 niveau_min=1 niveau_max=21 niveau_pas=1 sans=racines masquer=antecedent ref=K30 kp=MATH-108.C5:reciproque titre="Faire tourner la machine à l'envers"
La machine double, puis ajoute $1$. Au lieu d'entrer un nombre, règle la **sortie** et cherche par où il a fallu entrer. Lis d'abord sur la droite, puis confirme par un calcul.
--- apres ---
À chaque hauteur, un point de rencontre et un seul. C'est ce qui rend le retour possible : aucune hésitation, aucun trou.
:::

:::carte ref=K31 kp=MATH-108.C5:reciproque lire=def-reciproque titre="Le mot : réciproque"
Si $f$ est **bijective**, chaque $y$ de l'arrivée a un antécédent et un seul, noté $f^{-1}(y)$. L'application $f^{-1}$ est la **réciproque** de $f$. Pour la trouver, on résout $f(x) = y$ en $x$. Pour $2x + 1$, cela donne $f^{-1}(y) = \dfrac{y - 1}{2}$. À toi, avec une autre machine.
:::

:::estompe ref=K32 kp=MATH-108.C5:reciproque montrer=0 titre="Un retour qui marche dans les deux sens"
Tu proposes un retour $g$. Pour être sûr que c'est la réciproque de $f$, deux vérifications : $g(f(x)) = x$ et $f(g(y)) = y$. Une seule ne suffirait-elle pas ? Regarde ce que chacune apporte.
--- etape but="Ce que donne g(f(x)) = x" ---
Si $f(x) = f(x')$, on applique $g$ : $x = x'$. $f$ est injective.
--- etape but="Ce que donne f(g(y)) = y" ---
$g(y)$ est un antécédent de $y$, pour tout $y$. $f$ est surjective.
:::

:::piege ref=K33 kp=MATH-108.C5:reciproque confiance=oui titre="Un petit moins un"
$3^{-1}$, c'est $\dfrac{1}{3}$. Et $f^{-1}(5)$ ?
--- apres ---
$f^{-1}(y)$ demande une bijection. $f^{-1}(B)$, avec un ensemble entre les parenthèses, n'en demande aucune. Même signe, deux idées : regarde ce qu'il y a entre les parenthèses.
:::

:::pont ref=K34 kp=MATH-108.C5:reciproque domaine=physique titre="La sonde qui parle en mètres"
Les astronomes comptent en **unités astronomiques**, à peu près la distance de la Terre au Soleil. Les sondes répondent en mètres. Pour se comprendre, il faut pouvoir passer d'une unité à l'autre, et **revenir** sans rien perdre.
--- apres ---
Changer d'unité est une bijection. Arrondir n'en est pas une : une fois $2{,}1$ et $2{,}4$ arrondis à $2$, plus de retour.
:::

:::recap refs=K35,P4,K31/2,K21/2 titre="Avant le petit matin, sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K36 kp=MATH-108.C5:injective-surjective titre="Combien de colis ambigus ?"
Le livreur insiste : « Il y aura deux ou trois doublons, on s'arrangera. » Chiffre-lui le **meilleur** des cas. Imagine le rangement le plus favorable.
:::

:::carte ref=K37 kp=MATH-108.C5:composee confiance=oui titre="Qui garde l'information ?"
Au bout de la chaîne, tous les colis sont encore distincts. Que sais-tu de chacune des deux étapes ? Dessine deux ou trois points avant de répondre.
:::

:::carte ref=K38 kp=MATH-108.C5:injective-surjective figure=sans-fin titre="Complet, mais il reste de la place"
Un entrepôt imaginaire, sans dernier casier. Tout est plein, et l'on frappe à la porte.
:::

:::carte ref=K39 kp=MATH-108.C5:reciproque titre="Deux tours de machine"
Pas besoin d'équation savante. Demande-toi seulement ce qui s'est passé **juste avant**.
:::

:::carte ref=K40 kp=MATH-108.C5:reciproque titre="Un retour qui ne revient pas"
$g$ défait $f$, sans exception. $g$ est donc la réciproque de $f$ ? Fais les deux trajets avant de le dire.
:::
