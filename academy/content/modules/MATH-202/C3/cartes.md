## Deux choses bougent en même temps {#S1}

:::mission ref=K01 kp=MATH-202.C3:temps-direct retour=S5 titre="Une journée sur le bureau d'options"
Une option est un contrat dont le prix dépend du cours d'une action, de l'agitation du marché et du temps qui reste. Tu n'as rien d'autre à savoir sur elle. Contrats fictifs.
--- apres ---
Tu n'as pas eu besoin de la formule du prix. Ses **pentes** suffisent. En salle de marché, elles portent des noms grecs : delta, véga, thêta.
:::

:::predire ref=K02 kp=MATH-202.C3:chaine-temps titre="Un point qui se promène"
Au chapitre 2, on bougeait une entrée à la fois. Ici, un point se déplace : les deux entrées avancent ensemble, chacune à son rythme.
--- apres ---
Chaque pente est multipliée par **sa** vitesse. Puis on additionne.
:::

:::manipuler modele=secante f="(120 + 6*t)*(0.9 - 0.03*t)" lettre=t a=1 a_min=0 a_max=11 a_pas=1 h=0.1 h_crans=-0.1,0.01,0.1 x_min=-1 x_max=12 y_min=60 y_max=120 sans=formule masquer=image nom_x="mois" nom_y="valeur, €" ref=K03 kp=MATH-202.C3:chaine-temps titre="L'action monte, le dollar baisse"
La courbe donne la valeur en euros d'une action fictive cotée en dollars. Déplace le point, et regarde la pente.
--- apres ---
L'action monte toujours en dollars. Mais après le mois $5$, le dollar perd plus vite qu'elle ne gagne.
:::

:::estompe ref=K05 kp=MATH-202.C3:chaine-temps montrer=0 titre="Pourquoi ça marche"
**L'idée** : sur un tout petit temps, le relief est presque un plan. On estime la variation, puis on divise par la durée.
--- etape but="Estimer" ---
$f(M + \Delta) - f(M) \approx \nabla f \cdot \Delta$, avec un reste très petit devant $\Delta$.
--- etape but="Diviser par la durée" ---
$\frac{\Delta}{s}$ tend vers la vitesse $M'(t)$.
--- etape but="Oublier le reste" ---
Divisé par $s$, il tend vers $0$. Il reste $\nabla f \cdot M'(t)$.
:::

:::carte ref=K04/1 kp=MATH-202.C3:chaine-temps lire=prop-chaine titre="La règle de la chaîne"
Un point $M(t)$ se déplace sur la carte. La vitesse à laquelle $f$ varie sous lui est
$$g'(t) = \nabla f(M(t)) \cdot M'(t)$$
C'est la **règle de la chaîne** : pente fois vitesse, pour chaque entrée, et on additionne.
:::

:::piege ref=K06 kp=MATH-202.C3:chaine-temps confiance=oui titre="Où prendre les pentes ?"
Le temps $t$, le point $M(t)$, la vitesse $M'(t)$ : trois choses faciles à confondre.
--- apres ---
$t$ dit **quand**. $M(t)$ dit **où**, et c'est là qu'on calcule le gradient. $M'(t)$ dit à quelle vitesse.
:::

:::predire ref=K07 kp=MATH-202.C3:temps-direct titre="Rien n'a bougé, et pourtant"
Retour au bureau d'options. Journée calme.
--- apres ---
Le temps agit de deux façons : il fait bouger les entrées, et il agit **directement** sur le prix.
:::

:::classer ref=K09 kp=MATH-202.C3:temps-direct titre="Qui a fait bouger le prix ?"
$x$ et $y$ dépendent du temps. Et $f$ dépend de $t$, de $x$ et de $y$.
:::

:::carte ref=K08/1 kp=MATH-202.C3:temps-direct lire=prop-temps-direct titre="L'effet direct s'ajoute"
Si $f$ dépend aussi du temps, on ajoute un terme :
$$g'(t) = \partial_t f + \partial_x f\,x'(t) + \partial_y f\,y'(t)$$
$\partial_t f$ : tout le reste est bloqué. $g'(t)$ : tout bouge.
:::

:::recap refs=P1 titre="Sans regarder"
:::

## Rester sur une ligne {#S2}

