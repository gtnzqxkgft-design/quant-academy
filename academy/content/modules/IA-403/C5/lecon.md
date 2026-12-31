## Le cercle et la droite {#S1}

:::presentation
Une droite ne sépare pas un disque de ce qui l'entoure. En ajoutant des mesures, on y arrive, mais leur nombre explose vite. Un noyau calcule dans ce grand espace sans l'écrire. Tu apprends à t'en servir, à repérer une ressemblance impossible, et à régler jusqu'où chaque exemple compte.
:::

:::objectifs
- Calculer un produit scalaire sans construire l'espace.
- Montrer qu'une ressemblance n'est pas un noyau.
- Résoudre une régression à noyau sur trois points.
- Régler la largeur, et juger ce réglage.
:::

## Calculer sans construire {#S2}

:::definition id=def-astuce titre="L'astuce du noyau"
On agrandit chaque point $x$ en une liste de mesures $\varphi(x)$. Un noyau donne directement $k(x, z) = \varphi(x) \cdot \varphi(z)$, sans écrire $\varphi(x)$ ni $\varphi(z)$.
:::

:::propriete id=prop-carre titre="Le carré du produit scalaire"
Pour deux points du plan, $(x \cdot z)^2 = \varphi(x) \cdot \varphi(z)$, avec $\varphi(x) = (x_1^2 ; \sqrt{2}\,x_1 x_2 ; x_2^2)$.
:::

:::demonstration de=prop-carre
On développe : $(x_1 z_1 + x_2 z_2)^2 = x_1^2 z_1^2 + 2\,x_1 z_1 x_2 z_2 + x_2^2 z_2^2$. Le premier terme est le produit des premières coordonnées, le dernier celui des dernières. Au milieu, on écrit $2 = \sqrt{2} \times \sqrt{2}$ : on obtient $(\sqrt{2}\,x_1 x_2)(\sqrt{2}\,z_1 z_2)$.
:::

Avec $n$ exemples, une régression à noyau demande un tableau de $n \times n$ ressemblances. Le grand espace ne coûte plus rien à écrire, mais le nombre d'exemples coûte cher.

:::point id=P1 type=nombre reponse="81"
$x = (1 ; 1)$ et $z = (4 ; 5)$. Combien vaut $(x \cdot z)^2$ ?
:::

## Reconnaître un vrai noyau {#S3}

:::definition id=def-noyau titre="Noyau positif"
Une fonction symétrique $k$ est un noyau positif si, pour tous les points $x_1, \dots, x_n$ et tous les poids $c_1, \dots, c_n$, la somme des $c_i c_j\,k(x_i, x_j)$ est positive ou nulle.
:::

:::propriete id=prop-sens titre="Un produit scalaire caché donne un noyau positif"
Si $k(x, z) = \varphi(x) \cdot \varphi(z)$, alors $k$ est un noyau positif.
:::

:::demonstration de=prop-sens
On développe le carré de la longueur de $c_1 \varphi(x_1) + \dots + c_n \varphi(x_n)$. On obtient la somme des $c_i c_j\,\varphi(x_i) \cdot \varphi(x_j)$, donc celle des $c_i c_j\,k(x_i, x_j)$. Le carré d'une longueur n'est pas négatif.
:::

:::propriete id=prop-reciproque titre="L'autre sens, admis"
Si $k$ est un noyau positif, il existe un espace, parfois de dimension infinie, et des $\varphi(x)$ dans cet espace, tels que $k(x, z) = \varphi(x) \cdot \varphi(z)$. Ce théorème est admis ici.
:::

Le premier sens sert à refuser : un seul choix de poids qui donne un nombre négatif suffit. Avec les ressemblances 0,8, 0,8 et 0, les poids $1$, $-1$, $1$ donnent $3 - 3{,}2 = -0{,}2$ : aucun espace ne convient. Le second sens sert à accepter : si le signe est démontré pour tous les points et tous les poids, un espace existe, même si on ne sait pas l'écrire.

:::propriete id=prop-rubans titre="Les rubans forment un noyau"
Sur une droite, $k(x, z) = \max(0 ; 1 - d/h)$, où $d$ est la distance entre $x$ et $z$, est un noyau positif.
:::

:::demonstration de=prop-rubans
Pose un ruban de longueur $h$ à partir de chaque point. Soit $r_i(t)$ la fonction qui vaut 1 sur le ruban $i$, et 0 ailleurs. La longueur commune des rubans $i$ et $j$ est l'intégrale de $r_i(t)\,r_j(t)$, et elle vaut $h\,k(x_i, x_j)$. La somme des $c_i c_j\,k(x_i, x_j)$ est donc l'intégrale de $(c_1 r_1(t) + \dots + c_n r_n(t))^2$, divisée par $h$. L'intégrale d'un carré n'est pas négative.
:::

