## La vieille douche {#S1}

:::presentation
Tu sais calculer toutes les pentes. Reste à avancer : de combien, avec quel élan, et depuis où ? Un bon réseau mal lancé n'apprend rien. Tu vas apprendre à le lancer.
:::

:::objectifs
- Compter les pas, choisir leur taille, reconnaître un pas trop grand.
- Programmer la descente avec élan.
- Expliquer et programmer Adam.
- Choisir la taille des poids de départ.
:::

## La taille du pas {#S2}

:::definition id=def-paquet titre="Descente par paquets"
À chaque pas, on calcule la pente sur un petit paquet d'exemples tirés au sort, au lieu du fichier entier. Un **passage** est terminé quand tous les exemples ont servi une fois.
:::

:::propriete id=prop-facteur titre="La limite du pas"
Soit une perte $\frac{c}{2} w^2$, de courbure $c > 0$. Avec un pas $h$, l'écart au fond est multiplié par $1 - h c$ à chaque pas. La descente s'approche du fond si et seulement si $0 < h < 2 / c$.
:::

:::demonstration de=prop-facteur
La pente vaut $c w$. Le nouveau poids est $w - h c w = (1 - h c) w$. Après $k$ pas, il vaut $(1 - h c)^k w$. Cette suite tend vers zéro si et seulement si $-1 < 1 - h c < 1$, c'est-à-dire $0 < h c < 2$.
:::

:::attention
Un réseau a des millions de directions, et chacune a sa courbure. La plus serrée fixe la limite du pas, et les plus plates avancent alors très lentement.
:::

:::point id=P1 type=nombre reponse="50"
2 000 exemples, paquets de 40. Combien de pas pour un passage ?
:::

## Prendre de l'élan {#S3}

:::definition id=def-moment titre="Descente avec élan"
On garde une vitesse $v$. À chaque pas : $v = b v + g$, où $g$ est la pente et $b$ le frein, souvent 0,9. Puis $w = w - h v$.
:::

:::propriete id=prop-vitesse titre="La vitesse de croisière"
Si la pente reste égale à $g$ et si $0 \leq b < 1$, la vitesse tend vers $g / (1 - b)$.
:::

:::demonstration de=prop-vitesse
En partant de zéro, après $k$ pas, la vitesse vaut $g (1 + b + b^2 + \dots + b^{k-1})$. C'est une somme géométrique : $g (1 - b^k) / (1 - b)$. Comme $b^k$ tend vers zéro, la limite est $g / (1 - b)$.
:::

:::point id=P2 type=nombre reponse="6"
Le frein vaut 0,5 et la vitesse est nulle. La pente vaut 4, puis 4. Quelle est la vitesse ?
:::

## Un pas par poids {#S4}

:::definition id=def-adam titre="Adam"
Pour chaque poids, on garde deux moyennes glissantes : celle des pentes, $m$, et celle de leurs carrés, $s$. On les corrige, car elles partent de zéro. Puis on avance de $h \, m / \sqrt{s}$, avec un nombre minuscule ajouté en bas.
:::

:::methode titre="Lancer un entraînement"
1. Tire les poids au sort, à la bonne taille. Mets les biais à zéro.
2. Prends Adam, avec un pas de 0,001.
3. Fais un essai court, en augmentant le pas, pour trouver la limite.
4. Entraîne, et baisse le pas vers la fin.
5. Compare avec une descente avec élan, si tu as le temps : elle fait parfois mieux.
:::

