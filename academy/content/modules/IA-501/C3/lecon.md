## La feuille de corrections {#S1}

:::presentation
Ajuster un grand modèle demandait autrefois de réécrire tous ses poids. L'idée de LoRA : ne rien réécrire, et apprendre à côté une toute petite correction. Tu vas la compter, la programmer, choisir sa taille, et servir vingt clients avec un seul modèle.
:::

:::objectifs
- Compter les nombres d'une correction de petit rang.
- Calculer la sortie d'une couche corrigée.
- Expliquer pourquoi une seule des deux tables part de zéro.
- Choisir un rang avec un test, et ranger les corrections.
:::

## Compter les nombres {#S2}

:::definition id=def-lora titre="Correction de petit rang"
Une couche gelée contient une table $W$ de $n$ lignes et $m$ colonnes. On la remplace par $W + AB$, où $A$ a $n$ lignes et $k$ colonnes, et $B$ a $k$ lignes et $m$ colonnes. On n'apprend que $A$ et $B$ : $k(n + m)$ nombres au lieu de $nm$. Le nombre $k$ est le **rang** de la correction.
:::

:::point id=P1 type=nombre reponse="8000"
Une table de 1 000 sur 1 000, gelée. Une correction de rang 4. Combien de nombres à apprendre ?
:::

## Corriger sans toucher {#S3}

:::propriete id=prop-zero titre="Une seule table à zéro"
Si $A$ et $B$ sont nulles au départ, elles le restent toujours. Si une seule est nulle, le modèle part intact **et** l'apprentissage démarre.
:::

:::demonstration de=prop-zero
Soit $G$ la pente de l'erreur par rapport à la table corrigée $W + AB$. La règle de la chaîne donne la pente de $A$, qui vaut $G B^{\top}$, et celle de $B$, qui vaut $A^{\top} G$. Si $A = B = 0$, les deux pentes sont nulles : aucun pas ne les fait bouger. Si seulement $B = 0$, alors $AB = 0$, donc rien n'a changé au départ, mais la pente de $B$ vaut $A^{\top} G$, qui n'est pas nulle en général. $B$ bouge au premier pas, et $A$ au suivant.
:::

:::point id=P2 type=nombre reponse="4"
Une couche d'un seul nombre : W vaut 3, A vaut 2, B vaut −1. L'entrée vaut 4. Quelle est la sortie de la couche corrigée ?
:::

## Choisir le rang {#S4}

:::propriete id=prop-rang titre="Ce que le rang limite"
Chaque ligne de $AB$ est un mélange des $k$ lignes de $B$. La correction ne peut donc pousser que dans $k$ directions.
:::

:::demonstration de=prop-rang
La ligne $i$ de $AB$ vaut $a_{i1} b_1 + \dots + a_{ik} b_k$, où $b_1, \dots, b_k$ sont les lignes de $B$. Toutes les lignes sont donc dans l'espace engendré par $k$ vecteurs, qui est de dimension $k$ au plus.
:::

Un réseau a bien appris une tâche, avec 4 000 exemples. La tâche change. On ne dispose que de 200 nouveaux exemples. Dans le premier cas, une seule direction a bougé. Dans le second, tout a bougé.

