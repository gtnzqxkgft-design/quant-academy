## Cinquante fois plus vite {#S1}

:::presentation
Une simulation juste mais lente finit par ne plus être utilisée, et une simulation rapide que personne ne peut refaire ne convainc personne. Ce dernier chapitre rend tes simulations rapides, mesurées, refaisables et contrôlées. C'est la différence entre un exercice et un outil de travail.
:::

:::objectifs
- Remplacer une boucle par une opération sur un tableau.
- Mesurer un temps de calcul et estimer la mémoire nécessaire.
- Refaire un résultat à l'identique, et comparer sur les mêmes scénarios.
- Présenter un résultat avec le bon nombre de chiffres.
:::

Les durées et les prix de ce chapitre sont inventés.

## Écrire sans boucle {#S2}

:::definition id=def-vectoriser titre="Vectoriser"
**Vectoriser**, c'est écrire une opération pour tout un tableau. NumPy exécute la boucle dans un programme déjà traduit pour la machine.

- Un choix case par case : `np.maximum`, `np.where`.
- Un total qui avance : `np.cumsum`.
- Un résultat par scénario : `axis=1`, avec `sum`, `max`, `min`, `any` ou `all`.
:::

:::attention
Quand chaque pas dépend du précédent, garde une boucle, mais sur les **pas** de temps : 250 tours, au lieu de 100 000.
:::

:::point id=P1 type=nombre reponse="6"
`z = np.array([4, -3, 2])`. Que vaut `np.maximum(z, 0).sum()` ?
:::

## Le temps et la mémoire {#S3}

`time.perf_counter()` lit une horloge précise. On la lit avant et après le calcul, et on recommence plusieurs fois : la plus petite durée est la moins perturbée par les autres programmes.

Un nombre occupe 8 octets. Un tableau de $n$ lignes et $k$ colonnes occupe donc $8nk$ octets.

:::propriete id=met-paquets titre="Simuler par paquets"
Si les paquets ont pour moyennes $m_1, \dots, m_p$ et pour tailles $n_1, \dots, n_p$, la moyenne de tous les scénarios vaut

$$\frac{n_1 m_1 + \dots + n_p m_p}{n_1 + \dots + n_p}$$
:::

:::point id=P2 type=nombre reponse="8"
Combien de mégaoctets pour 10 000 scénarios de 100 pas, à 8 octets par nombre ?
:::

## Refaire, et comparer {#S4}

Pour refaire un résultat, on note la graine, la version de NumPy et les hypothèses. Deux ordinateurs peuvent différer au dernier chiffre, à cause des arrondis.

:::definition id=def-communs titre="Tirages communs"
Pour comparer deux stratégies, on leur donne les **mêmes** scénarios. Si leurs résultats ont un écart-type $s$ et une corrélation $\rho$, l'écart-type de leur différence vaut $s\sqrt{2(1 - \rho)}$ : il devient très petit quand elles se ressemblent.
:::

:::attention
Une graine fixée rend le hasard prévisible. C'est utile pour une simulation, et dangereux pour un mot de passe.
:::

:::point id=P3 type=nombre reponse="0"
Deux générateurs créés avec la graine 5 tirent chacun un nombre. Quelle est la différence entre ces deux nombres ?
:::

## Un résultat qu'on peut défendre {#S5}

Trois contrôles rapides : comparer une moyenne à une formule exacte, refaire deux scénarios à la main, lire le plus petit et le plus grand résultat.

On ne garde que les chiffres que l'erreur laisse intacts. Une estimation de 8,0137 avec une erreur standard de 0,12 s'écrit 8,0 ± 0,2.

:::point id=P4 type=nombre reponse="21"
Une estimation vaut 20, avec une erreur standard de 0,5. Quelle est la borne haute, avec deux erreurs de chaque côté ?
:::

## Comme un quant {#S6}

:::propriete id=met-rapport titre="Du programme au rapport"
1. Vérifier le programme sur un cas à formule exacte.
2. Lancer un petit essai sur le vrai cas, et lire son erreur.
3. En déduire le nombre de tirages.
4. Lancer la grande simulation, une seule fois.
5. Donner le résultat, sa fourchette, la graine et les hypothèses.
:::

:::exemple titre="Combien de scénarios pour demain ?"
Un essai de 1 000 scénarios prend 0,2 seconde et donne une erreur standard de 0,3 €. On veut 0,05 €. Combien de temps faut-il ?

--- solution ---

L'erreur doit baisser 6 fois, donc il faut $6^2 = 36$ fois plus de scénarios : 36 000. Le temps suit : $36 \times 0{,}2 = 7{,}2$ secondes.
:::

**Ton tour.** Reprends ton simulateur d'option. Chronomètre une version avec boucle et une version NumPy. Vérifie d'abord qu'elles donnent le même résultat sur dix scénarios.

## Récapitulatif {#S7}

:::resume
- Vectoriser : une opération pour tout le tableau.
- Boucle inévitable : sur les pas, pas sur les scénarios.
- Trop grand : par paquets.
- Comparer : les mêmes scénarios.
- Rapport : résultat, fourchette, graine, hypothèses.
:::

:::references
- [numpy-debutants] couvre : les opérations sur des tableaux entiers, sans boucle ; en anglais.
:::
