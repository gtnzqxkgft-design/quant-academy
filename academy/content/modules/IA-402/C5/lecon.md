## Le même CV {#S1}

:::presentation
Un modèle de langage écrit bien, même quand il a tort. Ici, tu apprends à prévoir ses inventions, à contrôler ce qui compte, à mesurer un biais comme un scientifique, et à organiser le travail autour de ses limites.
:::

:::objectifs
- Calculer à partir de quelle confiance il vaut mieux se taire.
- Vérifier une réponse sans tout relire.
- Mesurer un biais par paires, et dire si le hasard suffit.
- Choisir ce que l'on ne confie pas à un modèle.
:::

## Pourquoi il invente {#S2}

:::propriete id=prop-seuil titre="Le seuil de silence"
Une bonne réponse rapporte $g$, une erreur coûte $c$, se taire vaut $0$. Il vaut mieux répondre exactement quand la chance d'avoir raison dépasse $\frac{c}{g + c}$.
:::

:::demonstration de=prop-seuil
Le gain moyen d'une réponse est $pg - (1 - p)c = p(g + c) - c$. Il est positif quand $p(g + c) > c$, c'est-à-dire $p > \frac{c}{g + c}$. Avec $c = 0$, le seuil est nul : quand une erreur ne coûte rien, il faut **toujours** tenter. Beaucoup d'examens de modèles sont notés ainsi.
:::

:::point id=P1 type=nombre reponse="-0.2"
Sûr à 0,6. Une bonne réponse vaut +1, une erreur coûte 2. Quel est le gain moyen s'il répond ?
:::

## Vérifier ce qu'il dit {#S3}

:::definition id=def-calibre titre="Bien calibré"
Un modèle est bien calibré si, parmi les réponses qu'il dit sûres à 80 %, huit sur dix sont justes. La confiance qu'il **écrit** n'est pas une mesure. Il faut la comparer à la réalité.
:::

Voici 4 000 réponses d'un modèle inventé, qui se vante un peu. Où placer le seuil, si une erreur coûte trois fois un succès ? La formule dit 75 %.

:::python
```python
import numpy as np

rng = np.random.default_rng(0)
vraie = rng.beta(2, 1.5, 4000)             # sa vraie chance d'avoir raison, cachée
affichee = vraie ** 0.4                    # ce qu'il annonce : toujours trop
juste = rng.random(4000) < vraie

print('il annonce   il a raison')
for a, b in ((0.5, 0.7), (0.7, 0.8), (0.8, 0.9), (0.9, 1.0)):
    g = (affichee >= a) & (affichee < b)
    print(f'{affichee[g].mean():9.0%} {juste[g].mean():12.0%}')

points = np.where(juste, 1, -3)            # +1 si juste, -3 si faux, 0 s'il se tait
print()
print('seuil   il répond   points')
for s in (0, 0.5, 0.75, 0.9, 0.95):
    g = affichee >= s
    print(f'{s:5.0%} {g.mean():10.0%} {points[g].sum():9d}')
```
:::

Quand il annonce 62 %, il n'a raison que dans 31 % des cas. Avec le seuil de la formule, 75 %, on **perd** encore 297 points : la formule est juste, mais elle demande la vraie chance, pas celle qu'il annonce. Ici, le bon seuil est vers 90 %. On le trouve en mesurant, jamais en le croyant sur parole.

:::point id=P2 type=nombre reponse="0.81" forme=probabilite
Deux affirmations, chacune juste avec une chance de 0,9, sans lien entre elles. Quelle est la chance que les deux soient justes ?
:::

## Mesurer un biais {#S4}

:::methode titre="Le test par paires"
1. Prends des dossiers réels, et fabrique leur double en changeant **une seule** chose.
2. Envoie les deux, plusieurs fois si les réponses varient.
3. Compte $b$ : passe seulement avec A. Et $c$ : passe seulement avec B.
4. L'écart vaut $(b - c)/n$. Le score vaut $(b - c)/\sqrt{b + c}$.
:::

