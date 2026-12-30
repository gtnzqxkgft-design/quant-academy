## Le télégramme {#S1}

:::presentation
Tu vas construire un petit modèle de langage, sans réseau, avec des comptes. Il découpe un texte, devine la suite, et écrit. Tout ce que tu comprends ici reste vrai pour les plus grands modèles.
:::

:::objectifs
- Découper un texte en jetons, par fusions.
- Donner une chance à chaque suite possible.
- Mesurer la surprise d'un modèle.
- Régler le hasard quand il écrit.
:::

## Découper en jetons {#S2}

:::definition id=def-jeton titre="Jeton"
Un morceau de texte qui a un numéro dans le vocabulaire du modèle. Un mot fréquent forme souvent un seul jeton. Un mot rare en forme plusieurs.
:::

:::methode titre="Le découpage par fusions (BPE)"
1. Coupe le texte en lettres.
2. Compte toutes les paires de voisins.
3. Remplace la plus fréquente par un seul symbole.
4. Recommence jusqu'à la taille de vocabulaire voulue.
:::

Le début d'une fable de La Fontaine. Lance, et regarde ce que les fusions découvrent toutes seules. Le trait bas marque un espace.

:::python
```python
TEXTE = """maître corbeau sur un arbre perché tenait en son bec un fromage maître renard par l'odeur
alléché lui tint à peu près ce langage hé bonjour monsieur du corbeau que vous êtes joli que vous me
semblez beau sans mentir si votre ramage se rapporte à votre plumage vous êtes le phénix des hôtes de
ces bois à ces mots le corbeau ne se sent pas de joie et pour montrer sa belle voix il ouvre un large
bec laisse tomber sa proie le renard s'en saisit et dit mon bon monsieur apprenez que tout flatteur
vit aux dépens de celui qui l'écoute cette leçon vaut bien un fromage sans doute le corbeau honteux
et confus jura mais un peu tard qu'on ne l'y prendrait plus"""

def meilleure(t):
    c = {}
    for a, b in zip(t, t[1:]):
        c[a, b] = c.get((a, b), 0) + 1
    return max(sorted(c), key=c.get)

def fusionner(t, a, b):
    s = []
    for x in t:
        if s and s[-1] == a and x == b:
            s[-1] = a + b
        else:
            s.append(x)
    return s

t = list(TEXTE.replace('\n', '_').replace(' ', '_'))
print(len(t), 'symboles au départ,', len(set(t)), 'différents')
nouveaux = []
for tour in range(60):
    a, b = meilleure(t)
    t = fusionner(t, a, b)
    nouveaux.append(a + b)
print('premières fusions :', *nouveaux[:10])
print('les plus longues  :', *sorted(nouveaux, key=len)[-6:])
print(len(t), 'symboles après 60 fusions')
print('début du texte    :', *t[:16])
```
:::

Personne ne lui a appris le français. Pourtant, il trouve d'abord des **fins de mots** : `e_`, `s_`, `n_`, `t_`. Puis des morceaux courants, comme `ou` et `en`. Et comme le héros revient souvent, `e_corbeau_` finit par devenir un seul symbole. Le texte est passé de 654 symboles à 336, sans rien perdre.

:::point id=P1 type=nombre reponse="65"
Un texte de 80 symboles. Une paire est fusionnée 15 fois. Combien de symboles reste-t-il ?
:::

## Deviner le suivant {#S3}

:::definition id=def-modele titre="Modèle de langage"
Il reçoit un début de texte, et donne une chance à chaque suite possible. La chance d'un texte entier est le produit : $P(m_1 \dots m_n) = \prod_i P(m_i \mid m_1 \dots m_{i-1})$.
:::

:::propriete id=prop-comptes titre="Pourquoi les comptes sont le meilleur choix"
Après un mot, les suites possibles apparaissent avec les parts $f_1, \dots, f_k$. Parmi toutes les façons de donner des chances $p_1, \dots, p_k$, celle qui rend la surprise moyenne $-\sum_i f_i \ln p_i$ la plus petite est $p_i = f_i$.
:::

:::demonstration de=prop-comptes
On compare une surprise quelconque à celle des comptes : la différence vaut $\sum_i f_i \ln \frac{f_i}{p_i} = -\sum_i f_i \ln \frac{p_i}{f_i}$. Or $\ln x \le x - 1$ pour tout $x > 0$. La différence est donc au moins $-\sum_i f_i \left(\frac{p_i}{f_i} - 1\right) = 1 - \sum_i p_i \ge 0$. Elle est nulle quand $p_i = f_i$. (On ne garde que les suites déjà vues, pour lesquelles $f_i > 0$.)
:::

