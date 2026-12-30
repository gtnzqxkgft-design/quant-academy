## Les vieux courriers {#S1}

:::presentation
Un ajustement ne vaut que par ses exemples. Tu apprends à dire ce qu'est une bonne réponse, à nettoyer un paquet de vrais textes, à chercher ce qui manque, et à garder un test honnête.
:::

:::objectifs
- Écrire une règle qui dit ce qu'est un bon exemple.
- Retirer les doublons, les erreurs et les données personnelles.
- Repérer les cas absents.
- Vérifier qu'aucune question du test n'a servi à entraîner.
:::

## Ce qu'est un bon exemple {#S2}

:::definition id=def-exemple titre="Exemple d'ajustement"
Un couple : une demande, telle qu'elle arrive vraiment, et la réponse que tu voudrais lire, exactement. Le modèle apprend tout de cette réponse : le fond, la longueur, le ton, et même ses défauts.
:::

:::methode titre="La page de règles"
1. Trois qualités, pas plus. Par exemple : juste, courte, sourcée.
2. Deux bons exemples, deux mauvais, avec la raison.
3. Deux personnes notent dix exemples, chacune de son côté.
4. Elles comparent, et corrigent la page.
:::

:::point id=P1 type=nombre reponse="4" unite="heures"
75 % de tes exemples passent la relecture. Chacun prend 3 minutes, bon ou mauvais. Combien d'heures pour en garder 60 ?
:::

## Nettoyer et dédoublonner {#S3}

:::definition id=def-ressemblance titre="Ressemblance de deux textes"
Le nombre de mots communs, divisé par le nombre de mots différents dans les deux textes réunis. Elle vaut $0$ s'ils n'ont rien en commun, et $1$ s'ils ont exactement les mêmes mots.
:::

:::attention
Avant d'ouvrir un fichier de clients, demande qui l'a autorisé, et pour quel usage. Un responsable des données ou un juriste te répondra. Ce que l'on met dans un modèle est très difficile à retirer.
:::

:::point id=P2 type=nombre reponse="300"
Tu pars de 500 exemples. 100 sont des doublons. Puis tu jettes 25 % de ce qui reste, parce que c'est faux. Combien en gardes-tu ?
:::

## Représenter tous les cas {#S4}

:::methode titre="Chercher les trous"
1. Compte les exemples par sujet.
2. Compte les refus, les messages très courts, les demandes mal écrites.
3. Compare à un mois de vraies demandes.
4. Ajoute ce qui manque, en commençant par ce qui coûte cher.
:::

:::point id=P3 type=nombre reponse="20" unite="%"
160 exemples où l'assistant répond, 40 où il refuse. Quelle est la part des refus, en % ?
:::

## Garder le test à l'abri {#S5}

Quatre paquets d'exemples, un même petit modèle, et toujours les mêmes 2 000 questions neuves pour le juger. On regarde aussi le score que l'équipe **croit** avoir.

:::python
```python
import numpy as np

rng = np.random.default_rng(1)
regle = rng.normal(0, 1, 40)                                  # ce qu'il faut apprendre, caché

def questions(n):
    X = rng.normal(0, 1, (n, 40))
    return X, (X @ regle > 0) * 1.0

def ajuster(X, y, tours=300):
    w = np.zeros(X.shape[1])
    for _ in range(tours):
        p = 1 / (1 + np.exp(-(X @ w)))
        w -= 0.5 * X.T @ (p - y) / len(y)
    return w

def score(w, X, y):
    return np.mean((X @ w > 0) == y)

neuf = questions(2000)                                        # jamais montré, à personne
Xt, yt = questions(100)                                       # le test de l'équipe
Xb, yb = questions(300)                                       # 300 exemples relus

Xg, yg = questions(3000)                                      # 3 000 exemples ramassés
faute = Xg[:, 0] > 0.3                                        # la même faute, toujours au même endroit
yg[faute] = 1

paquets = {
    '300 relus':                   (Xb, yb),
    '3000, une faute répétée':     (Xg, yg),
    '300, dont un recopié 300 x':  (np.vstack([Xb, np.repeat(Xb[:1], 300, 0)]), np.append(yb, np.repeat(yb[0], 300))),
    '300 relus + le test':         (np.vstack([Xb, Xt]), np.append(yb, yt)),
}
print(f"{'':28s} score affiché   vrai score")
for nom, (X, y) in paquets.items():
    w = ajuster(X, y)
    print(f'{nom:28s} {score(w, Xt, yt):13.0%} {score(w, *neuf):12.0%}')
```
:::

Trois cents exemples relus donnent 95 %. Trois mille ramassés, avec la même faute au même endroit : 79 %. Dix fois plus de données, seize points de moins. Un exemple recopié trois cents fois coûte deux points. Et la dernière ligne est la plus traître : le test a servi à entraîner, on **affiche** 99 %, et le modèle n'est pas meilleur que le premier.

:::point id=P4 type=nombre reponse="90" unite="%"
100 questions, 92 bonnes réponses. 20 questions étaient aussi dans l'entraînement, et toutes réussies. Quel est le score sur les nouvelles, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« On a dix ans de courriers »"
Le directeur veut commencer demain.

--- solution ---

« C'est une bonne nouvelle, et trois jours de tri. D'abord, je vérifie avec votre responsable des données ce que l'on a le droit d'utiliser. Je prends 200 courriers au hasard, je retire les noms, et nous écrivons à deux la page de règles. Je mets de côté les plus récents pour le test, client par client. Ensuite seulement, on ajuste sur les meilleurs. Si 300 bons exemples suffisent, on n'aura pas besoin des dix ans. »
:::

## Récapitulatif {#S7}

:::resume
- Le modèle imite tout, même les défauts.
- La règle d'abord, les exemples ensuite.
- Noms retirés, doublons retirés, faux jetés.
- Montre les refus et les cas rares.
- Le test se met de côté en premier.
:::

:::references
- [arxiv-lima] couvre : peu d'exemples, très choisis. En anglais.
- [cnil-ia-fiches] couvre : données personnelles et apprentissage.
:::
