## L'atelier {#S1}

:::presentation
Une machine à images ne dessine pas. Elle nettoie. Tu vas comprendre pourquoi cela suffit pour créer, le programmer sur un petit exemple, puis apprendre à t'en servir sans tromper personne.
:::

:::objectifs
- Mélanger une image et du bruit, avec la bonne règle.
- Revenir en arrière quand le bruit est deviné.
- Expliquer comment une phrase guide l'image.
- Reconnaître un usage risqué, et poser des règles simples.
:::

## Noyer une image {#S2}

:::definition id=def-diffusion titre="Diffusion"
On abîme une image $x_0$ avec du bruit $b$ : $x_t = \sqrt{g_t}\,x_0 + \sqrt{1 - g_t}\,b$. Au départ, $g$ vaut presque $1$. À la fin, presque $0$. Un modèle apprend le chemin inverse.
:::

:::propriete id=prop-force titre="Pourquoi deux racines"
Si l'image et le bruit ont chacun une variance de $1$ et sont indépendants, le mélange $\sqrt{g}\,x_0 + \sqrt{1 - g}\,b$ a lui aussi une variance de $1$, pour tout $g$.
:::

:::demonstration de=prop-force
Multiplier par $\sqrt{g}$ multiplie la variance par $g$. Par indépendance, les variances s'ajoutent : $g \times 1 + (1 - g) \times 1 = 1$. Le modèle reçoit donc toujours des nombres de la même taille, que l'image soit nette ou noyée.
:::

:::point id=P1 type=nombre reponse="11"
On garde 0,8 fois l'image, et on ajoute 0,6 fois le bruit. Un point de l'image vaut 10, le bruit vaut 5. Quelle est la nouvelle valeur ?
:::

## Apprendre à nettoyer {#S3}

:::methode titre="Une étape de nettoyage"
1. Le modèle devine le bruit : $\hat b$.
2. L'image probable : $\hat x_0 = \frac{x_t - \sqrt{1 - g_t}\,\hat b}{\sqrt{g_t}}$.
3. On remet un peu moins de bruit qu'avant : $x_{t-1} = \sqrt{g_{t-1}}\,\hat x_0 + \sqrt{1 - g_{t-1}}\,\hat b$.
4. On recommence.
:::

Une photo a trop de points pour ton téléphone. On prend donc un dessin fait de points. Le modèle voit des points posés sur un visage, abîmés plus ou moins fort. Ensuite, on lui donne 300 points **au hasard**.

:::python
```python
import numpy as np

rng = np.random.default_rng(0)

def modele_a_copier(n):                              # des points posés sur un visage
    a = rng.uniform(np.pi * 1.15, np.pi * 1.85, n)   # la bouche : un arc
    x = np.stack([1.1 * np.cos(a), 1.1 * np.sin(a) + 0.1], axis=1)
    k = rng.integers(0, 4, n)                        # un quart des points pour chaque oeil
    x[k == 0], x[k == 1] = (-0.6, 0.8), (0.6, 0.8)
    return x + rng.normal(0, 0.05, (n, 2))

def dessiner(x):
    grille = [[' '] * 36 for _ in range(12)]
    for a, b in x:
        i, j = int(round(6 - b * 4)), int(round(17 + a * 9))
        if 0 <= i < 12 and 0 <= j < 36:
            grille[i][j] = '*'
    print('\n'.join(''.join(ligne).rstrip() for ligne in grille))

T, H = 40, 64                                        # niveaux de bruit, taille du réseau
g = np.cos(np.linspace(0.02, 1, T + 1) * np.pi / 2) ** 2
g[T] = 0.001                                         # à la fin, presque plus d'image

def entree(x, t):                                    # le point, et le niveau de bruit
    u = t[:, None] / T
    return np.concatenate([x, np.sin(3 * u), np.cos(3 * u), np.sin(9 * u), np.cos(9 * u), np.ones_like(u)], axis=1)

P = [rng.normal(0, s, t) for s, t in ((0.37, (7, H)), (0.12, (H, H)), (0.01, (H, 2)))]

def deviner(e):                                      # quel bruit a été ajouté ?
    h1 = np.tanh(e @ P[0])
    h2 = np.tanh(h1 @ P[1])
    return h1, h2, h2 @ P[2]

M, C = [0 * p for p in P], [0 * p for p in P]
tours = 3000
for k in range(1, tours + 1):
    x, b, t = modele_a_copier(192), rng.normal(0, 1, (192, 2)), rng.integers(1, T + 1, 192)
    part = g[t][:, None]
    e = entree(np.sqrt(part) * x + np.sqrt(1 - part) * b, t)      # on abîme
    h1, h2, devine = deviner(e)
    if k in (1, 200, tours):
        print(f'tour {k:4d}   erreur {((devine - b) ** 2).mean():.2f}')
    d = (devine - b) / 192                                        # puis on corrige
    d2 = d @ P[2].T * (1 - h2 ** 2)
    d1 = d2 @ P[1].T * (1 - h1 ** 2)
    for i, G in enumerate((e.T @ d1, h1.T @ d2, h2.T @ d)):
        M[i], C[i] = 0.9 * M[i] + 0.1 * G, 0.99 * C[i] + 0.01 * G ** 2
        P[i] -= 0.01 * (1 - k / (tours + 100)) * M[i] / (1 - 0.9 ** k) / (np.sqrt(C[i] / (1 - 0.99 ** k)) + 1e-8)

print('\nle départ : 300 points au hasard')
x = rng.normal(0, 1, (300, 2))
dessiner(x)
for t in range(T, 0, -1):                                         # on nettoie, pas à pas
    b = deviner(entree(x, np.full(len(x), t)))[2]
    net = np.clip((x - np.sqrt(1 - g[t]) * b) / np.sqrt(g[t]), -2, 2)
    x = np.sqrt(g[t - 1]) * net + np.sqrt(1 - g[t - 1]) * b
print("\nl'arrivée : les mêmes points, après", T, 'étapes')
dessiner(x)
```
:::