:::manipuler modele=secante f="2 + 12*t - 3*t^2" lettre=t a=0.5 a_min=0 a_max=3 a_pas=0.5 h=0.1 h_crans=-0.1,0.01,0.1 x_min=-0.5 x_max=3.5 y_min=-8 y_max=16 sans=formule masquer=derivee nom_x="heure" nom_y="altitude" ref=K10 kp=MATH-202.C3:ligne-suivie titre="Quand le chemin est-il à plat ?"
Un randonneur traverse un relief en ligne droite. La courbe donne son altitude au fil du temps.
--- apres ---
À cet instant, le gradient et la vitesse sont à angle droit. Leur produit scalaire est nul.
:::

:::piege ref=K13 kp=MATH-202.C3:ligne-suivie confiance=oui figure=touche titre="Toucher n'est pas suivre"
Le même trajet, vu sur la carte. En B, la pente est nulle.
--- apres ---
Pour **suivre** une ligne, il faut une pente nulle tout le temps, pas une seule fois.
:::

:::estompe ref=K11 kp=MATH-202.C3:ligne-suivie montrer=0 titre="Le gradient est à angle droit"
**L'idée** : le chapitre 2 te l'a montré sur la carte. Maintenant, tu peux le prouver.
--- etape but="Suivre la ligne" ---
$g(t) = f(M(t)) = k$, tout le temps.
--- etape but="Dériver" ---
$g$ est constante, donc $g'(t) = 0$.
--- etape but="Conclure" ---
$\nabla f \cdot M'(t) = 0$ : le gradient est perpendiculaire à la vitesse, donc à la ligne.
:::

:::carte ref=K12/1 kp=MATH-202.C3:ligne-suivie lire=prop-perpendiculaire titre="La direction d'une ligne de niveau"
Le gradient est **perpendiculaire** à la ligne de niveau. Si $x$ avance de $1$ sur la ligne, $y$ doit compenser : les deux effets s'annulent.
:::

:::pont ref=K14 kp=MATH-202.C3:ligne-suivie domaine=finance titre="À prix constant"
Mêmes pentes que dans la mission : $0{,}50$ € par euro de cours, $0{,}15$ € par point d'agitation. Le temps est arrêté.
--- apres ---
C'est la pente d'une ligne de niveau, dessinée sur la carte « cours, agitation ».
:::

:::recap refs=P2,K04/2 titre="Sans regarder"
:::

## Des fonctions dans des fonctions {#S3}

:::predire ref=K15 kp=MATH-202.C3:composee figure=routes titre="Compter les routes"
Le schéma se lit de gauche à droite : qui agit sur qui.
--- apres ---
Chaque route est une façon d'agir. En oublier une, c'est oublier une partie de l'effet.
:::

:::exemple ref=K16 kp=MATH-202.C3:composee pourquoi_apres=2 titre="Une somme par route"
$z = u^2v$, $u = x + 2y$, $v = xy$. On cherche $\partial_x z$ en $(1 \,; 1)$, où $u = 3$ et $v = 1$.
--- etape but="La route par u" ---
$\partial_u z \times \partial_x u = 2uv \times 1 = 6$.
--- etape but="La route par v" ---
$\partial_v z \times \partial_x v = u^2 \times y = 9$.
--- etape but="Additionner" ---
$6 + 9 = 15$.
:::

:::carte ref=K17/1 kp=MATH-202.C3:composee lire=prop-composee titre="La règle, en une phrase"
Le long d'une route, on **multiplie** les pentes. Entre les routes, on **additionne**. C'est la même règle qu'avec le temps : $t$ a seulement été remplacé par $x$.
:::

:::predire ref=K18 kp=MATH-202.C3:taux-relatifs titre="Deux croissances à la fois"
La valeur en euros est un **produit** : cours en dollars, fois prix du dollar.
--- apres ---
Pour un produit, les taux s'ajoutent. Voyons pourquoi, et jusqu'où c'est vrai.
:::