:::python
```python
import numpy as np

rng = np.random.default_rng(2)
d, H = 40, 48                                        # la table W : 40 lignes, 48 colonnes

def ajuster(P, pentes, tours=300, pas=0.01):         # la descente habituelle (Adam)
    M, S = [0 * p for p in P], [0 * p for p in P]
    for t in range(1, tours + 1):
        for i, G in enumerate(pentes(P)):
            M[i], S[i] = 0.9 * M[i] + 0.1 * G, 0.99 * S[i] + 0.01 * G ** 2
            m, s = M[i] / (1 - 0.9 ** t), S[i] / (1 - 0.99 ** t)
            P[i] = P[i] - pas * (1 - t / (tours + 1)) * m / (np.sqrt(s) + 1e-8)
    return P

def pente(W, X, y):                                  # la pente de l'erreur, pour la table W
    h = np.tanh(X @ W)
    return X.T @ (((h @ tete - y) @ tete.T) * (1 - h * h)) / len(X)

def exemples(regle, n, bruit=0.0):
    X = rng.normal(0, 1, (n, d))
    return X, np.tanh(X @ regle / 3) @ melange + rng.normal(0, bruit, (n, 1))

def erreur(W, X, y):                                 # 100 % : pas mieux que de répondre la moyenne
    return 100 * np.mean((np.tanh(X @ W) @ tete - y) ** 2) / np.var(y)

regle, melange = rng.normal(0, 1, (d, 8)), rng.normal(0, 1, (8, 1))
tete = rng.normal(0, 0.3, (H, 1))
X, y = exemples(regle, 3000)
W, = ajuster([rng.normal(0, 0.2, (d, H))], lambda P: [pente(P[0], X, y)], 400)

changements = {
    'une seule direction change': 1.2 * np.outer(rng.normal(0, 1, d), rng.normal(0, 1, 8)),
    'tout change un peu':         0.5 * rng.normal(0, 1, (d, 8)),
}
for nom, D in changements.items():
    X, y = exemples(regle + D, 200, 0.3)             # 200 exemples de la nouvelle tâche
    test = exemples(regle + D, 2000)
    print(nom)
    print(f'   sans ajuster        {0:5d} nombres   erreur {erreur(W, *test):3.0f} %')
    T, = ajuster([W.copy()], lambda P: [pente(P[0], X, y)])
    print(f'   toute la table      {d * H:5d} nombres   erreur {erreur(T, *test):3.0f} %')
    for k in (1, 8):
        def pentes(P):                               # W est gelée : seuls A et B bougent
            G = pente(W + P[0] @ P[1], X, y)
            return G @ P[1].T, P[0].T @ G
        A, B = ajuster([rng.normal(0, 0.2, (d, k)), np.zeros((k, H))], pentes)
        print(f'   correction, rang {k}  {k * (d + H):5d} nombres   erreur {erreur(W + A @ B, *test):3.0f} %')
```
:::

Une seule direction a changé : 88 nombres font mieux que 1 920, avec 10 % d'erreur contre 20 %. La grande table a assez de liberté pour réciter le bruit des 200 exemples. Quand tout change un peu, c'est l'inverse : le rang 1 est trop étroit, et il faut monter à 8 pour rejoindre la table entière.

Un seul tirage peut mentir. Le même programme, lancé avec huit tirages différents, donne : dans le premier cas, le rang 1 bat la table entière six fois sur huit. Dans le second, la table entière gagne sept fois sur huit, souvent de quelques points. Change le nombre dans `default_rng(2)` pour le voir.

:::point id=P3 type=nombre reponse="8"
Une table de 200 sur 300. La machine peut apprendre 4 000 nombres. Quel rang au maximum ?
:::

## Un modèle, vingt métiers {#S5}

:::methode titre="Ranger une correction"
1. Le nom **et la version** du modèle de départ.
2. Le rang, les couches corrigées, la date.
3. Le score sur le test, avec celui du modèle seul.
4. Les mêmes accès que les données qui l'ont apprise.
:::

:::attention
Une correction n'est pas anonyme. Apprise sur des dossiers, elle peut en réciter des morceaux. Une correction par client permet au moins de la supprimer quand il part.
:::

:::point id=P4 type=nombre reponse="11" unite="Go"
Un modèle de 10 Go, 20 métiers, une correction de 0,05 Go par métier. Quelle mémoire faut-il en tout, en Go ?
:::

## Comme en entretien {#S6}

:::exemple titre="« On n'a qu'une seule carte graphique »"
Et l'équipe voudrait ajuster un modèle ouvert.

--- solution ---

« C'est justement le cas prévu. Je gèle le modèle, et j'apprends une correction de rang 8 sur quelques couches. Les nombres à régler sont des centaines de fois moins nombreux. Je compare trois rangs sur des exemples mis de côté, et je garde le plus petit qui suffit. Je compare aussi à notre meilleure consigne : si la correction ne la bat pas nettement, on ne la met pas en service. Et je note la version exacte du modèle, sinon la correction ne vaudra plus rien au prochain changement. »
:::

## Récapitulatif {#S7}

:::resume
- $W$ gelée, plus $AB$ : $k(n + m)$ nombres.
- $B$ part de zéro, $A$ du hasard.
- Le rang limite les directions.
- On compare trois rangs sur un test.
- Une correction ne sert qu'avec son modèle.
:::

:::references
- [arxiv-lora] couvre : corrections de petit rang ; sur GPT-3, jusqu'à 10 000 fois moins de nombres à apprendre. En anglais.
:::
