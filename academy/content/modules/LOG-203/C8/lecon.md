## Un samedi, à l'aube {#S1}

:::presentation
Certaines pièces coûtent deux euros et arrêtent une usine. Ce chapitre t'apprend à trouver le fournisseur dont tout dépend, à reconnaître celui qui faiblit, à calculer combien de temps tu tiens sans lui, et à dire ce que vaut une parade. Deux incendies réels servent de fil : l'un a rassemblé des centaines d'entreprises, l'autre a séparé deux géants du téléphone. Les autres nombres sont des exemples fictifs. Pour une avance ou une clause, on demande à un juriste.
:::

:::objectifs
- Repérer un fournisseur critique, même petit.
- Lire les signes d'une entreprise en difficulté.
- Dimensionner un stock jusqu'à l'arrivée d'un remplaçant.
- Comparer le prix d'une parade et la perte qu'elle évite.
:::

## Voir qui tient tout {#S2}

:::definition id=def-critique titre="Fournisseur critique"
Celui dont l'arrêt **bloque ta production**, et qu'il faut **longtemps** pour remplacer. Le montant de tes achats n'y change rien. On le trouve avec trois questions : qui d'autre sait faire cette pièce ? En combien de jours ? Que coûte un jour sans elle ?
:::

:::exemple titre="La valve de frein"
Le 1er février 1997, l'usine Aisin de Kariya brûle. Elle fournissait presque toutes les valves de frein d'un modèle courant à Toyota, qui en gardait quelques jours. Que se passe-t-il ?

--- solution ---

En quelques jours, la plupart des chaînes de Toyota s'arrêtent. Plus de deux cents entreprises, dont certaines n'avaient jamais fait de valve, se partagent le travail à partir des plans. La production reprend en moins d'une semaine, ou un peu plus selon les récits. Une pièce simple, une seule adresse, et une entraide préparée par des années de travail commun.
:::

:::point id=P1 type=nombre reponse="10" unite="jours"
Un fournisseur unique s'arrête 14 jours. Tu as 4 jours de stock. Combien de jours seras-tu sans pièce ?
:::

## Un fournisseur qui tousse {#S3}

:::definition id=def-signes titre="Cinq signes de fragilité"
**Retards** qui s'allongent. **Défauts** qui montent. Demandes de **paiement plus rapide**. **Départs** de personnes clés, ou d'un gros client. **Dépendance** : tu pèses très lourd dans ses ventes, ou il pèse trop peu dans ses propres choix. Un signe se note. Plusieurs signes se visitent.
:::

:::attention
Trop gros client, tu portes le fournisseur : si tu réduis d'un coup, il tombe. Trop petit client, tu passes après les autres quand il manque des pièces. Connais ta part, dans les deux sens.
:::

:::point id=P2 type=nombre reponse="60" unite="%"
Un fournisseur vend pour 3 millions d'euros par an, dont 1,8 million à toi. Quelle part de ses ventes représentes-tu ?
:::

## Tenir jusqu'à la reprise {#S4}

:::propriete id=prop-tenir titre="Le stock qui tient jusqu'au suivant"
Tu utilises $c$ pièces par jour. Un remplaçant livre sa première bonne pièce au bout de $T$ jours. Il faut $c \times T$ pièces en tout. Avec $S$ pièces déjà là, il en manque $c \times T - S$, si ce nombre est positif.
:::

:::demonstration de=prop-tenir
Pendant $T$ jours, la consommation est $c \times T$. Rien n'arrive pendant ce temps, donc tout doit venir du stock : il faut $S \geq c \times T$. Sinon, il s'épuise au bout de $\dfrac{S}{c}$ jours, et l'arrêt dure $T - \dfrac{S}{c}$ jours. En pièces, cela fait $c \times T - S$.
:::

:::exemple titre="Deux téléphones, un incendie"
Le 17 mars 2000, un incendie touche une usine de puces au Nouveau-Mexique. Nokia et Ericsson en dépendent. Pourquoi deux destins si différents ?

--- solution ---

Nokia prend l'alerte au sérieux tout de suite, envoie des équipes, réserve la production d'autres usines et adapte ses téléphones. Ericsson réagit plus tard, et n'avait pas d'autre source pour cette puce. Il estime avoir manqué au moins 400 millions de dollars de ventes. L'incendie n'explique pas tout le reste, mais il a coûté cher à celui qui a attendu.
:::

:::point id=P3 type=nombre reponse="2000" unite="pièces"
Un remplaçant serait prêt en 25 jours. Tu utilises 80 pièces par jour, et tu n'as pas de stock. Combien de pièces pour tenir ?
:::

## Ce que vaut une parade {#S5}

:::methode titre="Choisir une parade"
- **Stock** : agit tout de suite. Bien pour une pièce petite et bon marché.
- **Deuxième source** : agit en semaines. Il faut la faire travailler un peu, tout le temps.
- **Contrat** : plans, moules, droit de les reprendre, visite, alerte.
- La parade doit **survivre** à ce dont elle protège.
- Compare son prix à la perte évitée, puis secoue la probabilité.
:::

:::exemple titre="Stock, ou deuxième source ?"
Risque : 5 % par an. Un arrêt : 800 000 euros. Le stock coûte 10 000 par an et divise l'arrêt par deux. La deuxième source coûte 25 000 et le ramène à 40 000. Laquelle ?

--- solution ---

En moyenne, 30 000 euros par an contre 27 000. L'écart est trop mince pour décider. Regarde la pire année : 410 000 avec le stock, 65 000 avec la deuxième source. Si 410 000 te mettrait en danger, la réponse est là.
:::

:::point id=P4 type=nombre reponse="18000" unite="euros"
Risque d'arrêt : 5 % par an. Un arrêt coûte 600 000 euros. Une parade à 12 000 euros par an l'évite entièrement. Gain moyen par an ?
:::

## Comme en entretien {#S6}

:::exemple titre="« 15 000 euros pour une panne qui n'arrivera pas ? »"
Il faut défendre la deuxième source devant le directeur.

--- solution ---

« Une année sur vingt-cinq, à peu près, l'arrêt coûterait cinq cent mille euros. Avec la deuxième source, cinquante mille. Même si le risque est deux fois plus petit que je ne le pense, je ne voudrais pas vous annoncer cette année-là. » Le prix, la pire année, et ton doute, dit à voix haute.
:::

## Récapitulatif {#S7}

:::resume
- Critique veut dire long à remplacer, pas cher.
- Regarde aussi les fournisseurs de tes fournisseurs.
- Un signe se note, plusieurs se visitent.
- Le stock doit tenir jusqu'au remplaçant.
- La parade survit à ce dont elle protège.
- Au premier appel, on cherche ailleurs.
:::

:::references
- [sloan-aisin] couvre : l'incendie d'Aisin et l'entraide des fournisseurs.
- [aisin-1997] couvre : les dates, le stock et la reprise.
- [wsj-nokia] couvre : les deux réactions à l'incendie de 2000.
- [ericsson-histoire] couvre : le même épisode, vu par Ericsson.
:::
