## Deux formules pour un film {#S1}

:::presentation
Un film donne des positions. Une loi dit pourquoi elles changent. Tu apprends à passer de l'un à l'autre : une liste de termes, des vitesses, un tri, puis un contrôle. Tu mesures aussi ce que le bruit fait à la loi trouvée.
:::

:::objectifs
- Remplir une liste de termes candidats.
- Choisir un pas de temps malgré le bruit.
- Choisir trois termes parmi dix par régression parcimonieuse.
- Mesurer l'effet du bruit sur la loi trouvée.
:::

## Une liste de termes {#S2}

:::definition id=def-liste titre="Bibliothèque de termes"
On écrit l'accélération comme une somme : $y = c_1 T_1 + c_2 T_2 + \dots$ Les $T$ sont des termes choisis d'avance, comme $1$, $x$, $v$ ou $x^2$. Leur liste s'appelle une bibliothèque. Les $c$ sont les coefficients cherchés. La régression est dite parcimonieuse quand on veut que presque tous soient nuls.
:::

Avec $x$ et $v$, les produits jusqu'au degré 3 donnent dix termes : $1$, $x$, $v$, $x^2$, $xv$, $v^2$, $x^3$, $x^2v$, $xv^2$, $v^3$. Il y a 120 façons d'en choisir trois. Les essayer toutes reste possible. Avec une liste bien plus longue et un nombre de termes inconnu, cela ne l'est plus : il faut trier autrement.

La méthode SINDy, publiée en 2016, part d'une hypothèse : peu de termes suffisent à décrire la plupart des systèmes physiques. Son nom vient de l'anglais et veut dire « identification parcimonieuse de dynamiques non linéaires ». C'est une hypothèse, à vérifier pour chaque système.

:::point id=P1 type=nombre reponse="35"
Une liste de 7 termes. Combien de trios différents ?
:::

## Des vitesses tirées de mesures {#S3}

:::propriete id=prop-pas titre="Il existe un meilleur pas"
Chaque position est fausse de $e$ au plus, et la dérivée troisième du mouvement est bornée par $M$. La vitesse $\frac{x(t+h) - x(t-h)}{2h}$ est alors fausse de $\frac{e}{h} + \frac{Mh^2}{6}$ au plus. Cette borne est la plus petite quand $h^3 = \frac{3e}{M}$.
:::

:::demonstration de=prop-pas
Le bruit : deux positions fausses de $e$ donnent au pire $2e$ en haut, donc $\frac{2e}{2h} = \frac{e}{h}$.

La courbure : $x(t+h)$ vaut $x + hx' + \frac{h^2}{2}x''$, plus un reste d'au plus $\frac{Mh^3}{6}$. Pour $x(t-h)$, seul le signe de $hx'$ change, avec un reste de même taille. Dans la différence, $x$ et $x''$ disparaissent. Il reste $2hx'$, à $\frac{2Mh^3}{6}$ près. On divise par $2h$ : l'erreur est d'au plus $\frac{Mh^2}{6}$.

Le minimum : la dérivée de la somme est $-\frac{e}{h^2} + \frac{Mh}{3}$. Elle est négative pour un petit $h$, puis positive. Elle s'annule quand $h^3 = \frac{3e}{M}$.
:::

Avec $e = 0{,}002$ et $M = 6$, le meilleur pas est $0{,}1$, et la borne vaut $0{,}03$. Avec un pas dix fois plus court, elle dépasse $0{,}2$. Filmer plus vite a donc augmenté l'erreur maximale possible, si l'on dérive entre deux images voisines. L'erreur réelle, elle, peut être plus petite que cette borne.

:::attention
L'accélération demande de diviser par $h^2$. La part du bruit y grandit bien plus vite quand le pas raccourcit.
:::

:::point id=P2 type=nombre reponse="6" unite="m/s"
Position un pas avant : 4 m. Un pas après : 10 m. Un pas dure 0,5 s. Quelle est la vitesse au milieu ?
:::

## Garder peu de termes {#S4}

:::propriete id=prop-coef titre="Le meilleur coefficient d'un terme"
Pour un seul terme $T$, non nul à un instant au moins, la somme des $(y - cT)^2$ est la plus petite quand $c = \frac{\sum T y}{\sum T^2}$.
:::

:::demonstration de=prop-coef
La dérivée de cette somme par rapport à $c$ est $-2\sum T(y - cT)$. Elle est nulle quand $\sum T y = c \sum T^2$. La somme est un polynôme du second degré en $c$, avec un coefficient dominant positif : c'est bien un minimum.
:::

