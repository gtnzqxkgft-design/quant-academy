## La recrue {#S1}

:::presentation
Un modèle de langage passe par trois écoles. Il lit, il apprend à répondre, puis il apprend ce que les gens préfèrent. Chaque école laisse des qualités et des défauts. Tu sauras dire d'où vient un défaut, et si ajuster un modèle vaut le coup.
:::

:::objectifs
- Expliquer comment un texte devient des exercices.
- Distinguer un modèle brut d'un modèle ajusté.
- Expliquer une note apprise, et comment elle est détournée.
- Choisir entre consigne, documents et ajustement.
:::

## Lire d'abord {#S2}

:::definition id=def-pre titre="Préentraînement"
Le modèle devine chaque jeton d'un immense corpus à partir des jetons d'avant. La suite du texte sert de corrigé. C'est de loin l'étape la plus longue et la plus chère.
:::

:::attention
Le corpus s'arrête à une date. Et ce qui n'était pas public n'y est pas.
:::

:::point id=P1 type=nombre reponse="999"
Un texte de 1 000 jetons. Combien d'exercices « devine le suivant » donne-t-il ?
:::

## Apprendre à répondre {#S3}

:::definition id=def-ajuster titre="Ajustement aux instructions"
On continue l'entraînement sur des exemples « question, puis bonne réponse ». L'erreur n'est comptée que sur la réponse.
:::

Un modèle minuscule lit la fable du chapitre 1, puis on l'ajuste sur six fiches. Que devient ce qu'il savait ?

:::python
```python
import numpy as np

FABLE = """maître corbeau sur un arbre perché tenait en son bec un fromage maître renard par l'odeur
alléché lui tint à peu près ce langage hé bonjour monsieur du corbeau que vous êtes joli que vous me
semblez beau sans mentir si votre ramage se rapporte à votre plumage vous êtes le phénix des hôtes de
ces bois à ces mots le corbeau ne se sent pas de joie et pour montrer sa belle voix il ouvre un large
bec laisse tomber sa proie le renard s'en saisit et dit mon bon monsieur apprenez que tout flatteur
vit aux dépens de celui qui l'écoute cette leçon vaut bien un fromage""".replace('\n', ' ')
FICHES = 'oslo ? norvège. rome ? italie. lima ? pérou. le caire ? égypte. madrid ? espagne. athènes ? grèce. '

lettres = sorted(set(FABLE + FICHES))
K = len(lettres)

def chances(W, texte):
    n = np.array([lettres.index(x) for x in texte])
    contexte, suite = n[:-2] * K + n[1:-1], n[2:]        # deux lettres pour deviner la troisième
    z = W[contexte]
    p = np.exp(z - z.max(axis=1, keepdims=True))
    return p / p.sum(axis=1, keepdims=True), contexte, suite

def perplexite(W, texte):
    p, contexte, suite = chances(W, texte)
    return np.exp(-np.log(p[np.arange(len(suite)), suite]).mean())

def entrainer(W, texte, tours):
    W = W.copy()
    for tour in range(tours):
        p, contexte, suite = chances(W, texte)
        p[np.arange(len(suite)), suite] -= 1             # la pente : chance donnée moins vérité
        np.add.at(W, contexte, -0.3 * p)
    return W

depart = np.zeros((K * K, K))
lu = entrainer(depart, FABLE, 60)
seul, melange = entrainer(lu, FICHES, 100), entrainer(lu, FICHES + FABLE, 100)
print('perplexité (plus bas = mieux)   fable   fiches')
for nom, W in (('au départ', depart), ('après la lecture', lu),
               ('ajusté sur les fiches', seul), ('ajusté sur le mélange', melange)):
    print(f'{nom:<30} {perplexite(W, FABLE):6.1f}  {perplexite(W, FICHES):6.1f}')
```
:::

Ajusté sur les fiches seules, il les devine presque sans hésiter : 1,4. Mais il a **perdu la fable** : de 2,6 à 7,5. Avec le mélange, il garde la fable et apprend les fiches un peu moins bien. C'est le prix habituel : on remontre une part des anciens exemples.

:::point id=P2 type=nombre reponse="12"
Un exemple a 20 jetons de question et 12 de réponse. Sur combien de jetons compte-t-on l'erreur ?
:::

## Apprendre ce qui plaît {#S4}

