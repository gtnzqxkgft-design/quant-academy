## Deux rapports {#S1}

:::presentation
Tu sais corriger un résultat quand tu connais le nombre d'essais. Encore faut-il le connaître. Ce chapitre t'apprend à écrire un plan avant de calculer, à tenir un journal qui ne ment pas, à en tirer la bonne correction, et à rendre un rapport vérifiable. C'est le chapitre le moins mathématique du module, et sans doute celui qui te distinguera le plus. Les chiffres sont inventés.
:::

:::objectifs
- Écrire un plan d'analyse, avec une mesure et un seuil, avant le calcul.
- Tenir un journal complet, et y compter ses essais.
- Déclarer le nombre d'essais, et corriger le résultat.
- Rendre un rapport qui montre aussi ce qui n'a pas marché.
:::

## Écrire avant {#S2}

:::definition id=def-plan titre="Le plan d'analyse"
C'est un texte court, daté, écrit avant le calcul. Il donne la question, les données, la mesure, le seuil, et la décision prévue dans chaque cas. Il peut changer, à condition que chaque changement soit daté et expliqué.
:::

:::exemple titre="Un plan en cinq lignes"
Une équipe veut savoir si les petites entreprises rentables battent l'indice. Écris le plan.

--- solution ---

**Question.** Acheter chaque mois les 50 petites entreprises les plus rentables rapporte-t-il plus que l'indice, après frais ?

**Données.** Vingt ans, dont les six derniers gardés sous clé.

**Mesure.** Le Sharpe de l'écart avec l'indice, avec un intervalle par blocs de trois mois.

**Seuil.** Au-dessus de 0,5 sur les six ans gardés, on continue. En dessous de 0,2, on arrête. Entre les deux, on attend un an.

**Essais prévus.** Deux : 50 entreprises, puis 100.
:::

:::point id=P1 type=nombre reponse="2"
Tu espères un vrai Sharpe de 0,5, et tu as 16 ans de données. À combien de marges d'erreur de zéro peux-tu espérer arriver ?
:::

## Tout noter {#S3}

:::definition id=def-journal titre="Le journal de recherche"
C'est la liste de tous les essais, dans l'ordre, avec un numéro, une date, les données, les réglages, la version du programme et le résultat. On ajoute des lignes. On n'en retire jamais.
:::

:::methode titre="Tenir un journal"
1. **Fais écrire** la ligne par le programme, pas par toi.
2. **Numérote** sans trou.
3. **Note** aussi ce que tu as regardé sans calculer.
4. **Signale** une erreur par une nouvelle ligne.
5. **Envoie** une copie chaque semaine à quelqu'un d'autre.
:::

:::point id=P2 type=nombre reponse="40"
Ton journal a 52 lignes, dont 12 relances de combinaisons déjà notées. Toutes ont donné un résultat. Combien d'essais as-tu faits ?
:::

## Déclarer ses essais {#S4}

:::definition id=def-nombre titre="Le nombre d'essais déclaré"
C'est le nombre de chances que tu t'es données de voir un beau résultat : chaque combinaison, chaque période, chaque regard en cours de route. Un essai annoncé dans le plan se compare aux seuls essais annoncés. Un essai venu après se compare à tous les autres.
:::

:::point id=P3 type=nombre reponse="0.125" unite="%"
Ton journal compte 40 essais. Tu partages un seuil de 5 % entre eux. Quel seuil s'applique à chacun, en % ?
:::

Combien coûtent de petites libertés ? Voici des stratégies sans aucune valeur. Un premier chercheur suit son plan à la lettre. Un deuxième regarde son résultat tous les trois mois, et s'arrête dès qu'il est bon. Un troisième choisit la meilleure de quatre variantes. Le dernier fait les deux. Aucun ne ment. Combien de fois annoncent-ils une découverte ?

:::python
```python
import numpy as np
from scipy.stats import norm

g = np.random.default_rng(6)
etudes, variantes, trimestres = 20_000, 4, 20
seuil = norm.ppf(0.95)

x = g.normal(size=(etudes, variantes, trimestres))
marges = x.cumsum(axis=2) / np.sqrt(np.arange(1, trimestres + 1))

def alertes(m, barre):
    return 100 * (m.reshape(etudes, -1).max(axis=1) > barre).mean()

cas = (
    ('suit son plan', marges[:, 0, -1:]),
    ('regarde tous les trimestres', marges[:, 0, :]),
    ('choisit parmi 4 variantes', marges[:, :, -1]),
    ('fait les deux', marges),
)
print('fausses découvertes sur 100   sans correction   avec')
for nom, m in cas:
    n = m.reshape(etudes, -1).shape[1]
    barre = norm.ppf(1 - 0.05 / n)
    print(f'{nom:<30s}{alertes(m, seuil):14.0f}{alertes(m, barre):8.0f}'
          f'   ({n} chances)')
```
:::

Celui qui suit son plan se trompe 5 fois sur 100 : c'est exactement ce que promettait le seuil. Celui qui regarde tous les trimestres, 21 fois. Celui qui prend les deux libertés annonce une découverte 62 fois sur 100, alors qu'il n'y a rien à découvrir.

La dernière colonne montre que le nombre d'essais répare tout, à condition d'être déclaré. Elle montre aussi un prix : avec 80 chances, la barre devient plus sévère que nécessaire, car deux regards voisins se ressemblent. Le plus simple reste de prévoir peu d'essais, et de les écrire.

## Rendre un rapport {#S5}

:::definition id=def-rapport titre="Un rapport vérifiable"
Il donne, dans l'ordre : la question du plan, les données, le nombre d'essais, le résultat corrigé avec son intervalle, ce qui n'a pas marché, et les limites. Le plan et le journal sont joints.
:::

:::attention
Une mesure annoncée dans le plan doit apparaître dans le rapport, même si elle a déçu. Son absence se remarque.
:::

:::point id=P4 type=nombre reponse="3"
Un rapport déclare 60 essais au seuil de 5 %. Si aucune idée ne valait rien, combien de faux succès attendrais-tu ?
:::

## Comme un quant {#S6}

:::exemple titre="« Pourquoi vous faire confiance ? »"
En entretien, tu présentes ta stratégie. Le recruteur la trouve belle, et te demande pourquoi il devrait y croire. Que réponds-tu ?

--- solution ---

« Vous n'avez pas à me croire. Voici le plan, envoyé à mon professeur le 4 mars, avant le premier calcul. Il annonçait deux essais, et un seuil de 0,5.

Voici le journal. Il contient 38 lignes. Les deux essais prévus sont les numéros 1 et 2. Les 36 autres sont des explorations, et je ne m'en sers pas comme preuve.

L'essai 1 a donné 0,6 sur les années gardées. L'essai 2 a donné 0,2 : la version à cent actions ne tient pas. J'annonce les deux.

Si vous voulez, relancez-le. Tout est noté : les données, les réglages, la version. Vous devez retrouver 0,6. »
:::

## Récapitulatif {#S7}

:::resume
- La question, la mesure et le seuil avant le calcul.
- Un plan change avec une date et une raison.
- Tout essai se note, surtout les mauvais.
- On ajoute, on n'efface pas.
- Chaque regard compte.
- Le nombre d'essais avant le résultat.
- Un échec s'écrit aussi.
:::

:::references
- [mit-18-05] couvre : les tests et la p-valeur. En anglais.
- [stanford-cs229] couvre : le choix d'un modèle et ses erreurs. En anglais.
:::