Avec plusieurs termes, on range les données dans un tableau $A$ : une ligne par instant, une colonne par terme. Les coefficients forment une colonne $c$, les accélérations une colonne $y$. Le tableau $A^T$ est $A$ dont on a échangé les lignes et les colonnes. Pour une colonne de nombres $u$, on note $S(u) = u^T u$ la somme de ses carrés.

:::propriete id=prop-normales titre="Les équations normales"
On suppose les colonnes de $A$ indépendantes : aucune ne s'écrit avec les autres. La somme des carrés des erreurs, $S(y - Ac)$, a alors un seul minimum, donné par $A^T A\, c = A^T y$.
:::

:::demonstration de=prop-normales
Une seule solution : si $A^T A z = 0$, alors $z^T A^T A z = S(Az) = 0$. Une somme de carrés nulle n'a que des termes nuls, donc $Az = 0$. Les colonnes sont indépendantes, donc $z = 0$. Le tableau carré $A^T A$ est donc inversible.

Un minimum : soit $c$ cette solution, et $c + z$ un autre choix. L'erreur devient $y - Ac - Az$. Or $A^T(y - Ac) = 0$ : le produit croisé disparaît. Il reste $S(y - Ac) + S(Az)$, plus grand dès que $z$ n'est pas nul.
:::

Une ligne de ce système correspond à un terme : elle contient la somme de ses produits avec chaque colonne, puis avec $y$. Pour dix termes, cela fait dix équations à dix inconnues. Si $x^2 + v^2$ reste égal à 1 dans tous les films, les colonnes $1$, $x^2$ et $v^2$ sont liées, et le système n'a plus une solution unique.

:::methode titre="Le tri par seuil"
1. Mets les colonnes à la même échelle.
2. Résous les équations normales pour tous les termes.
3. Efface ceux dont le coefficient est sous le seuil.
4. Résous de nouveau, avec les seules colonnes qui restent.
5. Recommence tant qu'un terme s'efface.
:::

:::propriete id=prop-seuil titre="Quand le seuil trie juste"
On suppose que, à chaque ajustement où tous les vrais termes sont présents, chaque coefficient trouvé est à moins de $d$ du vrai. Les vrais coefficients non nuls ont une taille d'au moins $m$. Alors un seuil $s$ avec $d \le s \le m - d$ garde exactement les vrais termes.
:::

:::demonstration de=prop-seuil
Au premier ajustement, tous les vrais termes sont présents. Un terme absent de la loi a un vrai coefficient nul. Celui trouvé a donc une taille plus petite que $d$, donc que $s$ : il est effacé. Un vrai terme garde une taille plus grande que $m - d$, donc que $s$ : il reste.

Après ce tri, il reste exactement les vrais termes. On réajuste. L'hypothèse vaut encore : chaque coefficient a toujours une taille plus grande que $m - d$. Aucun ne s'efface, et la méthode s'arrête. Un tel seuil existe seulement si $d \le m/2$.
:::

:::attention
L'hypothèse porte sur chaque ajustement, pas seulement sur le premier. Retirer des colonnes change les coefficients qui restent. Si l'écart dépasse $d$ au second tour, un vrai terme peut encore être effacé.
:::

:::point id=P3 type=nombre reponse="0.4"
Le plus petit vrai coefficient a une taille de 0,5. À chaque ajustement, le bruit déplace chaque coefficient de moins de 0,1. Quel est le plus grand seuil pour lequel la propriété assure un tri juste ?
:::

## Croire la loi trouvée {#S5}

:::exemple titre="Le bruit ferme la fenêtre"
Un frottement de taille 0,5 est le plus petit vrai terme. Avec le bruit actuel, chaque coefficient se trompe de moins de 0,1, à chaque ajustement. On suppose que cette erreur grandit comme le bruit. Que se passe-t-il si le bruit double, puis triple ?

--- solution ---

Au départ, tout seuil entre 0,1 et 0,4 convient. Si le bruit double, il faut un seuil entre 0,2 et 0,3. S'il triple, il faudrait dépasser 0,3 et rester sous 0,2 : c'est impossible. Aucun seuil n'est plus sûr. La méthode peut encore réussir par chance, mais rien ne le promet.
:::

Cet exemple suppose la taille de l'erreur. Le programme suivant la fait apparaître. Il simule un ressort qui durcit et qui frotte : accélération $= -4x - 0{,}5v - x^3$. Il bruite les positions, dérive, remplit les dix colonnes, puis ajuste, efface et réajuste. Pour chaque niveau de bruit, il recommence vingt fois et compte les erreurs.

