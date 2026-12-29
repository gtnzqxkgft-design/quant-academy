## Trente-sept jours, pas un de plus {#S1}

:::mission ref=K01 kp=QUANT-402.C6:parametres retour=S6 titre="18 %, 2 %, 1 %"
Regarde les voisins avant de regarder le gagnant.
--- apres ---
Un résultat robuste survit quand on bouge un peu tout le reste : les réglages, les années, les frais, le hasard.
:::

:::predire ref=K02 kp=QUANT-402.C6:controle titre="Mille stratégies sans idée"
Compare-toi à ceux qui n'ont pas réfléchi.
--- apres ---
Avant de croire un gain, on demande : que gagne le hasard, avec les mêmes règles ?
:::

## Bouger les réglages {#S2}

:::predire ref=K03 kp=QUANT-402.C6:parametres figure=plateau titre="Le plateau et le pic"
Chaque point est un réglage.
--- apres ---
On cherche une zone, pas un point.
:::

:::exemple ref=K04/1 kp=QUANT-402.C6:parametres pourquoi_apres=1 titre="Juger avec les voisins"
Réglages voisins : 2 %, 16 %, 3 %.
--- etape but="Additionner" ---
$2 + 16 + 3 = 21$.
--- etape but="Diviser" ---
$21 \div 3 = 7$ % : bien moins que 16 %.
:::

:::carte ref=K05 kp=QUANT-402.C6:parametres titre="Écraser les pics"
Une tranche de trois valeurs, puis une moyenne.
:::

:::estompe ref=K06 kp=QUANT-402.C6:parametres montrer=0 titre="20 jours ou 40 jours ?"
**L'idée** : le meilleur seul contre le meilleur entouré.
--- etape but="Le gagnant apparent" ---
Lis le plus grand gain.
--- etape but="Avec ses voisins" ---
Fais la moyenne des trois.
--- etape but="Son concurrent" ---
Recommence autour de 40 jours.
:::

:::piege ref=K07 kp=QUANT-402.C6:parametres confiance=oui titre="Un plateau à 40 %"
Trop beau partout, c'est encore trop beau.
--- apres ---
Que partagent tous ces réglages ? Le même moteur, avec les mêmes erreurs. Un plateau se vérifie avec le décalage du chapitre 1.
:::

:::recap refs=P1,K08/1 kp=QUANT-402.C6:parametres titre="Un cran de côté"
:::

## Découper le temps {#S3}

:::predire ref=K09 kp=QUANT-402.C6:periodes titre="L'année qui fait tout"
45 points sur 50.
--- apres ---
On regarde toujours le gain année par année, jamais seulement le total.
:::

:::carte ref=K10/1 kp=QUANT-402.C6:periodes lire=def-periodes titre="La part de la meilleure année"
Divise par le total.
:::

:::carte ref=K11 kp=QUANT-402.C6:periodes titre="Une alerte en une ligne"
`max` et `sum` font tout le travail.
:::

:::estompe ref=K12 kp=QUANT-402.C6:periodes montrer=0 titre="Cinq jours sur 250"
**L'idée** : retirer les meilleurs jours, et regarder ce qui reste.
--- etape but="Sans eux" ---
Soustrais.
--- etape but="Leur part du gain" ---
Rapporte-les au total.
--- etape but="Leur part du temps" ---
Rapporte-les aux 250 jours.
:::

:::piege ref=K13 kp=QUANT-402.C6:periodes confiance=oui titre="Une année exceptionnelle"
Pourquoi celle-là, et pas une autre ?
--- apres ---
L'aurais-tu retirée si la stratégie y avait gagné ? Retirer une année après coup est un réglage caché.
:::

:::recap refs=P2,K14/1 kp=QUANT-402.C6:periodes titre="Part et série gagnante"
:::

## Le hasard comme adversaire {#S4}

:::predire ref=K15 kp=QUANT-402.C6:controle titre="Investi au hasard"
Le marché monte, et tu es souvent dedans.
--- apres ---
Une partie du gain vient du marché. Il faut la retirer avant de parler de talent.
:::

:::carte ref=K18 kp=QUANT-402.C6:controle lire=met-hasard titre="Fabriquer des adversaires"
Mêmes règles pour tous.
:::

:::carte ref=K16/1 kp=QUANT-402.C6:controle lire=prop-pvaleur titre="Ta place parmi eux"
Compte ceux qui font aussi bien, ou mieux.
:::

:::carte ref=K17 kp=QUANT-402.C6:controle titre="Le classement en Python"
Qui compte-t-on, exactement ?
:::

:::piege ref=K19 kp=QUANT-402.C6:controle confiance=oui titre="Des adversaires fatigués"
Compte leurs ordres.
--- apres ---
Contre quoi as-tu gagné ? Contre des frais. Donne aux tirages le même nombre d'ordres et le même temps investi.
:::

:::recap refs=P3,K20/1 kp=QUANT-402.C6:controle titre="Place et avance"
:::

## Secouer les hypothèses {#S5}

:::predire ref=K21 kp=QUANT-402.C6:hypotheses titre="Un jour de retard"
Une seule chose a changé.
--- apres ---
Chaque hypothèse du test se secoue à son tour : le délai, les frais, les titres, le prix obtenu.
:::

:::manipuler ref=K23 kp=QUANT-402.C6:hypotheses modele=fonction famille=exponentielle u0=16 taux=-0.5 x=0 x_min=0 x_max=6 x_pas=1 niveau=2 y_min=0 y_max=18 nom_x="jours de retard" nom_y="gain brut" unite_y=% lettre=t sans=formule masquer=antecedent titre="La durée de vie d'un signal"
Retarde les ordres, jour après jour.
:::

:::carte ref=K22/1 kp=QUANT-402.C6:hypotheses lire=met-secouer titre="Doubler les frais"
Pars du gain net.
:::

:::carte ref=K25/1 kp=QUANT-402.C6:hypotheses titre="Combien placer ?"
Prévois pire que le test.
:::

:::piege ref=K24 kp=QUANT-402.C6:hypotheses confiance=oui titre="Tous les contrôles sont verts"
Que manque-t-il encore à ton test ?
--- apres ---
Qu'as-tu mesuré jusqu'ici ? Du passé. Quelques mois avec de petites sommes apprennent ce qu'aucun backtest ne montre.
:::

:::recap refs=P4,K25/2 kp=QUANT-402.C6:hypotheses titre="Frais doublés, mise prudente"
:::

## Comme un quant {#S6}

:::carte ref=K26 kp=QUANT-402.C6:parametres titre="Le pic contre le plateau"
Lis les deux tranches.
:::

:::carte ref=K31/1 kp=QUANT-402.C6:parametres titre="Tout bouger à la fois"
Trois valeurs par paramètre.
:::

:::carte ref=K27 kp=QUANT-402.C6:controle titre="Faire glisser ton signal"
Un adversaire qui te ressemble.
:::

:::carte ref=K28/1 kp=QUANT-402.C6:controle titre="Combien de réglages, déjà ?"
La correction du chapitre 2 revient.
:::

:::carte ref=K29 kp=QUANT-402.C6:periodes titre="Dix bonnes années, dix vides"
Coupe au milieu.
:::

:::carte ref=K30 kp=QUANT-402.C6:hypotheses titre="Devant le comité"
Que veut-on vraiment savoir ?
:::

:::recap refs=K10/2,K14/2 kp=QUANT-402.C6:periodes titre="Deux derniers contrôles"
:::
