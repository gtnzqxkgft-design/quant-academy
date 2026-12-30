## La machine {#S1}

:::presentation
Tu vas lire, comprendre et modifier un vrai transformeur : cent lignes de Python, sans aucune bibliothèque d'IA. L'aller, le retour, l'entraînement, l'écriture. C'est le même plan que les grands modèles, en minuscule.
:::

:::objectifs
- Suivre la taille des tableaux, de la lettre aux chances.
- Vérifier une pente écrite à la main.
- Lire deux pertes, et reconnaître un entraînement qui échoue.
- Écrire la boucle qui fait parler le modèle.
:::

## Assembler le modèle {#S2}

:::methode titre="L'aller"
1. $x$ : la ligne de la lettre, plus la ligne de sa place.
2. $x_1 = x + \text{Attention}(x)$, avec le masque.
3. $x_2 = x_1 + \text{Réseau}(x_1)$.
4. $p = \text{parts}(x_2 S)$ : une chance par lettre, à chaque place.
:::

:::attention
Écris les tailles à côté de chaque ligne. La plupart des fautes sont des tailles qui « marchent » par hasard.
:::

:::point id=P1 type=nombre reponse="320"
30 lettres, 10 places, 8 nombres pour chacune. Combien de nombres dans les deux premiers tableaux ?
:::

## Remonter la pente {#S3}

:::propriete id=prop-sortie titre="L'erreur à la sortie"
Les chances viennent de scores $z$ par $p_i = \frac{e^{z_i}}{\sum_j e^{z_j}}$, et la perte vaut $-\ln p_v$, où $v$ est la bonne réponse. Alors la pente de la perte par rapport à $z_i$ vaut $p_i - 1$ si $i = v$, et $p_i$ sinon.
:::

:::demonstration de=prop-sortie
La perte s'écrit $-z_v + \ln \sum_j e^{z_j}$. Le premier terme a pour pente $-1$ quand $i = v$, et $0$ sinon. Le second a pour pente $\frac{e^{z_i}}{\sum_j e^{z_j}} = p_i$. On additionne.
:::

:::definition id=def-mesure titre="Pente mesurée"
On bouge un seul poids de $h$ vers le haut, puis de $h$ vers le bas : $\frac{f(w + h) - f(w - h)}{2h}$. C'est lent, mais presque impossible à rater. On s'en sert pour contrôler la formule.
:::

:::point id=P2 type=nombre reponse="-0.75"
Le modèle a donné à la bonne lettre une chance de 0,25. Quelle erreur part en arrière depuis cette lettre ?
:::

## Suivre la perte {#S4}

Voici tout le programme. Il contrôle trois pentes, s'entraîne, écrit, puis recommence **sans le masque**. Lance, puis lis les deux tableaux.

:::python
```python
import numpy as np

TEXTE = """maître corbeau sur un arbre perché tenait en son bec un fromage maître renard par l'odeur
alléché lui tint à peu près ce langage hé bonjour monsieur du corbeau que vous êtes joli que vous me
semblez beau sans mentir si votre ramage se rapporte à votre plumage vous êtes le phénix des hôtes de
ces bois à ces mots le corbeau ne se sent pas de joie et pour montrer sa belle voix il ouvre un large
bec laisse tomber sa proie le renard s'en saisit et dit mon bon monsieur apprenez que tout flatteur
vit aux dépens de celui qui l'écoute cette leçon vaut bien un fromage sans doute le corbeau honteux
et confus jura mais un peu tard qu'on ne l'y prendrait plus""".replace('\n', ' ')
lettres = sorted(set(TEXTE))
K, L, d = len(lettres), 16, 32                  # lettres possibles, longueur lue, taille
donnees = np.array([lettres.index(x) for x in TEXTE])
appris, neuf = donnees[:560], donnees[560:]

def creer():
    rng = np.random.default_rng(0)
    tailles = dict(E=(K, d), Q=(L, d), q=(d, d), k=(d, d), v=(d, d), o=(d, d), a=(d, 64), b=(64, d), s=(d, K))
    return {nom: rng.normal(0, 0.08, t) for nom, t in tailles.items()}

def parts(z):
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)

def avant(P, X, masque=True):
    n = X.shape[1]
    x = P['E'][X] + P['Q'][:n]                                  # la lettre et sa place
    q, k, v = x @ P['q'], x @ P['k'], x @ P['v']
    S = q @ k.swapaxes(1, 2) / np.sqrt(d)
    if masque:
        S = S + np.triu(np.full((n, n), -1e9), 1)               # interdit de voir la suite
    A = parts(S)
    y = A @ v
    x1 = x + y @ P['o']                                         # l'attention, avec son raccourci
    w = np.maximum(0, x1 @ P['a'])
    x2 = x1 + w @ P['b']                                        # le petit réseau, avec le sien
    return parts(x2 @ P['s']), (x, q, k, v, A, y, x1, w, x2)

def croiser(a, b):
    return a.reshape(-1, a.shape[-1]).T @ b.reshape(-1, b.shape[-1])

def pentes(P, X, Y, masque=True):
    p, (x, q, k, v, A, y, x1, w, x2) = avant(P, X, masque)
    place = np.arange(len(X))[:, None], np.arange(X.shape[1]), Y
    perte = -np.log(p[place]).mean()
    p[place] -= 1                                               # chance donnée moins vérité
    e, G = p / Y.size, {}
    G['s'], g = croiser(x2, e), e @ P['s'].T
    r = (g @ P['b'].T) * (w > 0)
    G['b'], G['a'], g = croiser(w, g), croiser(x1, r), g + r @ P['a'].T
    G['o'], dy = croiser(y, g), g @ P['o'].T
    dA = dy @ v.swapaxes(1, 2)
    dS = A * (dA - (A * dA).sum(axis=-1, keepdims=True)) / np.sqrt(d)
    for nom, z in (('v', A.swapaxes(1, 2) @ dy), ('q', dS @ k), ('k', dS.swapaxes(1, 2) @ q)):
        G[nom], g = croiser(x, z), g + z @ P[nom].T
    G['Q'], G['E'] = g.sum(axis=0), np.zeros_like(P['E'])
    np.add.at(G['E'], X, g)
    return perte, G

def paquet(texte, rng, n=16):
    departs = rng.integers(0, len(texte) - L, n)
    return (np.stack([texte[i:i + L] for i in departs]),
            np.stack([texte[i + 1:i + L + 1] for i in departs]))

def entrainer(tours, masque=True):
    P, rng = creer(), np.random.default_rng(1)
    M, C = ({n: 0 * p for n, p in P.items()} for _ in range(2))
    controle = paquet(neuf, np.random.default_rng(2), 40)
    for t in range(1, tours + 1):
        perte, G = pentes(P, *paquet(appris, rng), masque)
        if t in (1, 50, 200, tours):
            print(f'tour {t:4d}   appris {perte:5.2f}   neuf {pentes(P, *controle, masque)[0]:5.2f}')
        for n in P:                                             # la règle Adam
            M[n], C[n] = 0.9 * M[n] + 0.1 * G[n], 0.99 * C[n] + 0.01 * G[n] ** 2
            P[n] -= 0.01 * M[n] / (1 - 0.9 ** t) / (np.sqrt(C[n] / (1 - 0.99 ** t)) + 1e-8)
    return P

def ecrire(P, debut, longueur, masque=True):
    rng, s = np.random.default_rng(2), [lettres.index(x) for x in debut]
    while len(s) < longueur:
        p = avant(P, np.array([s[-L:]]), masque)[0][0, -1]
        s.append(rng.choice(K, p=p))
    return ''.join(lettres[i] for i in s)

# 1. Le contrôle : une pente calculée, la même pente mesurée
P = creer()
X, Y = paquet(appris, np.random.default_rng(5))
G = pentes(P, X, Y)[1]
for nom in ('q', 'v', 'a'):
    P[nom][2, 3] += 1e-4
    droite = pentes(P, X, Y)[0]
    P[nom][2, 3] -= 2e-4
    gauche = pentes(P, X, Y)[0]
    P[nom][2, 3] += 1e-4
    print(f'{nom} : pente calculée {G[nom][2, 3]:.2e}   mesurée {(droite - gauche) / 2e-4:.2e}')
print(sum(p.size for p in P.values()), 'nombres à régler. Au hasard, la perte vaut', round(np.log(K), 2))

# 2. L'entraînement, puis l'écriture
print('\navec le masque')
print(ecrire(entrainer(600), 'maître ', 76))
print('\nsans le masque')
print(ecrire(entrainer(200, masque=False), 'maître ', 76, masque=False))
```
:::