:::python
```python
import numpy as np

rng = np.random.default_rng(0)
VRAIS = {1, 2, 6}                       # les colonnes x, v et x^3
H = 0.05                                # une image toutes les 0,05 s

def acc(x, v):
    return -4 * x - 0.5 * v - x ** 3

def film(x, v, h=0.001, n=8000):
    images = []
    for i in range(n):
        if i % 50 == 0:
            images.append(x)
        xm = x + h / 2 * v              # le milieu du pas
        vm = v + h / 2 * acc(x, v)
        x = x + h * vm
        v = v + h * acc(xm, vm)
    return np.array(images)

def tableau(x):
    v = (x[2:] - x[:-2]) / (2 * H)
    y = (x[2:] - 2 * x[1:-1] + x[:-2]) / H ** 2
    x = x[1:-1]
    T = np.column_stack([np.ones(len(x)), x, v, x**2, x*v, v**2,
                         x**3, x**2 * v, x * v**2, v**3])
    return T, y

def trier(T, y, s):
    A = T / np.sqrt((T ** 2).mean(axis=0))        # la même échelle
    garde = np.arange(A.shape[1])
    while len(garde) > 0:
        B = A[:, garde]
        c = np.linalg.solve(B.T @ B, B.T @ y)     # les équations normales
        bons = np.abs(c) >= s
        if bons.all():
            break
        garde = garde[bons]
    return set(garde.tolist())

films = [film(2, 0), film(-1, 3), film(1, -2), film(0.5, 0)]
for e in (0, 0.0005, 0.002, 0.01):
    fantomes, perdus = 0, 0
    for essai in range(20):
        morceaux = [tableau(x + e * rng.normal(size=len(x))) for x in films]
        T = np.vstack([m[0] for m in morceaux])
        y = np.concatenate([m[1] for m in morceaux])
        garde = trier(T, y, 0.3)
        fantomes += len(garde - VRAIS)
        perdus += len(VRAIS - garde)
    print(f'bruit {e:.4f}   fantômes {fantomes / 20:.2f}   perdus {perdus / 20:.2f}')
```
:::

Lis les deux colonnes de nombres : ce sont des moyennes par essai. À partir de quel bruit la loi change-t-elle ? Change ensuite le seuil 0,3, puis relance. Que gagnes-tu d'un côté, et que perds-tu de l'autre ? Les quatre films ont des départs différents : avec un seul, les colonnes se ressembleraient davantage.

Un autre danger ne vient pas du bruit. Si la loi contient un sinus et que la liste s'arrête à $x^3$, la méthode rend un mélange de $x$ et de $x^3$. Dans le cas idéal $x - \frac{x^3}{6}$, l'erreur est de 1 % à 1 radian. À 3 radians, la formule donne $-1{,}5$, et le vrai sinus environ $0{,}14$. Même le signe est faux.

L'article de 2016 essaie la méthode sur des oscillateurs, sur le système chaotique de Lorenz et sur l'écoulement derrière un obstacle. Ces essais viennent des auteurs de la méthode. Sur ton système, il faut refaire le contrôle.

:::point id=P4 type=nombre reponse="10"
Une loi prend 5 % de période de retard à chaque période. Après combien de périodes a-t-elle une demi-période de retard ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Voici un film, trouvez la loi »"
Un capteur suit une pièce qui vibre. On te demande une loi, et une raison d'y croire.

--- solution ---

Raisonne d'abord dans l'ordre. Quel est le bruit du capteur, et quel pas en découle ? Quels termes la physique suggère-t-elle : ressort, frottement, moteur ? Quel est le plus petit effet attendu, et dépasse-t-il deux fois l'erreur sur les coefficients ? Garde enfin un film de côté, avec un départ plus fort.

Puis dis-le en deux phrases : « Je pars d'une liste courte tirée de la physique, j'ajuste, j'efface les petits termes et je réajuste. Je ne crois la loi que si elle prédit un départ qu'elle n'a pas vu, et j'annonce jusqu'à quelle amplitude je l'ai vérifiée. »
:::

## Récapitulatif {#S7}

:::resume
- La méthode choisit dans la liste, elle n'invente rien.
- Pas trop court : bruit. Pas trop long : courbure.
- Même échelle, puis ajuster, effacer, réajuster.
- Un seuil sûr demande des coefficients peu déplacés par le bruit.
- Effet du bruit : partir d'une loi connue, compter les erreurs.
- Une loi se juge sur un mouvement nouveau.
:::

:::references
- [brunton-2016] couvre : la méthode SINDy et ses essais sur des oscillateurs, le système de Lorenz et un écoulement. En anglais.
:::
