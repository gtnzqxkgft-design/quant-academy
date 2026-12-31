## La preuve par neuf {#S1}

:::presentation
Avant les calculatrices, on vérifiait une multiplication en ne gardant de chaque nombre que son reste dans la division par 9. On oublie presque tout, et pourtant le reste d'un produit est le produit des restes. Une traduction qui respecte les calculs s'appelle un **morphisme**. Ce qu'elle oublie forme un sous-groupe, le **noyau**. Et ce qu'il reste, une fois l'oubli fait, s'appelle un **quotient**.
:::

:::objectifs
- Vérifier qu'une fonction respecte une loi.
- Calculer un noyau et une image.
- Multiplier des classes, et dire quand c'est permis.
- Démontrer et utiliser le premier théorème d'isomorphisme.
:::

## Traduire sans trahir {#S2}

:::definition id=def-morphisme titre="Morphisme"
Soit $G$ et $G'$ deux groupes. Une fonction $f$ de $G$ vers $G'$ est un **morphisme** si, pour tous $a$ et $b$ de $G$ : $f(ab) = f(a)f(b)$. À gauche, la loi de $G$. À droite, celle de $G'$. Un morphisme qui est une bijection s'appelle un **isomorphisme**.
:::

:::propriete id=prop-neutre titre="Neutre et inverses"
Si $f$ est un morphisme, alors $f(e) = e'$, et $f(a^{-1}) = f(a)^{-1}$. De plus, si $a$ est d'ordre fini $n$, l'ordre de $f(a)$ divise $n$.
:::

:::demonstration de=prop-neutre
$f(e) = f(ee) = f(e)f(e)$. On simplifie par $f(e)$ : $f(e) = e'$.

Ensuite, $f(a)f(a^{-1}) = f(aa^{-1}) = f(e) = e'$, donc $f(a^{-1})$ est l'inverse de $f(a)$.

Enfin, $f(a)^n = f(a^n) = f(e) = e'$, et l'ordre de $f(a)$ divise tout exposant qui donne le neutre.
:::

:::exemple titre="Trois morphismes connus"
Vérifier que $\ln$, le signe et le reste dans la division par 9 sont des morphismes, en précisant les lois.

--- solution ---

1. $\ln(ab) = \ln a + \ln b$ : des nombres strictement positifs, avec $\times$, vers les réels, avec $+$.
2. Le signe d'un produit de nombres non nuls est le produit des signes : vers $\{+1, -1\}$, avec $\times$.
3. Le reste d'une somme est la somme des restes, sur l'horloge à 9 heures : des entiers, avec $+$, vers $\mathbb{Z}/9\mathbb{Z}$.
:::

Pour la preuve par neuf, on se sert aussi du produit. Le reste respecte les deux lois à la fois : c'est un morphisme d'anneaux, l'objet du chapitre 5.

:::point id=P1 type=nombre reponse="8"
$f$ est un morphisme des entiers vers l'horloge à 10 heures, et $f(1) = 7$. Que vaut $f(4)$ ?
:::

## Ce que l'on oublie {#S3}

:::definition id=def-noyau titre="Noyau et image"
Soit $f$ un morphisme de $G$ vers $G'$. Son **noyau**, noté $\mathrm{Ker}\, f$, est l'ensemble des $a$ de $G$ tels que $f(a) = e'$. Son **image** est l'ensemble des valeurs $f(a)$. Le noyau est un sous-groupe de $G$, et l'image un sous-groupe de $G'$.
:::

:::propriete id=prop-injectif titre="Confondre, c'est différer par le noyau"
$f(a) = f(b)$ si et seulement si $b^{-1}a$ est dans $\mathrm{Ker}\, f$, c'est-à-dire si $a$ et $b$ sont dans la même classe du noyau. En particulier, $f$ est injective si et seulement si $\mathrm{Ker}\, f = \{e\}$.
:::

:::demonstration de=prop-injectif
$f(a) = f(b)$ équivaut à $f(b)^{-1}f(a) = e'$, donc à $f(b^{-1}a) = e'$ : $b^{-1}a$ est dans le noyau. Alors $a = b(b^{-1}a)$ est dans $b \mathrm{Ker}\, f$.

Si le noyau est réduit à $e$, l'égalité $f(a) = f(b)$ donne $b^{-1}a = e$, donc $a = b$. Réciproquement, si $f$ est injective, seul $e$ peut être envoyé sur $e' = f(e)$.
:::

:::exemple titre="$4x$ sur 12 heures"
$f(x) = 4x$, sur l'horloge à 12 heures. Noyau, image ?

--- solution ---

Les valeurs, pour $x = 0, 1, 2, 3$ : $0, 4, 8, 0$. Ensuite, tout recommence. Le noyau est $\{0, 3, 6, 9\}$, l'image $\{0, 4, 8\}$. Quatre éléments d'un côté, trois de l'autre, et $4 \times 3 = 12$.
:::

:::point id=P2 type=nombre reponse="3" unite="éléments"
$f(x) = 6x$, sur l'horloge à 15 heures. Combien d'éléments a le noyau ?
:::

## Calculer avec des paquets {#S4}