Avec le masque, la perte sur la fable descend. Mais sur la fin du texte, qu'il n'a pas lue, elle **remonte** à 5,48 : pire que le hasard, à 3,5. Il récite, avec six cents lettres pour tout livre. Il écrit pourtant des mots qui se tiennent : « ramage », « vous êtes », « lui tint ».

Sans le masque, tout a l'air merveilleux : 0,13 et 0,49, en trois fois moins de temps. Et il écrit « rerairerore ». Pendant l'entraînement, il lisait la réponse. Seul devant la page, il n'a plus rien à lire.

:::methode titre="Avant de lancer longtemps"
1. Au premier tour, la perte doit être celle du hasard : $\ln K$.
2. Sur un seul petit paquet, elle doit tomber près de zéro.
3. Suis deux pertes, sur l'appris et sur le neuf.
4. Regarde ce qu'il écrit. Toujours.
:::

:::point id=P3 type=nombre reponse="7" unite="bits"
Un modèle neuf choisit entre 128 lettres. Quelle perte doit-il afficher au premier tour, en bits ?
:::

## Le faire parler {#S5}

:::methode titre="La boucle d'écriture"
1. Prends les $L$ dernières lettres.
2. Calcule les chances à la **dernière** place.
3. Tire une lettre, ajoute-la, recommence.
:::

:::attention
Deux modifications à essayer dans le programme : `d = 64`, puis un texte de ton choix, bien plus long. La seconde change beaucoup plus de choses que la première.
:::

:::point id=P4 type=nombre reponse="16"
Le modèle lit 16 lettres au plus. Le texte en a déjà 100. Combien de lettres voit-il pour écrire la suivante ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Racontez-moi votre projet »"
À dire seulement quand tu l'auras réécrit toi-même, à partir d'une page vide.

--- solution ---

« J'ai voulu comprendre ce qu'il y a dans un modèle de langage. J'en ai donc écrit un petit avec NumPy : environ dix mille nombres à régler. J'ai écrit les pentes à la main, et j'en ai contrôlé plusieurs par une mesure. En retirant le masque, j'ai obtenu une perte très basse et un texte absurde : depuis, je me méfie des résultats trop beaux. Il apprend une fable par cœur, il ne sait pas le français. Pour aller plus loin, il faudrait bien plus de texte, et une carte graphique. »
:::

## Récapitulatif {#S7}

:::resume
- Lettre plus place, attention, réseau, chances.
- À la sortie, l'erreur est la chance moins la vérité.
- Une pente se contrôle par une mesure.
- Perte du hasard au départ, deux pertes ensuite.
- Trop beau : cherche la fuite.
:::

:::references
- [arxiv-attention] couvre : le bloc de transformeur et son masque. En anglais.
- [stanford-cs231n] couvre : rétropropagation, contrôle des pentes, suivi d'un entraînement. En anglais.
:::