:::estompe ref=K19 kp=MATH-202.C3:taux-relatifs montrer=0 titre="La preuve par le logarithme"
**L'idée** : un logarithme change un produit en somme, et une somme se dérive terme à terme.
--- etape but="Prendre le logarithme" ---
$\ln P = \ln x + \ln y$.
--- etape but="Dériver chaque terme" ---
$\frac{P'}{P} = \frac{x'}{x} + \frac{y'}{y}$.
:::

:::carte ref=K20/1 kp=MATH-202.C3:taux-relatifs lire=prop-taux titre="Les exposants comptent"
Le **taux de croissance** de $x$ est $\frac{x'}{x}$. Pour $x^a y^b$, les taux s'additionnent, chacun multiplié par son exposant.
:::

:::piege ref=K21 kp=MATH-202.C3:taux-relatifs confiance=oui titre="Une année entière"
Données réelles de 2025, dividendes réinvestis : le fonds SPY et le cours de l'euro.
--- apres ---
Les taux **instantanés** s'ajoutent. Les pourcentages d'une année, non : on multiplie ou on divise les coefficients. Un résultat passé ne dit rien de la suite.
:::

:::recap refs=P3,K08/2 titre="Sans regarder"
:::

## Du premier point au dernier {#S4}

:::python kp=MATH-202.C3:chaine-temps titre="Additionner les petits pas"
```python
def total(n):
    s = 0
    for i in range(n):
        t = i / n
        x, y = 2 * t, t + 1
        s += (2 * x * y * 2 + x**2 * 1) / n
    return round(s, 2)

print(total(10), total(100), total(1000))
```
```sortie
7.02 7.9 7.99
```
--- apres ---
On additionne « pente fois petit pas » le long du chemin. On s'approche de $8$ : c'est $f$ à l'arrivée, moins $f$ au départ.
:::

:::predire ref=K22 kp=MATH-202.C3:accroissements-segment titre="Au pire, combien ?"
On ne connaît pas $f$. On sait seulement qu'elle n'est jamais très raide.
--- apres ---
Une pente bornée limite l'écart entre deux points, même éloignés. C'est ainsi qu'on garantit une marge de sécurité.
:::

:::carte ref=K23/1 kp=MATH-202.C3:accroissements-segment lire=prop-segment titre="Borner un écart"
Si $\lVert \nabla f \rVert \leq m$ sur tout le segment de $A$ à $B$, alors l'écart entre $f(A)$ et $f(B)$ est d'au plus $m$ fois la distance $AB$.
:::

:::piege ref=K24 kp=MATH-202.C3:accroissements-segment confiance=oui titre="Les deux îles"
Sur une île, tout est plat. Sur l'autre aussi.
--- apres ---
« Pente nulle, donc constante » demande un domaine d'un seul tenant. Sinon, chaque morceau garde sa propre valeur.
:::

:::pont ref=K25 kp=MATH-202.C3:taux-relatifs domaine=physique titre="Écraser sans rien perdre"
Forge fictive. Le métal ne se comprime presque pas : ce qu'on ôte en hauteur part en largeur.
--- apres ---
On suit une ligne de niveau du volume. Les taux s'annulent : $2\frac{r'}{r} + \frac{h'}{h} = 0$.
:::

:::travail duree=30 titre="Trois causes, un effet"
Choisis une grandeur que tu suis et qui dépend de deux choses au moins : une facture, un temps de trajet, le prix d'un billet. Explique sa dernière variation en morceaux.
--- grille ---
- Les entrées qui ont bougé sont nommées, avec leur variation.
- Une pente est estimée pour chacune.
- Les effets sont additionnés, l'effet direct du temps compris s'il y en a un.
- L'écart avec la vraie variation est écrit.
--- apres ---
Une analyse de résultats en entreprise a cette forme : effet prix, effet volume, et un reste à expliquer.
:::

:::recap refs=P4,K20/2 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K26 kp=MATH-202.C3:ligne-suivie titre="À toi : l'échelle qui glisse"
**Par où attaquer** : la longueur ne change pas. Le point $(x \,; y)$ suit une ligne de niveau de $x^2 + y^2$.
:::

:::carte ref=K27 kp=MATH-202.C3:composee titre="À toi : base et exposant bougent"
**Par où attaquer** : $t$ apparaît à deux places. Dérive chaque place à son tour, puis additionne.
:::

:::carte ref=K28 kp=MATH-202.C3:chaine-temps titre="À toi : suivre le gradient"
**Par où attaquer** : la vitesse **est** le gradient. Que devient le produit scalaire ?
:::

:::carte ref=K29 kp=MATH-202.C3:chaine-temps titre="À toi : une valeur sans formule"
**Par où attaquer** : l'égalité est vraie pour tout $t$. Tu as le droit de la dériver.
:::

:::carte ref=K30 kp=MATH-202.C3:accroissements-segment confiance=oui titre="À toi : toujours constante ?"
**Par où attaquer** : relis la preuve de la borne. Par où passe-t-elle ?
:::
