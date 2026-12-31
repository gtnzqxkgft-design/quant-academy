## Trois fils dans le mur {#S1}

:::presentation
Une activation peut suivre la réponse sans y participer. Pour le savoir, on la change, elle seule, et on regarde la sortie. Tu apprends à faire cet essai, à mesurer son effet, à suivre un effet le long des fils, et à voir quand l'essai te trompe.
:::

:::objectifs
- Distinguer une cause d'un simple reflet.
- Remplacer une activation et mesurer la part réparée.
- Séparer l'effet direct et l'effet indirect, et dire quand ils s'ajoutent.
- Repérer un remplaçant, ou une valeur de remplacement mal choisie.
:::

## Une cause, ou un reflet {#S2}

:::definition id=def-reflet titre="Cause et reflet"
Une activation **agit** sur la sortie si la changer, elle seule, change la sortie. C'est un **reflet** si elle suit la réponse alors que la sortie ne dépend pas d'elle : les deux ont une source commune.
:::

Prends $h = 2x$ et une sortie égale à $6x$. Dans les données, la sortie monte de 3 chaque fois que h monte de 1. Remplace h seul : la sortie ne bouge pas. Le lien vient de x, qui pousse les deux.

Ici, tu connais la formule, et tu peux conclure. Dans un vrai réseau, un effet nul ne suffit pas : l'activation est peut-être doublée par une autre. On coupe aussi les remplaçants possibles avant de parler de reflet.

Une sonde se trouve du côté de l'observation. Elle montre que l'information est lisible dans une couche. Elle ne change rien au modèle, et ne dit donc pas si la suite du réseau s'en sert.

:::point id=P1 type=nombre reponse="10"
La sortie vaut 5 × h + 1. On remplace h = 2 par 4, sans toucher au reste. De combien la sortie change-t-elle ?
:::

## Remplacer une activation {#S3}

:::definition id=def-remplacement titre="Remplacement d'activation"
On fait un passage normal, de sortie $a$, et un passage abîmé, de sortie $b$. On refait le passage abîmé en y posant une seule activation du passage normal : la sortie devient $c$. La **part réparée** vaut $\frac{c - b}{a - b}$, si $a \neq b$.
:::

On peut faire l'essai dans l'autre sens : poser une activation abîmée dans le passage normal. Si la sortie devient $d$, la **part perdue** vaut $\frac{a - d}{a - b}$. La première mesure cherche ce qui suffit à réparer. La seconde cherche ce dont le passage normal a besoin.

:::methode titre="Chercher l'activation qui compte"
1. Passe la phrase normale, et garde toutes ses activations.
2. Passe la même phrase abîmée, et note la baisse.
3. Remets une activation gardée, une seule, et calcule la part réparée.
4. Recommence avec la suivante.
5. Refais le tout sur d'autres phrases, et dans l'autre sens.
:::

Des chercheurs ont suivi cette idée sur GPT, avec une phrase dont la suite attendue est « Seattle ». Ils comparent un passage normal à un passage où la représentation du sujet, la Space Needle, est modifiée. Leurs mesures désignent les couches du milieu.

:::attention
Une forte réparation dit que l'information **passe par** cette activation. Elle ne dit pas qu'elle y a été fabriquée : elle peut venir d'une couche plus basse.
:::

:::point id=P2 type=nombre reponse="40" unite="%"
Passage normal : 0,9. Passage abîmé : 0,4. Avec une activation remise : 0,6. Quelle part de la chute est réparée, en % ?
:::

## Suivre les fils {#S4}

:::definition id=def-effets titre="Effet total, direct, indirect"
La sortie $s(x, h)$ dépend de l'entrée $x$ et d'une activation $h(x)$. L'entrée passe de $x_0$ à $x_1$. On note $h_0 = h(x_0)$ et $h_1 = h(x_1)$.

- Effet **total** : $s(x_1, h_1) - s(x_0, h_0)$. Tout change.
- Effet **direct** : $s(x_1, h_0) - s(x_0, h_0)$. L'activation reste figée.
- Effet **indirect** : $s(x_0, h_1) - s(x_0, h_0)$. Seule l'activation change.
:::

L'effet indirect est un remplacement d'activation : on pose $h_1$ dans le passage où l'entrée vaut $x_0$.

:::propriete id=prop-interaction titre="Quand le direct et l'indirect s'ajoutent"
L'effet total vaut l'effet direct, plus l'effet indirect, plus une **interaction** $I = s(x_1, h_1) - s(x_1, h_0) - s(x_0, h_1) + s(x_0, h_0)$. Si $s(x, h) = f(x) + g(h)$, alors $I = 0$.
:::

:::demonstration de=prop-interaction
Ajoute l'effet direct, l'effet indirect et $I$. Les termes $s(x_1, h_0)$ et $s(x_0, h_1)$ s'annulent. Il reste $s(x_1, h_1) - s(x_0, h_0)$ : l'effet total. Si $s(x, h) = f(x) + g(h)$, chacun des termes $f(x_1)$, $f(x_0)$, $g(h_1)$ et $g(h_0)$ apparaît dans $I$ une fois avec un plus et une fois avec un moins. Donc $I = 0$.
:::