:::propriete id=prop-operations titre="Additionner et multiplier des noyaux"
La somme et le produit de deux noyaux positifs sont des noyaux positifs.
:::

:::demonstration de=prop-operations
Soit $k$ et $m$ deux noyaux, de mesures cachées $\varphi_a(x)$ et $q_b(x)$.

Pour la somme, on met les deux listes de mesures bout à bout : les produits scalaires s'ajoutent.

Pour le produit, on prend comme mesures tous les produits $\varphi_a(x)\,q_b(x)$. Leur produit scalaire est la somme, sur tous les couples $a, b$, des $\varphi_a(x)\,\varphi_a(z)\,q_b(x)\,q_b(z)$. Elle se factorise en $k(x, z) \times m(x, z)$.
:::

Exemple : pour deux nombres, $1 + xz$ est un noyau, de mesures $1$ et $x$. Son cube en est donc un aussi.

:::point id=P2 type=nombre reponse="8"
$k(x, x) = 10$, $k(z, z) = 6$ et $k(x, z) = 4$. Quel est le carré de la distance dans l'espace caché ?
:::

## Un poids par exemple {#S4}

Le modèle prédit $f(x) = w \cdot \varphi(x)$. On choisit $w$ pour rendre la plus petite possible la somme des erreurs au carré, plus $\lambda$ fois le carré de la longueur de $w$, avec $\lambda > 0$.

:::propriete id=prop-representant titre="Théorème du représentant, pour la régression"
Le meilleur modèle s'écrit $f(x) = a_1 k(x_1, x) + \dots + a_n k(x_n, x)$. Ses poids vérifient, pour chaque exemple : $f(x_i) + \lambda a_i = y_i$.
:::

:::demonstration de=prop-representant
Coupe $w$ en deux : une partie faite avec les $\varphi(x_i)$, et une partie perpendiculaire à tous les $\varphi(x_i)$. La seconde ne change aucune prédiction sur les exemples, mais elle allonge $w$. Le meilleur modèle n'en a donc pas : d'où un poids par exemple.

Au minimum, la dérivée par rapport à $w$ est nulle : $\lambda w$ est la somme des $(y_i - f(x_i))\,\varphi(x_i)$. On peut donc prendre $a_i = (y_i - f(x_i)) / \lambda$, ce qui donne $f(x_i) + \lambda a_i = y_i$.
:::

:::exemple titre="Trois points, du début à la fin"
Exemples en 0, 1 et 2, de réponses 5, 6 et 5. Rubans de longueur 2, donc ressemblances 1, puis 0,5, puis 0. Pénalité $\lambda = 1$.

--- solution ---

Les deux bouts ont le même poids $a$, le milieu a le poids $b$. Un bout donne $2a + 0{,}5b = 5$. Le milieu donne $a + 2b = 6$. On trouve $a = 2$ et $b = 2$.

Prédiction au milieu : $1 + 2 + 1 = 4$. Il manque 2, soit $\lambda \times b$ : l'équation est vérifiée. En 0,5, les ressemblances valent 0,75, 0,75 et 0,25, et la prédiction vaut $1{,}5 + 1{,}5 + 0{,}5 = 3{,}5$.
:::

:::point id=P3 type=nombre reponse="3.5"
Deux exemples ont les poids 4 et 6. Un nouveau point leur ressemble à 0,5 et à 0,25. Quelle est la prédiction ?
:::

## Régler la largeur {#S5}

:::definition id=def-largeur titre="Noyau gaussien et largeur"
$k(x, z) = 0{,}5^{(d/h)^2}$, où $d$ est la distance et $h$ la largeur : la distance à laquelle la ressemblance tombe à la moitié. On l'écrit souvent avec l'exponentielle : $k(x, z) = e^{-g d^2}$, avec $g = \ln(2) / h^2$.
:::

:::propriete id=prop-gaussien titre="C'est un noyau, avec une infinité de mesures"
Le noyau gaussien est un noyau positif. Sur une droite, ses mesures cachées sont, pour $m = 0, 1, 2, \dots$ : $\varphi_m(x) = e^{-g x^2} \sqrt{\frac{(2g)^m}{m!}}\;x^m$.
:::

:::demonstration de=prop-gaussien
Sur une droite, $d^2 = x^2 - 2xz + z^2$, donc $e^{-g d^2} = e^{-g x^2}\,e^{-g z^2}\,e^{2gxz}$.

L'exponentielle s'écrit comme une somme infinie : $e^{2gxz}$ est la somme des $\frac{(2g)^m}{m!}\,x^m z^m$. On partage chaque terme entre $x$ et $z$, une racine chacun : $k(x, z)$ est la somme des $\varphi_m(x)\,\varphi_m(z)$. C'est un produit scalaire, donc $k$ est un noyau positif.

