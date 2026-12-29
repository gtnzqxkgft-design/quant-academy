## Toujours le meilleur prix {#S1}

:::presentation
Une liste sait tout faire, mais pas toujours vite. Quatre structures règlent la plupart des cas : la pile, la file, le tas et la table de hachage. À la fin, tu les assembles dans un petit carnet d'ordres.
:::

:::objectifs
- Choisir entre une pile et une file.
- Garder la plus petite valeur en tête avec un tas.
- Expliquer pourquoi un dictionnaire est si rapide.
- Écrire un mini carnet d'ordres.
:::

## Pile et file {#S2}

:::definition id=def-pile titre="Pile et file"
Une **pile** rend d'abord la dernière valeur posée : `append` et `pop` sur une liste. Une **file** rend d'abord la première arrivée : `append` et `popleft` sur une `deque`, du module `collections`.
:::

:::point id=P1 type=nombre reponse="7"
On pose 2, 7, 4 et 9 sur une pile. On en reprend deux. Quelle valeur est maintenant sur le dessus ?
:::

## Le tas {#S3}

:::definition id=def-tas titre="Tas"
Un tas est un arbre rangé dans une liste : la case $i$ a pour enfants les cases $2i + 1$ et $2i + 2$, et chaque parent est plus petit que ses enfants. Le sommet est donc la plus petite valeur. Lire le sommet est immédiat ; entrer ou sortir coûte environ $\log_2 n$ échanges.
:::

:::python
```python
import heapq
t = [5, 2, 8]
heapq.heapify(t)
heapq.heappush(t, 1)
print(heapq.heappop(t))
print(t[0])
```
:::

:::point id=P2 type=nombre reponse="10"
Un tas contient environ 1 024 valeurs. Une nouvelle arrive en bas. Combien d'échanges au plus, environ, pour qu'elle atteigne le sommet ?
:::

## La table de hachage {#S4}

:::definition id=def-hachage titre="Table de hachage"
Une fonction transforme la clé en numéro de case. Deux clés peuvent tomber dans la même case : c'est une **collision**. On garde alors les deux, et on compare les clés. Les dictionnaires et les ensembles de Python fonctionnent ainsi.
:::

:::attention
Une clé ne doit jamais changer : un nombre, un texte ou un tuple conviennent, une liste non.
:::

:::point id=P3 type=nombre reponse="7"
Une table de 10 cases range chaque clé selon son reste par 10. Dans quelle case va la clé 47 ?
:::

## Choisir sa structure {#S5}

:::definition id=def-carnet titre="Carnet d'ordres"
Un carnet garde les achats et les ventes en attente. Le meilleur achat est le plus **haut**, la meilleure vente la plus **basse**. À prix égal, le premier arrivé est servi d'abord : priorité au prix, puis au temps.
:::

:::point id=P4 type=nombre reponse="2"
Trois ventes attendent : l'ordre 1 à 103 €, l'ordre 2 à 101 €, puis l'ordre 3 à 101 €. Quel numéro est servi en premier ?
:::

## Comme un quant {#S6}

:::exemple titre="Une annulation sans recherche"
Un ordre au milieu du tas est annulé. Comment éviter de le chercher ?

--- solution ---

On ajoute son numéro à un ensemble d'ordres annulés. Quand il arrive au sommet, on le retire et on regarde le suivant. Chaque ordre n'est retiré qu'une seule fois.
:::

:::methode titre="Quelle structure ?"
1. Retrouver par nom : dictionnaire.
2. Savoir si c'est déjà vu : ensemble.
3. Toujours le plus petit ou le plus grand : tas.
4. L'ordre d'arrivée : `deque`.
5. Revenir en arrière : pile.
:::

**Ton tour.** Ajoute une quantité à chaque ordre du mini carnet, et sers un achat sur plusieurs ventes.

## Récapitulatif {#S7}

:::resume
- Pile : dernier posé, premier repris.
- File : premier arrivé, premier servi, avec `deque`.
- Tas : la plus petite valeur au sommet.
- Hachage : la clé donne sa case par un calcul.
- Un carnet sert le prix, puis le temps.
:::

:::references
- [python-tutoriel-fr] couvre : les piles, les files et les dictionnaires.
- [mit-6-006] couvre : les tas et le hachage ; en anglais.
:::