:::point id=P2 type=nombre reponse="25" unite="%"
Une suite a été vue 30 fois sur 120. Quelle chance lui donnes-tu, en % ?
:::

## Mesurer la surprise {#S4}

:::propriete id=prop-perplexite titre="Surprise et perplexité"
La surprise d'un mot de chance $p$ vaut $-\log_2 p$ bits. Pour un texte de $n$ mots, la **perplexité** est $2$ puissance la surprise moyenne. Elle vaut aussi $P(m_1 \dots m_n)^{-1/n}$ : l'inverse de la chance moyenne, au sens du produit.
:::

:::demonstration de=prop-perplexite
La somme des surprises est $-\sum_i \log_2 p_i = -\log_2 \prod_i p_i = -\log_2 P$. La moyenne vaut $-\frac{1}{n}\log_2 P = \log_2 P^{-1/n}$. En prenant 2 puissance ce nombre, on retrouve $P^{-1/n}$.
:::

:::attention
Une perplexité se compare seulement entre modèles qui ont le même découpeur, et sur le même texte neuf.
:::

:::point id=P3 type=nombre reponse="8"
Le modèle donnait au vrai mot une chance de 0,125. Quelle est sa perplexité ?
:::

## Écrire un texte {#S5}

La même fable. Cette fois, on devine la **lettre** suivante, d'après les dernières lettres. Combien de lettres faut-il regarder ?

:::python
```python
import random

TEXTE = """maître corbeau sur un arbre perché tenait en son bec un fromage maître renard par l'odeur
alléché lui tint à peu près ce langage hé bonjour monsieur du corbeau que vous êtes joli que vous me
semblez beau sans mentir si votre ramage se rapporte à votre plumage vous êtes le phénix des hôtes de
ces bois à ces mots le corbeau ne se sent pas de joie et pour montrer sa belle voix il ouvre un large
bec laisse tomber sa proie le renard s'en saisit et dit mon bon monsieur apprenez que tout flatteur
vit aux dépens de celui qui l'écoute cette leçon vaut bien un fromage sans doute le corbeau honteux
et confus jura mais un peu tard qu'on ne l'y prendrait plus""".replace('\n', ' ')

def compter(n):
    c = {}
    for i in range(len(TEXTE) - n):
        suite = c.setdefault(TEXTE[i:i + n], {})
        suite[TEXTE[i + n]] = suite.get(TEXTE[i + n], 0) + 1
    return c

def ecrire(n, longueur=70, temperature=1.0):
    random.seed(1)
    c, s = compter(n), TEXTE[:n]
    while len(s) < longueur:
        suite = c.get(s[len(s) - n:], {' ': 1})
        lettres = sorted(suite)
        s += random.choices(lettres, [suite[x] ** (1 / temperature) for x in lettres])[0]
    return s

for n in (0, 1, 2, 3, 5):
    print(f'{n} lettre(s) :', ecrire(n))
print()
for temperature in (0.1, 1, 5):
    print(f'température {temperature:<4}:', ecrire(2, temperature=temperature))
```
:::

Sans mémoire, c'est du bruit. Avec une lettre, des morceaux se prononcent. Avec deux, on croit lire du français. Avec cinq, il recolle des bouts de la fable : **il récite**. Plus on regarde loin, plus il faudrait de texte pour voir chaque cas assez souvent. C'est la limite des comptes, et la raison d'être des réseaux.

Regarde aussi la température. À 0,1, il tourne en rond. À 5, il devient plus fantaisiste.

:::point id=P4 type=nombre reponse="4"
Le score d'un mot est 4, la température 2. On prend une puissance de 2 après avoir divisé. Quel poids obtient-on ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Estimez le coût de notre assistant »"
10 000 questions par mois, avec chacune un extrait de document.

--- solution ---

« Je compte des jetons, pas des mots. Je prends cent vraies questions, je les passe dans le découpeur du modèle, et je mesure la moyenne, avec les extraits joints. Je sépare ce qui entre et ce qui sort, car le prix n'est pas le même. Puis je multiplie par 10 000, et j'ajoute une marge pour les textes longs. Attention aux tableaux, aux numéros et aux langues rares : ils font beaucoup de jetons. »
:::

## Récapitulatif {#S7}

:::resume
- Un jeton est un morceau fréquent, avec un numéro.
- Un modèle donne une chance à chaque suite.
- Perplexité : entre combien de mots il hésite.
- Température : basse pour les faits, haute pour les idées.
- Stable ne veut pas dire vrai.
:::

:::references
- [arxiv-bpe] couvre : le découpage des mots rares en morceaux, par fusions. En anglais.
:::