Personne n'a dessiné cette bouche ni ces yeux. Les points sont partis de n'importe où, et le réseau les a poussés, quarante fois de suite, vers ce qu'il avait appris. Quelques points se perdent : le réseau est minuscule. Et regarde l'erreur : elle s'arrête à 0,19 et ne deviendra jamais nulle. Une partie du bruit est impossible à deviner.

:::point id=P2 type=nombre reponse="4"
Valeur abîmée : 3,8. Le mélange était 0,8 fois l'image, plus 0,6 fois le bruit. Le modèle devine un bruit de 1. Quelle était la valeur de l'image ?
:::

## Obéir à une phrase {#S4}

:::definition id=def-guidage titre="Guidage"
Le modèle devine le bruit deux fois : $\hat b_0$ sans la phrase, $\hat b_1$ avec. On utilise $\hat b = \hat b_0 + s\,(\hat b_1 - \hat b_0)$. Plus $s$ est grand, plus l'image colle à la phrase, et moins elle est naturelle.
:::

:::attention
Même phrase, même réglage, même départ : même image. Note toujours le numéro de départ.
:::

:::point id=P3 type=nombre reponse="6"
Sans la phrase, le modèle répond 1. Avec, il répond 2. On part de « sans » et on ajoute 5 fois l'écart. Quel est le résultat ?
:::

## Usages et risques {#S5}

:::methode titre="Avant de publier une image artificielle"
1. **Personne** : un visage ou une voix reconnaissable ? Il faut un accord écrit.
2. **Public** : peut-on croire que c'est réel ? On le signale.
3. **Droits** : œuvre, marque, personnage ? On cherche, puis on demande.
4. **Trace** : la phrase, l'outil, la date et le numéro de départ, dans un dossier.
:::

:::attention
En Europe, la loi demande de signaler les images, sons et vidéos truqués qui ressemblent à du réel. Les règles et leurs dates évoluent : relis la page de la Commission avant une campagne, et fais vérifier par un juriste.
:::

:::point id=P4 type=nombre reponse="75" unite="%"
Un détecteur lance 40 alertes. 30 concernent de vraies images artificielles. Quelle part des alertes est juste, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Remplaçons notre photographe »"
Le directeur a vu une démonstration.

--- solution ---

« Pour des fonds, des ambiances, des essais de composition, oui : on gagne du temps. Pour nos produits, non : le client doit voir l'objet réel, et une image inventée peut le tromper. Pour nos équipes, il faut leur accord. Je propose un mois d'essai sur les visuels internes : le temps gagné, le nombre d'images refusées, et l'avis du photographe, qui est le mieux placé pour voir ce qui cloche. On décide ensuite. »
:::

## Récapitulatif {#S7}

:::resume
- On abîme de vraies images, le modèle devine le bruit.
- Créer : partir du bruit, nettoyer pas à pas.
- La phrase guide : on exagère son effet.
- Un détecteur est un indice, jamais une preuve.
- Accord, mention, droits, trace.
:::

:::references
- [arxiv-diffusion] couvre : abîmer une image, apprendre à deviner le bruit, revenir pas à pas. En anglais.
- [commission-ia-transparence] couvre : signaler les contenus artificiels. En anglais.
:::