Un seuil suffit à casser l'addition. Prends $h = 2x$ et $s = \max(0,\ h + x - 2)$, avec $x$ qui passe de 0 à 1. L'effet direct vaut $\max(0, -1) - 0 = 0$. L'effet indirect vaut $\max(0, 0) - 0 = 0$. L'effet total vaut $\max(0, 1) - 0 = 1$. Tout est dans l'interaction : aucun des deux fils ne passe le seuil seul.

:::propriete id=prop-somme titre="Dans une somme, les parts réparées font 100 %"
Supposons trois choses. La sortie vaut $s = w_1 h_1 + \dots + w_k h_k$, à une constante près. On peut remplacer chaque activation sans changer les autres. La sortie normale diffère de la sortie abîmée. Alors les parts réparées par chaque activation ont pour total 100 %.
:::

:::demonstration de=prop-somme
Notons $n_i$ la valeur normale de $h_i$, et $m_i$ sa valeur abîmée. Les autres activations restent fixes : remettre $h_i$ seule change donc un seul terme, et la sortie remonte de $w_i (n_i - m_i)$. Ajoutons ces remontées. On obtient $(w_1 n_1 + \dots + w_k n_k) - (w_1 m_1 + \dots + w_k m_k)$, c'est-à-dire toute la chute. Cette chute n'est pas nulle : on peut diviser par elle, et on trouve 1.

Chaque hypothèse a servi : la sortie est une addition, les autres activations ne bougent pas, la chute n'est pas nulle. Sans la dernière, les remontées s'ajoutent encore, mais les parts n'existent pas. Avec $s = h_1 - h_2$ et deux activations qui montent chacune de 1, les remontées valent $1$ et $-1$, et la chute vaut 0.
:::

Le long d'un seul chemin, les poids se multiplient si chaque étape est linéaire. Un neurone qui ne garde que le positif change la règle. Prends $h = \max(0, 3x)$ et une sortie égale à $2h$. Quand x passe de $-2$ à $-1$, le produit des poids annonce $+6$. En fait, h reste à 0, et la sortie ne bouge pas. Quand x passe de 1 à 2, les $+6$ sont justes. Le produit vaut donc tant que le neurone reste du côté où il est linéaire, avec la pente de ce côté : 3 à droite, 0 à gauche.

:::definition id=def-circuit titre="Circuit"
Un circuit est un petit groupe de fils qui suffit à une tâche quand on neutralise les autres. On vérifie à part s'il est indispensable, en le coupant et en gardant le reste.
:::

:::point id=P3 type=nombre reponse="24"
Sans aucun seuil, x agit sur h avec un poids de 3, et h agit sur la sortie avec un poids de 2. x monte de 4. De combien la sortie monte-t-elle par ce chemin ?
:::

## Quand le remplacement trompe {#S5}

Voici deux réseaux inventés, avec les mêmes trois activations. Le premier fait une somme, où la troisième activation a un poids nul. Le second garde la plus grande de deux valeurs. L'entrée normale vaut 3, l'entrée abîmée vaut 1.

:::python
```python
def activations(x):
    return [2 * x, x, 5 * x]

def somme(h):
    return 4 * h[0] + 2 * h[1] + 0 * h[2]

def relais(h):
    return max(h[0], 2 * h[1])

def part(sortie, places):
    normal, h = activations(3), activations(1)
    a, b = sortie(normal), sortie(h)
    for i in places:
        h[i] = normal[i]
    return 100 * (sortie(h) - b) / (a - b)

for nom, sortie in (('somme', somme), ('relais', relais)):
    print(nom)
    for places in ([0], [1], [2], [0, 1]):
        print('  ', places, round(part(sortie, places)), '%')
```
:::

Dans la somme, les deux premières activations réparent 80 % et 20 % : le total fait 100 %. La troisième répare 0 %, alors qu'elle suit l'entrée exactement. C'est un reflet : la formule montre que son poids est nul.

Dans le relais, chacune des deux premières répare 100 % à elle seule. Le total ferait 200 %. Fais maintenant l'essai inverse : pars du passage normal, et abîme une seule des deux. La sortie reste à 6, et l'effet est nul. Le même neurone paraît donc décisif dans un sens, inutile dans l'autre. Dis toujours dans quel sens tu as fait l'essai.

**Le même essai, dans un réseau entraîné.** Ce réseau a deux couches cachées de six neurones, avec la fonction tanh, qui n'est pas linéaire. Il apprend le produit des deux premières entrées, qui valent −1 ou 1. La troisième entrée ne sert à rien. On abîme un passage en changeant le signe de la première entrée. Puis on remplace les activations une à une, dans les deux sens, et on fait la moyenne sur les quatre entrées normales.

