## Combien, et quand ? {#S1}

:::presentation
Un écart qui revient ne suffit pas : il faut savoir à quelle vitesse, avec quelle agitation, et si le gain dépasse les coûts. Ce chapitre construit le modèle le plus simple d'un écart, puis en tire une règle d'entrée, de sortie et d'abandon.
:::

:::objectifs
- Prévoir un écart avec un modèle de retour à la moyenne.
- Calculer une demi-vie.
- Mesurer un écart avec un score z.
- Écrire une règle d'entrée, de sortie et de durée limite.
:::

## Prévoir le retour {#S2}

:::definition id=def-ou titre="Retour à la moyenne, jour par jour"
$$x_{t+1} = m + \varphi (x_t - m) + \varepsilon_{t+1}, \qquad 0 < \varphi < 1.$$
$m$ est la moyenne, $\varphi$ la part de la distance gardée chaque jour, $\varepsilon$ un hasard de moyenne nulle. C'est la version « un pas par jour » du modèle d'**Ornstein-Uhlenbeck**. Avec $\varphi = 1$, l'écart ne revient plus.
:::

:::exemple titre="Trois jours de prévision"
$m = 0$, $\varphi = 0{,}5$, écart de 24. Que prévoit le modèle ?

--- solution ---

12, puis 6, puis 3. Ce sont des moyennes : la vraie trajectoire tremble autour.
:::

:::point id=P1 type=nombre reponse="18"
Un écart de moyenne nulle vaut 20 et garde 90 % de sa valeur chaque jour. Que prévois-tu pour demain ?
:::

## La demi-vie {#S3}

:::propriete id=prop-demivie titre="Demi-vie"
Après $h$ jours, il reste en moyenne $\varphi^h$ de la distance. La moitié a disparu quand
$$h = \frac{\ln(0{,}5)}{\ln(\varphi)}.$$
:::

:::demonstration de=prop-demivie
Chaque jour multiplie la distance attendue par $\varphi$. Après $h$ jours : $\varphi^h$. On cherche $\varphi^h = 0{,}5$, donc $h \ln(\varphi) = \ln(0{,}5)$.
:::

:::exemple titre="Des parts gardées aux jours"
Que donnent $\varphi = 0{,}5$, $0{,}9$ et $0{,}99$ ?

--- solution ---

1 jour, environ 6,6 jours, environ 69 jours. Entre 0,9 et 0,99, la part gardée change peu, mais l'attente est dix fois plus longue.
:::

:::point id=P2 type=nombre reponse="15"
Un écart de 16 € a une demi-vie de 5 jours. Après combien de jours vaut-il 2 €, en moyenne ?
:::

## Rare, ou ordinaire ? {#S4}

:::definition id=def-score titre="Score z"
$$z = \frac{x - m}{s}$$
où $s$ est l'écart-type habituel de l'écart. On mesure $m$ et $s$ sur les jours **précédents**.
:::

:::propriete id=prop-longterme titre="Écart-type de long terme"
Si le hasard d'un jour a un écart-type $\sigma$, celui de l'écart vaut $\dfrac{\sigma}{\sqrt{1 - \varphi^2}}$.
:::

:::demonstration de=prop-longterme
Une fois l'écart stable, sa variance $V$ ne change plus d'un jour à l'autre : $V = \varphi^2 V + \sigma^2$. Donc $V = \dfrac{\sigma^2}{1 - \varphi^2}$.
:::

:::point id=P3 type=nombre reponse="2"
Moyenne 5, écart-type 3, écart d'aujourd'hui 11. Quel est le score z ?
:::

## Entrer, sortir {#S5}

:::methode titre="Une règle complète"
1. Entrer quand le score dépasse un seuil, par exemple 2.
2. Sortir quand il repasse sous un seuil plus bas, par exemple 0,5.
3. Fermer après une durée limite, par exemple trois ou quatre demi-vies.
4. Fermer au-delà d'une perte fixée d'avance.
:::

:::definition id=met-regle titre="Durée limite"
Après trois demi-vies, il devrait rester en moyenne un huitième de la distance. Si rien n'a bougé, les données contredisent le modèle : on ferme.
:::

:::attention
Un score qui grandit peut annoncer une meilleure affaire, ou une relation cassée. Le score seul ne permet pas de choisir.
:::

:::point id=P4 type=nombre reponse="6" unite=€
On entre au score 2, on sort au score 0,5. L'écart-type vaut 4 €. Quel gain espère-t-on par unité, en €, avant les coûts ?
:::

## Comme un quant {#S6}

:::exemple titre="Choisir un seuil"
Seuil bas : 40 occasions par an, 3 € chacune. Seuil haut : 15 occasions, 7 € chacune. Coût : 2 € par occasion. Lequel garder ?

--- solution ---

Bas : $40 \times (3 - 2) = 40$ €. Haut : $15 \times (7 - 2) = 75$ €. Le seuil haut gagne, à cause des coûts. On vérifie ensuite que des seuils voisins donnent un résultat voisin.
:::

## Récapitulatif {#S7}

:::resume
- Chaque jour, l'écart garde une part de sa distance à la moyenne.
- La demi-vie mesure la vitesse du retour.
- Le score z mesure la rareté.
- Entrer haut, sortir plus bas, abandonner à temps.
- Un retour attendu n'est jamais certain.
:::

:::references
- [avellaneda-lee-2010] couvre : des résidus modélisés comme revenant vers leur moyenne ; notice et résumé lus, article non ouvert.
- [mit-18-s096] couvre : les séries temporelles et les processus de retour à la moyenne ; en anglais.
- [python-tutoriel-fr] couvre : les fonctions et les boucles utilisées dans les programmes.
:::