Les puissances $1, x, x^2, \dots$ sont toutes différentes, et aucune n'est une combinaison des autres : la dimension est infinie.

Avec plusieurs coordonnées, $d^2$ est la somme des carrés des écarts. Le noyau est alors un produit de noyaux gaussiens, un par coordonnée, et un produit de noyaux est un noyau.
:::

:::propriete id=prop-extremes titre="Les deux bouts du réglage"
On fixe une pénalité $\lambda > 0$ et $n$ exemples tous différents.

- Quand $h$ tend vers zéro, chaque exemple ne parle plus que pour lui-même : $f(x_i)$ tend vers $y_i / (1 + \lambda)$, et la prédiction tend vers zéro en tout autre point.
- Quand $h$ tend vers l'infini, la prédiction en chaque point fixé tend vers la même valeur : la somme des réponses, divisée par $n + \lambda$.
:::

:::demonstration de=prop-extremes
Si $h$ tend vers zéro, la ressemblance entre deux points différents tend vers zéro. Les équations deviennent $a_i + \lambda a_i = y_i$.

Si $h$ tend vers l'infini, toutes les ressemblances tendent vers 1. À la limite, la prédiction est $S$, la somme des poids, et les équations sont $S + \lambda a_i = y_i$. En les additionnant, on trouve $nS + \lambda S = y_1 + \dots + y_n$. Comme $\lambda > 0$, ce système a une seule solution, et les poids s'en approchent.
:::

Deux précautions pour lire ce résultat. Une largeur grande mais finie n'aplatit la prédiction que sur une zone petite devant $h$ : bien plus loin, elle retombe vers zéro. Et avec $\lambda = 0$, le second point tombe : le modèle passe par tous les exemples, quelle que soit la largeur. Si les réponses diffèrent, il ne devient donc pas constant.

Pour choisir, on cache un exemple, on le prédit avec les autres, et on compare les largeurs. Ici, on cache celui du milieu, dont la réponse est 5. Ses deux voisins ont la réponse 3, et la pénalité vaut 0,1.

:::python
```python
def ecart(h, lam):
    k1 = 0.5 ** (1 / h**2)
    k2 = 0.5 ** (4 / h**2)
    f = k1 * (3 + 3) / (1 + lam + k2)
    return round(5 - f, 2)

for h in (0.5, 1, 2, 5):
    print(h, ecart(h, 0.1))
```
:::

L'écart descend de 4,66 à 2,42, puis à 1,85, et remonte à 2,07. Trop étroite, la largeur isole le point caché. Trop grande, elle aplatit : la prédiction s'approche de $6 / 2{,}1$, soit environ 2,86, et l'écart de 2,14. Un seul point caché ne suffit pas pour décider : on les cache tour à tour, puis on fait la moyenne des erreurs au carré.

:::attention
Le score qui a servi à choisir la largeur est souvent trop flatteur. Garde des données qui n'ont servi ni aux poids, ni à ce choix. Et très loin de tous les exemples, par rapport à la largeur, un noyau gaussien prédit presque zéro, sans prévenir.
:::

:::point id=P4 type=nombre reponse="6"
Cas idéal d'une largeur infinie : toutes les ressemblances valent exactement 1. Deux exemples, de réponses 10 et 8, et $\lambda = 1$. Quelle est la prédiction, partout ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Zéro erreur sur nos exemples »"
Une équipe inventée présente une régression à noyau gaussien. L'erreur sur ses 2 000 exemples est nulle. Faut-il la mettre en service ?

--- solution ---

Raisonne sur les réglages d'abord. Une erreur nulle sur les exemples s'obtient avec une pénalité nulle, quelle que soit la réponse à prévoir, si les exemples sont tous différents. Elle ne dit donc rien de la suite. Il faut l'erreur sur des données neuves, la largeur choisie, et la façon dont elle a été choisie.

À dire : « Zéro erreur ici montre surtout que la pénalité est nulle. Je veux l'erreur sur des données qui n'ont servi ni aux poids ni à la largeur, et une alerte pour les points éloignés de tous les exemples. »
:::

## Récapitulatif {#S7}

:::resume
- Un noyau donne un produit scalaire caché.
- Prix : une ressemblance par paire d'exemples.
- Un carré négatif : pas un noyau.
- Un poids par exemple ; erreur = $\lambda$ × poids.
- Si $\lambda > 0$ : étroite, la largeur récite ; large, elle aplatit.
- On la règle sur des données à part.
:::

:::references
- [stanford-cs229] couvre : un cours avancé de machine learning, pour situer ce chapitre. En anglais.
- [dwork-2015] couvre : pourquoi les garanties usuelles supposent une analyse fixée avant de voir les données. En anglais.
:::