:::python
```python
import numpy as np
from itertools import product

rng = np.random.default_rng(0)
X = np.array(list(product([-1.0, 1.0], repeat=3)))
y = X[:, 0] * X[:, 1]                              # ce qu'il faut apprendre
tailles = [(3, 6), (6, 6), (6, 1)]
W = [rng.normal(0, 0.7, t) for t in tailles]
B = [np.zeros(t[1]) for t in tailles]

def passage(X, couche=0, i=0, valeur=None):
    h = [X]
    for c in (1, 2):
        a = np.tanh(h[-1] @ W[c - 1] + B[c - 1])
        if valeur is not None and c == couche:
            a[:, i] = valeur                       # le remplacement
        h.append(a)
    return (h[2] @ W[2] + B[2])[:, 0], h

def erreur():
    return np.mean((passage(X)[0] - y) ** 2)

print(f'erreur avant {erreur():.3f}')
for _ in range(3000):
    s, h = passage(X)
    g = 2 * (s - y)[:, None] / len(X)
    for c in (2, 1, 0):                            # de la sortie vers l'entrée
        dW, dB = h[c].T @ g, g.sum(axis=0)
        if c > 0:
            g = (g @ W[c].T) * (1 - h[c] ** 2)
        W[c] -= 0.1 * dW
        B[c] -= 0.1 * dB
print(f'erreur après {erreur():.3f}')

normal = X[X[:, 0] == 1]
abime = normal * np.array([-1, 1, 1])
a, hn = passage(normal)
b, ha = passage(abime)
print(f'plus petite chute {np.abs(a - b).min():.2f}')

for c in (1, 2):
    print('couche', c)
    total = np.zeros(2)
    for i in range(6):
        repare = (passage(abime, c, i, hn[c][:, i])[0] - b) / (a - b)
        perdu = (a - passage(normal, c, i, ha[c][:, i])[0]) / (a - b)
        parts = 100 * np.array([repare.mean(), perdu.mean()])
        total += parts
        print(f'   neurone {i}   réparé {parts[0]:7.1f} %   perdu {parts[1]:7.1f} %')
    print(f'   total       réparé {total[0]:7.1f} %   perdu {total[1]:7.1f} %')
```
:::

Lis le résultat dans cet ordre.

1. **Les deux erreurs.** Si la seconde n'est pas proche de 0, le réseau n'a pas appris, et la suite n'explique rien.
2. **La plus petite chute.** Proche de 0, elle rendrait les parts énormes et sans intérêt. Un réseau qui a appris donne une chute proche de 2, car la bonne réponse passe de 1 à −1, ou l'inverse.
3. **La couche 2.** La sortie est une somme de ses activations. Le total fait donc 100 %, et chaque neurone a la même part dans les deux sens, quels que soient les poids appris. C'est la propriété de la partie précédente.
4. **La couche 1.** Ses activations traversent encore une fonction tanh. Plus rien n'oblige le total à faire 100 %, ni les deux colonnes à être égales. Une part peut être négative, ou dépasser 100 %.

La moyenne cache aussi des choses : un neurone peut réparer une entrée et en gêner une autre. Pour le voir, affiche `repare` avant d'en prendre la moyenne.

:::attention
La valeur de remplacement compte autant que le neurone. Mettre à zéro une activation qui reste d'habitude entre 8 et 12 place le réseau dans un état étrange. La moyenne, ou la valeur d'une autre phrase, pose une question plus claire.
:::

:::point id=P4 type=nombre reponse="4"
La sortie est la plus grande de deux activations, h₁ = 12 et h₂ = 8. On met h₁ à 0, lui seul. De combien la sortie baisse-t-elle ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Nous avons trouvé le neurone de la fraude »"
Dans un modèle inventé, un neurone est fort pour 96 % des paiements signalés. L'équipe veut l'afficher comme explication. Qu'en dis-tu ?

--- solution ---

Raisonne en trois essais. D'abord, remplacer ce neurone seul, par sa valeur sur un paiement ordinaire : le signalement disparaît-il ? Si oui, il agit. Sinon, chercher un remplaçant, et couper les deux ensemble. Enfin, faire l'essai inverse : poser sa valeur forte dans un paiement ordinaire, et voir si le signalement apparaît.

En deux phrases : « 96 % montre un lien, pas un rôle. Je remplace ce neurone dans les deux sens, sur des paiements variés, avant de l'appeler une explication. »
:::

## Récapitulatif {#S7}

:::resume
- Observer montre un lien. Changer une seule chose montre un rôle.
- Part réparée : la remontée, divisée par la chute.
- Le long d'un chemin linéaire, les poids se multiplient.
- Direct et indirect s'ajoutent, sauf interaction.
- Suffire n'est pas être indispensable.
- Un effet nul peut cacher un remplaçant.
- On annonce la valeur mise à la place, et le sens de l'essai.
:::

:::references
- [meng-2022] couvre : le repérage par intervention des activations décisives pour un fait, puis la modification d'une couche. En anglais.
- [hewitt-liang-2019] couvre : les sondes et leurs tâches témoins, point de départ de la question « lisible ou utilisé ». En anglais.
:::