:::python
```python
import numpy as np

c = np.array([1.0, 50.0])      # une vallée : plate dans un sens, serrée dans l'autre

def ordinaire(w, g, m, t):
    return w - 0.035 * g, m

def elan(w, g, m, t):
    v = 0.8 * m.get('v', 0) + g
    return w - 0.035 * v, {'v': v}

def adam(w, g, m, t):
    a = 0.9 * m.get('a', 0) + 0.1 * g
    s = 0.99 * m.get('s', 0) + 0.01 * g * g
    h = 0.5 * 0.97 ** t
    return w - h * (a / (1 - 0.9 ** t)) / (np.sqrt(s / (1 - 0.99 ** t)) + 1e-8), {'a': a, 's': s}

for nom, regle in (('ordinaire', ordinaire), ('élan', elan), ('Adam', adam)):
    w, m, ligne = np.array([10.0, 1.0]), {}, []
    for t in range(1, 101):
        w, m = regle(w, c * w, m, t)
        if t in (10, 30, 100):
            ligne.append(f'{0.5 * np.sum(c * w * w):10.5f}')
    print(f'{nom:10s} perte après 10, 30 et 100 pas :', *ligne)

rng = np.random.default_rng(0)
print()
for nom, variance in (('trop petits', 1 / 200), ('bons', 2 / 200), ('trop grands', 4 / 200)):
    x, tailles = rng.normal(0, 1, (100, 200)), []
    for couche in range(1, 21):
        x = np.maximum(0, x @ rng.normal(0, variance ** 0.5, (200, 200)))
        if couche in (1, 10, 20):
            tailles.append(f'{np.sqrt(np.mean(x * x)):10.4f}')
    print(f'poids {nom:12s} signal aux couches 1, 10 et 20 :', *tailles)
```
:::

Dans la vallée, l'élan fait en trente pas ce que la descente ordinaire atteint à peine en cent. Adam se place entre les deux : sur un problème aussi simple, il n'est pas le meilleur. Sa force est de marcher presque partout sans réglage fin.

Pour le signal, un facteur 2 sur la variance suffit. Vingt couches plus loin, il a presque disparu, ou il est six cents fois trop grand.

:::point id=P3 type=nombre reponse="0.2"
Adam : la pente vaut 8, sa taille habituelle 4, et le pas 0,1. De combien bouge le poids ?
:::

## Bien partir {#S5}

:::propriete id=prop-variance titre="Garder la taille du signal"
Un neurone calcule $s = \sum_{i=1}^{n} w_i x_i$. Les poids sont tirés au sort, indépendants, de moyenne nulle et de variance $v$. Alors la variance de $s$ vaut $n v E[x^2]$. Avec une coupure à zéro entre les couches, le signal garde sa taille si $v = 2 / n$.
:::

:::demonstration de=prop-variance
Chaque terme $w_i x_i$ a une moyenne nulle, car $w_i$ est de moyenne nulle et indépendant de $x_i$. Sa variance vaut $E[w_i^2] E[x_i^2] = v E[x^2]$. Les termes sont non corrélés : les variances s'additionnent, d'où $n v E[x^2]$. La loi de $s$ est symétrique autour de zéro : la coupure garde exactement la moitié de $E[s^2]$. D'une couche à l'autre, $E[x^2]$ est donc multiplié par $n v / 2$. On veut 1.
:::

:::attention
Des poids tous égaux au départ donnent des neurones identiques, qui reçoivent la même correction. Ils le restent pour toujours.
:::

:::point id=P4 type=nombre reponse="0.02"
Une couche a 100 entrées, suivies d'une coupure. Quelle variance donner aux poids de départ ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre réseau n'apprend pas. Par quoi commencez-vous ? »"
Trente secondes pour montrer une méthode.

--- solution ---

« Je lui demande d'abord d'apprendre par cœur dix exemples. S'il n'y arrive pas, il y a une erreur dans le code, ou un mauvais pas. Ensuite, je regarde la taille du signal et des pentes, couche par couche : cela montre un mauvais départ. Puis je fais un essai court en augmentant le pas, pour trouver sa limite. Je ne touche à l'architecture qu'après. »
:::

## Récapitulatif {#S7}

:::resume
- Trop grand, le pas explose. Trop petit, il traîne.
- Des paquets : une pente moins précise, plus souvent.
- L'élan efface les zigzags.
- Adam compare chaque pente à sa taille habituelle.
- Des poids au hasard, de variance 2 sur n avec une coupure.
:::

:::references
- [stanford-cs231n] couvre : optimiseurs, taux d'apprentissage, initialisation. En anglais.
:::
