## Une marge à choisir {#S1}

:::presentation
Un modèle financier prolonge une entreprise dans le futur. Avant la première formule, il faut choisir ses hypothèses : croissance, marge, délais, investissements. Ce chapitre montre comment les tirer de cinq ans de comptes, et comment les défendre.
:::

:::objectifs
- Calculer cinq ans de marges, de délais et d'investissements, comparables d'une année à l'autre.
- Décider si une année anormale peut être écartée, et l'écrire.
- Mesurer une croissance annuelle moyenne et juger la source d'une prévision.
- Rédiger une hypothèse que quelqu'un d'autre peut vérifier.
:::

Orvaline et toutes les entreprises de ce chapitre sont fictives. Les montants sont en millions d'euros. Les années $-4$ à $0$ sont passées ; les années $1$ à $3$ sont prévues. L'année compte $360$ jours.

:::definition id=def-ratio titre="Ratio sur ventes"
Un ratio sur ventes rapporte une ligne des comptes aux ventes de la même année :
$$\text{marge d'EBITDA} = \frac{\text{EBITDA}}{\text{ventes}}.$$

Il enlève l'effet de la taille et rend les années comparables.
:::

:::point id=P1 type=nombre reponse="18" unite="%"
Une société vend pour $320$ M€ et dégage $57{,}6$ M€ d'EBITDA. Quelle est sa marge d'EBITDA, en % ?
:::

## Ce qui fait bouger chaque ligne {#S2}

Toutes les lignes ne dépendent pas des ventes. Le BFR suit l'activité. Les dotations suivent les machines achetées. Un loyer suit son bail. On choisit donc, pour chaque ligne, la grandeur qui la fait vraiment bouger.

:::definition id=def-jours titre="BFR en jours de ventes"
$$\text{BFR en jours} = \frac{\text{BFR}}{\text{ventes annuelles}} \times 360.$$

Un nombre de jours stable signifie que le BFR grandit au rythme des ventes.
:::

:::exemple titre="Un BFR plus gros, des délais inchangés"
Le BFR d'Orvaline passe de $50$ à $60$, et ses ventes de $340$ à $400$.

--- solution ---
En jours : $\frac{50}{340} \times 360 \approx 53$, puis $\frac{60}{400} \times 360 = 54$. Le BFR a grossi avec l'activité ; les délais n'ont presque pas bougé.
:::

## Le droit d'écarter une année {#S3}

:::definition id=def-ecartee titre="Année écartée"
On écarte une année d'une moyenne quand trois conditions sont réunies : un fait daté l'explique, ce fait est étranger au fonctionnement normal du métier, et le choix est écrit à côté du calcul.
:::

Un creux de cycle ne s'écarte pas : dans un secteur cyclique, il reviendra. Une année écartée fausse aussi la croissance de l'année suivante, qui part d'une base trop basse. On enjambe alors l'année abîmée.

:::definition id=def-croissance titre="Croissance annuelle moyenne"
Si une grandeur passe de $A$ à $B$ en $n$ années :
$$g = \left(\frac{B}{A}\right)^{1/n} - 1.$$

C'est le taux constant qui, répété $n$ fois, mène de $A$ à $B$.
:::

:::exemple titre="Orvaline sur quatre ans"
Les ventes passent de $250$ (année $-4$) à $400$ (année $0$).

--- solution ---
Quatre années s'écoulent. $\left(\frac{400}{250}\right)^{1/4} = 1{,}6^{0{,}25} \approx 1{,}125$ : environ $12{,}5$ % par an.
:::

:::point id=P2 type=nombre reponse="13" unite="%"
Marges sur cinq ans : $12$ ; $13$ ; $4$ ; $14$ ; $13$ %. L'année à $4$ % est celle d'une longue grève, documentée. Quelle marge retiens-tu, en % ?
:::

## D'où vient la croissance ? {#S4}

Une croissance passée décrit. Un carnet de commandes signé engage. Une étude de marché parle du secteur, pas de l'entreprise. Plus une source engage quelqu'un, plus elle est solide. Et une croissance forte ralentit presque toujours : garder le même pourcentage demande chaque année plus de ventes nouvelles.

:::definition id=def-hypothese-ecrite titre="Hypothèse documentée"
Une hypothèse documentée porte sa valeur, sa source, sa raison, et si possible son poids : ce que change un petit écart sur le résultat.
:::

:::point id=P3 type=nombre reponse="10" unite="%"
Les ventes passent de $200$ à $242$ M€ en deux ans. Quelle est leur croissance annuelle moyenne, en % ?
:::

## Le classeur d'Orvaline {#S5}

Les hypothèses retenues pour la suite du module :

- croissance des ventes : $25$ %, $20$ %, puis $10$ % ;
- marge d'EBITDA : $20$ % ;
- BFR : $54$ jours de ventes ;
- investissements : $40$, $45$ et $45$ millions d'euros.

:::exemple titre="Le poids d'un point de marge"
Les ventes prévues pour l'année $1$ sont de $500$.

--- solution ---
Un point de marge vaut $1$ % de $500$, soit $5$ millions d'euros d'EBITDA. Un jour de BFR vaut $\frac{500}{360} \approx 1{,}4$ million d'euros. La marge mérite donc plus d'attention que le délai.
:::

:::point id=P4 type=nombre reponse="6" unite="M€"
Ventes prévues : $600$ M€. Combien vaut un point de marge d'EBITDA, en M€ ?
:::

## Comme en entretien {#S6}

Devant un historique, commence par la question « que s'est-il passé ? », puis calcule. Sépare la croissance interne de celle qui a été achetée. Annonce toujours ce que tu as écarté.

:::definition id=def-douze titre="Douze derniers mois"
Les ventes des douze derniers mois s'obtiennent en faisant glisser la fenêtre :
$$\text{dernier exercice} + \text{période récente} - \text{même période de l'an dernier}.$$
:::

:::resume
- On compare des ratios, pas des euros.
- Chaque ligne suit son propre moteur : ventes, plan ou contrat.
- Une année s'écarte pour un fait daté, étranger au métier, et par écrit.
- Croissance moyenne : le multiplicateur total, puis la racine.
- Une hypothèse porte une valeur, une source, une raison et un poids.
:::

:::references
- [icaew-modelling] couvre : la séparation des hypothèses, leur documentation et leur contrôle ; guide gratuit, en anglais.
- [vernimmen-feuilles] couvre : des tableaux de ratios et de prévisions au tableur.
- [info-financiere] couvre : les rapports annuels des sociétés cotées françaises, pour le travail personnel.
:::