:::definition id=def-note titre="Note apprise"
On montre deux réponses, un humain choisit. Un modèle apprend une note $r$ telle que $P(A \text{ préférée}) = \frac{e^{r_A}}{e^{r_A} + e^{r_B}}$. Puis on règle l'assistant pour obtenir de bonnes notes.
:::

:::propriete id=prop-ecart titre="Seul l'écart compte"
$P(A \text{ préférée}) = \frac{1}{1 + e^{-(r_A - r_B)}}$. Ajouter la même constante à toutes les notes ne change rien.
:::

:::demonstration de=prop-ecart
On divise le haut et le bas de la fraction par $e^{r_A}$ : il reste $\frac{1}{1 + e^{r_B - r_A}}$. Ajouter $c$ aux deux notes laisse $r_B - r_A$ inchangé, donc la chance aussi. Une note n'a pas de sens seule : on ne peut que comparer.
:::

Les juges de cette petite expérience aiment surtout l'exactitude, et un peu la longueur. On apprend leur note, puis on pousse : on garde la mieux notée parmi 1, 4, 16… réponses.

:::python
```python
import numpy as np

rng = np.random.default_rng(0)

def reponses(n):                       # exactitude entre 0 et 1, longueur sans limite
    return np.stack([rng.random(n), rng.exponential(1, n)], axis=1)

gout = np.array([3.0, 0.7])            # le goût caché des juges
A, B = reponses(4000), reponses(4000)
prefere_A = rng.random(4000) < 1 / (1 + np.exp(-(A - B) @ gout))

note = np.zeros(2)                     # la note apprise à partir des choix
for tour in range(500):
    p = 1 / (1 + np.exp(-(A - B) @ note))
    note += (prefere_A - p) @ (A - B) / 4000
print('note apprise :', *note.round(2), '  goût caché :', *gout)
print()
print('choisie parmi   exactitude   longueur')
for n in (1, 4, 16, 64, 256):
    R = reponses(n * 2000).reshape(2000, n, 2)
    choix = R[np.arange(2000), (R @ note).argmax(axis=1)]
    print(f'{n:9d} {choix[:, 0].mean():12.2f} {choix[:, 1].mean():10.1f}')
```
:::

La note apprise est très proche du vrai goût des juges. Elle n'a donc rien de faux. Pourtant, quand on pousse, l'exactitude s'arrête vers 0,8, et la **longueur ne cesse de monter** : elle n'a pas de limite. Le défaut était minuscule. C'est l'effort pour maximiser qui l'a rendu énorme.

:::point id=P3 type=nombre reponse="0.9" forme=probabilite
Les poids de deux réponses A et B sont 9 et 1. Quelle est la chance que A soit préférée ?
:::

## Faut-il ajuster ? {#S5}

:::methode titre="Avant d'ajuster"
1. Un jeu de test, et une mesure de départ.
2. Une meilleure consigne, puis quelques exemples dans la demande.
3. Les bons documents, pour les faits.
4. L'ajustement, s'il reste un écart, une tâche fixe et un gros volume.
5. Remesurer aussi les **anciennes** tâches.
:::

:::attention
Ajuster apprend bien un style ou un format. Cela range mal des faits précis, et ne les efface pas.
:::

:::point id=P4 type=nombre reponse="9"
Un ajustement coûte 900 €. Il fait gagner 100 € par mois. En combien de mois est-il remboursé ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Notre assistant dit oui à tout »"
Depuis la dernière version, les clients sont ravis. Les erreurs augmentent.

--- solution ---

« Je regarde ce qu'on a récompensé. Si c'est la satisfaction, il a appris à approuver. Je construis un jeu de questions où le client a tort, et je compte les fois où il le lui dit. Je le fais passer aux deux versions. Ensuite, j'ajoute des exemples de désaccord poli, et je garde deux tableaux de bord : ce qui plaît, et ce qui est vrai. Si la version précédente était plus exacte, j'y reviens en attendant. »
:::

## Récapitulatif {#S7}

:::resume
- Lire : la suite du texte sert de corrigé.
- Répondre : l'erreur se compte sur la réponse.
- Préférer : une note apprise, que le modèle détourne.
- Ajuster : pour un style et un volume, pas pour des faits.
- Toujours remesurer les anciennes tâches.
:::

:::references
- [arxiv-instructgpt] couvre : exemples de réponses, note apprise à partir de préférences, réglage de l'assistant. En anglais.
:::