:::definition id=def-distingue titre="Sous-groupe distingué"
Un sous-groupe $H$ de $G$ est **distingué** si $gH = Hg$ pour tout $g$ de $G$. Il revient au même de demander que $ghg^{-1}$ soit dans $H$, pour tout $g$ de $G$ et tout $h$ de $H$.
:::

:::definition id=def-quotient titre="Groupe quotient"
Si $H$ est distingué, les classes de $H$ forment un groupe, noté $G/H$, avec la loi $(aH)(bH) = abH$. Son neutre est $H$, et l'inverse de $aH$ est $a^{-1}H$. Si $G$ est fini, il a $\dfrac{|G|}{|H|}$ éléments.
:::

:::propriete id=prop-permis titre="La loi ne dépend pas du choix"
Si $H$ est distingué, et si $aH = a'H$ et $bH = b'H$, alors $abH = a'b'H$.
:::

:::demonstration de=prop-permis
On écrit $a' = ah$ et $b' = bk$, avec $h$ et $k$ dans $H$. Alors $a'b' = ahbk = ab(b^{-1}hb)k$. Comme $H$ est distingué, $b^{-1}hb$ est dans $H$, donc $(b^{-1}hb)k$ aussi. Ainsi $a'b'$ est dans $abH$.
:::

:::propriete id=prop-noyau titre="Les noyaux sont distingués"
Le noyau d'un morphisme est un sous-groupe distingué.
:::

:::demonstration de=prop-noyau
Si $h$ est dans $\mathrm{Ker}\, f$, alors $f(ghg^{-1}) = f(g)\,e'\,f(g)^{-1} = e'$. Donc $ghg^{-1}$ est dans le noyau.
:::

Réciproquement, tout sous-groupe distingué est un noyau : celui du morphisme qui envoie $a$ sur sa classe $aH$. « Distingué » et « noyau » disent la même chose.

:::attention
$gH = Hg$ ne veut pas dire que $gh = hg$ pour chaque $h$. L'ensemble est le même, pas forcément élément par élément.
:::

:::point id=P3 type=nombre reponse="8" unite="éléments"
Un groupe a 40 éléments. Un sous-groupe distingué en a 5. Combien d'éléments a le quotient ?
:::

## Ce qu'il reste {#S5}

:::propriete id=prop-iso titre="Premier théorème d'isomorphisme"
Si $f$ est un morphisme de $G$ vers $G'$, alors $G/\mathrm{Ker}\, f$ est isomorphe à l'image de $f$. Si $G$ est fini : $|G| = |\mathrm{Ker}\, f| \times |\mathrm{Im}\, f|$.
:::

:::demonstration de=prop-iso
Soit $K = \mathrm{Ker}\, f$. On pose $F(aK) = f(a)$.

**C'est permis.** Si $aK = bK$, alors $a = bk$ avec $k$ dans $K$, et $f(a) = f(b)f(k) = f(b)$. La valeur ne dépend pas du représentant.

**C'est un morphisme.** $F(aK \cdot bK) = F(abK) = f(ab) = f(a)f(b) = F(aK)F(bK)$.

**Il atteint toute l'image**, par construction.

**Il est injectif.** Si $F(aK) = e'$, alors $f(a) = e'$, donc $a$ est dans $K$, et $aK = K$, le neutre du quotient.

$F$ est donc un isomorphisme de $G/K$ sur l'image de $f$. La formule des tailles s'en déduit : $|G/K| = |G| / |K|$.
:::

:::exemple titre="L'horloge retrouvée"
Le reste dans la division par $n$ est un morphisme des entiers vers l'horloge à $n$ heures. Que dit le théorème ?

--- solution ---

Son noyau est l'ensemble $n\mathbb{Z}$ des multiples de $n$. Son image est l'horloge entière. Donc l'horloge est isomorphe à $\mathbb{Z}/n\mathbb{Z}$. La notation du chapitre 1 disait déjà tout.
:::

:::point id=P4 type=nombre reponse="5" unite="valeurs"
Un morphisme part d'un groupe à 60 éléments. Son noyau en a 12. Combien de valeurs prend-il ?
:::

## Comme à l'oral {#S6}

:::exemple titre="De 15 vers 8"
Montre que le seul morphisme d'un groupe à 15 éléments vers un groupe à 8 éléments envoie tout sur le neutre.

--- solution ---

La taille de l'image divise 15, d'après la formule des tailles. L'image est un sous-groupe du groupe d'arrivée, donc sa taille divise 8, d'après Lagrange. 15 et 8 n'ont pas de diviseur commun, à part 1. L'image n'a qu'un élément, et c'est le neutre.
:::

## Récapitulatif {#S7}

:::resume
- Morphisme : $f(ab) = f(a)f(b)$.
- Le noyau est ce que l'on oublie.
- Noyau réduit à $e$ : rien n'est confondu.
- Distingué : $gH = Hg$. C'est ce qui permet de quotienter.
- $G/\mathrm{Ker}\, f$ est la copie de l'image.
- Départ = noyau × image.
:::

:::references
- [mit-18-703] couvre : morphismes, noyaux, quotients et théorèmes d'isomorphisme.
- [conrad-coset] couvre : les classes, dont se servent les quotients.
:::