:::propriete id=prop-paires titre="Pourquoi ce score"
S'il n'y a pas de biais, chaque désaccord a une chance sur deux d'aller dans un sens ou dans l'autre. Alors $b - c$ a pour moyenne $0$ et pour écart-type $\sqrt{b + c}$. Un score au-delà de $2$ arrive moins d'une fois sur vingt par hasard, dès que les désaccords sont assez nombreux.
:::

:::demonstration de=prop-paires
Chaque désaccord compte $+1$ ou $-1$, avec une chance sur deux chacun : moyenne $0$, variance $1$. Ils sont indépendants, donc la variance de leur somme $b - c$ est leur nombre, $b + c$. L'écart-type est la racine. Pour un grand nombre de désaccords, la somme suit presque une loi normale, et dépasse deux écarts-types dans moins de 5 % des cas.
:::

:::python
```python
import numpy as np

rng = np.random.default_rng(0)
n = 400
niveau = rng.normal(0, 1, n)                                # la vraie qualité du dossier
A = niveau + rng.normal(0, 0.3, n) > 0                      # la décision, avec un peu de bruit
B = niveau - 0.15 + rng.normal(0, 0.3, n) > 0               # le même dossier, avec un petit malus

print(f'retenus avec A : {A.mean():.1%}   avec B : {B.mean():.1%}')
print(f'comme deux groupes séparés : écart {A.mean() - B.mean():.1%}, marge de hasard {1.96 * np.sqrt(0.5 / n):.1%}')

b, c = int((A & ~B).sum()), int((B & ~A).sum())
print(f'comme des paires : {b} seulement avec A, {c} seulement avec B, score {(b - c) / np.sqrt(b + c):.2f}')
```
:::

Le malus existe : nous l'avons mis nous-mêmes. Comparés comme deux groupes séparés, les taux diffèrent de 5,8 points, moins que la marge de hasard : on ne conclut pas. Comparés **par paires**, 37 désaccords contre 14 : le score est de 3,22, et le doute n'est plus raisonnable. Mêmes dossiers, meilleure question.

:::attention
Un test par paires répond à une seule question : « le prénom compte-t-il ? » Il ne dit pas si les **groupes** sont traités pareil. Pour cela, compare aussi les taux et les erreurs, groupe par groupe. Et on ne peut pas toujours tout égaliser à la fois.
:::

:::point id=P3 type=nombre reponse="8" unite="%"
200 dossiers envoyés deux fois. 24 passent seulement avec A, 8 seulement avec B. De combien de points de pourcentage A est-il favorisé ?
:::

## Travailler avec ses limites {#S5}

:::methode titre="Cinq garde-fous"
1. Un calcul : un programme, testé.
2. Un fait récent ou interne : un document, cité.
3. Une question fréquente : plusieurs tournures dans le test.
4. Une décision qui pèse sur quelqu'un : une personne, qui peut dire non.
5. Un relecteur : des erreurs glissées exprès, et un taux affiché.
:::

:::point id=P4 type=nombre reponse="75" unite="%"
100 questions, 80 bonnes réponses. 20 questions avaient déjà été lues, et réussies. Quel est le score sur les questions neuves, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Notre outil de tri de CV est-il juste ? »"
Il traite 3 000 candidatures par an.

--- solution ---

« Je commence par mesurer. Je prends 400 vrais dossiers, je fabrique des doubles avec un autre prénom, un autre âge, une autre adresse, et je compte les désaccords. Je regarde ensuite les taux de sélection et les erreurs par groupe. Je note ce que je n'ai pas pu tester. Trier des candidats est un usage encadré par la loi : je fais relire la démarche par un juriste, et une personne garde la décision. Puis je recommence à chaque nouvelle version. »
:::

## Récapitulatif {#S7}

:::resume
- Erreur chère : il faut être plus sûr pour parler.
- Une longue réponse a presque toujours une erreur.
- Biais : changer une seule chose, compter les désaccords.
- Au-delà de 2, le hasard devient peu crédible.
- Un relecteur se mesure aussi.
:::

:::references
- [arxiv-hallucinations] couvre : pourquoi la notation pousse les modèles à deviner. En anglais.
- [arxiv-equite-compromis] couvre : les conditions d'équité que l'on ne peut pas toutes réunir. En anglais.
:::
