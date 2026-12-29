## Le test qui ne voit que les gagnants {#S1}

:::presentation
Un calcul juste sur des données biaisées donne un résultat faux, et rien ne le signale. Ce chapitre passe en revue les pièges qui embellissent le passé : les absents, les prix non corrigés, les chiffres revus après coup, les fichiers qui changent.
:::

:::objectifs
- Reconnaître et mesurer le biais du survivant.
- Corriger une division, un dividende, une monnaie.
- Retrouver ce que l'on savait à une date donnée.
- Garder une trace qui permet de tout refaire.
:::

## Ceux qui ont disparu {#S2}

:::definition id=def-survie titre="Biais du survivant"
On étudie ceux qui existent encore et on oublie ceux qui ont disparu. La moyenne des survivants est souvent plus belle que celle de tous. Remède : la liste **de l'époque**, avec le dernier rendement de ceux qui sont partis.
:::

:::point id=P1 type=nombre reponse="2" unite="%"
8 fonds ouverts gagnent 10 % en moyenne. 2 fonds fermés ont perdu 30 % en moyenne. Quelle est la moyenne des 10 fonds, en % ?
:::

## Des prix que l'on peut comparer {#S3}

:::definition id=def-ajuste titre="Prix corrigé"
Après une division par $k$, on divise par $k$ tous les prix d'avant. Un dividende se corrige aussi : le rendement total d'une journée est $\frac{q + d - p}{p}$, avec $p$ la veille, $q$ le soir et $d$ le dividende.
:::

:::propriete id=prop-change titre="Rendement dans ta monnaie"
Une action gagne $r$ dans sa monnaie, et cette monnaie gagne $x$ contre la tienne. Ton rendement est $(1 + r)(1 + x) - 1$.
:::

:::demonstration de=prop-change
Un prix $P$ dans une monnaie qui vaut $C$ te coûte $P \times C$. À la fin, il vaut $P(1 + r) \times C(1 + x)$. Le rapport des deux est $(1 + r)(1 + x)$.
:::

:::point id=P2 type=nombre reponse="30" unite="€"
Une action vaut 120 € le lundi. Mardi, elle est divisée en quatre. Quel prix corrigé notes-tu pour lundi, en euros ?
:::

## La valeur de l'époque {#S4}

:::definition id=def-date titre="Donnée « à la date »"
On garde chaque version avec sa date de publication. Au jour $d$, on lit la dernière version parue au plus tard ce jour-là : on filtre `pub <= d`, puis on prend la dernière.
:::

:::point id=P3 type=nombre reponse="1.8"
Une croissance est annoncée à 1,8 le 5 juin, puis corrigée à 2,3 le 20 juillet. Quelle valeur connaît-on le 10 juin ?
:::

## Pouvoir tout refaire {#S5}

:::propriete id=met-controle titre="Contrôler à chaque fois"
Une fonction de contrôle rend la **liste** des problèmes trouvés : doublons, prix nuls, dates manquantes, trop peu de lignes. Elle tourne à chaque nouveau fichier. Une liste vide veut dire « rien trouvé », pas « tout est juste ».
:::

:::attention
Le fichier reçu ne se modifie jamais. Une correction s'écrit dans le programme, avec sa raison, et produit un autre fichier.
:::

:::point id=P4 type=nombre reponse="980"
Un fichier a 1 000 lignes. Une règle en retire 12, une autre 8. Combien de lignes doit contenir le fichier propre ?
:::

## Comme un quant {#S6}

:::exemple titre="Un test trop beau"
Un collègue montre un test à 30 % par an. Que demandes-tu ?

--- solution ---

Je demande la liste d'actions utilisée à chaque date, et ce que deviennent les entreprises disparues. Je demande si les prix sont corrigés, quand les comptes étaient publiés, combien de règles ont été essayées. Puis je demande le fichier et le code, pour refaire le calcul.
:::

:::methode titre="Avant de croire un test"
1. Les disparus sont-ils dans les données ?
2. Les rendements comptent-ils divisions, dividendes et monnaie ?
3. Chaque information était-elle parue ce jour-là ?
4. Combien de règles ont été essayées ?
5. Quelqu'un d'autre peut-il refaire le même nombre ?
:::

**Ton tour.** Trouve une publicité qui affiche de très bons résultats, et cherche qui manque.

## Récapitulatif {#S7}

:::resume
- Survivants : chercher ceux qui manquent.
- Division : corriger les prix d'avant.
- Monnaie : composer les deux rendements.
- Chiffre corrigé : deux dates, et `pub <= d`.
- Fichier reçu intact, contrôles, journal.
:::

:::references
- [pandas-10-minutes] couvre : filtrer, trier et regrouper ; en anglais.
- [openstax-finance] couvre : les rendements et les dividendes ; en anglais.
:::
