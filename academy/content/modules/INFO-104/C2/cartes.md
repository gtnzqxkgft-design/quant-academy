## La moyenne qui ment {#S1}

:::mission ref=K01 kp=INFO-104.C2:cumul retour=S6 titre="Zéro en moyenne"
Une hausse, une baisse, le même pourcentage.
--- apres ---
Résumer des rendements est un piège classique. NumPy fait tous les calculs, à toi de demander le bon.
:::

:::predire ref=K02 kp=INFO-104.C2:resume titre="Trois questions"
Une méthode par question, un point avant, des parenthèses après.
--- apres ---
On lit : « `r`, donne ta somme ». La même écriture marche pour une dizaine de questions.
:::

## Résumer {#S2}

:::carte ref=K03 kp=INFO-104.C2:resume lire=def-resume titre="Combien, ou lequel ?"
Deux méthodes qui se ressemblent.
:::

:::exemple ref=K04/1 kp=INFO-104.C2:resume pourquoi_apres=1 titre="Un écart-type de tête"
`np.array([4, 12]).std()`.
--- etape but="La moyenne" ---
$(4 + 12) \div 2 = 8$.
--- etape but="La distance" ---
4 et 12 sont tous deux à 4 de la moyenne : l'écart-type vaut 4.
:::

:::carte ref=K05 kp=INFO-104.C2:resume titre="Vingt jours seulement"
Un petit échantillon, pas toute l'histoire.
:::

:::estompe ref=K07 kp=INFO-104.C2:resume montrer=2 titre="D'un jour à un an"
**L'idée** : mesurer un jour, puis agrandir avec la racine du temps.
--- etape but="Mesurer un jour" ---
`r.std(ddof=1)`, l'écart-type d'un échantillon.
--- etape but="Compter les séances" ---
252 dans une année.
--- etape but="Agrandir" ---
L'écart-type d'un jour, fois la racine de 252.
:::

:::recap refs=P1,K06/1 kp=INFO-104.C2:resume titre="Moyenne et variance"
:::

## Depuis le début {#S3}

:::predire ref=K08 kp=INFO-104.C2:cumul titre="À chaque pas"
Quatre cases en entrée. Combien en sortie ?
--- apres ---
Un cumul garde toute l'histoire : c'est la courbe, pas seulement son dernier point.
:::

:::estompe ref=K09 kp=INFO-104.C2:cumul montrer=2 titre="La courbe de 100 €"
**L'idée** : transformer chaque rendement en facteur, puis enchaîner les facteurs.
--- etape but="Des facteurs" ---
`1 + r` : +10 % devient 1,1.
--- etape but="Partir de 100" ---
Le résultat sera multiplié par 100.
--- etape but="Enchaîner" ---
Le produit cumulé des facteurs.
:::

:::piege ref=K13 kp=INFO-104.C2:cumul confiance=oui titre="Dix pour cent en moyenne"
La moyenne est positive.
--- apres ---
Plus les rendements bougent, plus la moyenne simple exagère. Pour savoir ce que tu possèdes, multiplie les facteurs.
:::

:::carte ref=K11 kp=INFO-104.C2:cumul lire=def-cumul titre="Le sommet du moment"
Un cumul qui ne sait que monter.
:::

:::carte ref=K12 kp=INFO-104.C2:cumul figure=sommet titre="La pire baisse"
Le chiffre qui fait fuir les clients d'un fonds.
:::

:::recap refs=P2,K10/1 kp=INFO-104.C2:cumul titre="Somme ou produit ?"
:::

## Quel axe ? {#S4}

:::predire ref=K14 kp=INFO-104.C2:axe titre="Deux directions"
De haut en bas, ou de gauche à droite.
--- apres ---
Retiens une seule phrase : l'axe que l'on nomme est celui qui **disparaît**.
:::

:::classer ref=K16 kp=INFO-104.C2:axe titre="Par jour, ou par action ?"
Compte les nombres que tu veux obtenir.
:::

:::carte ref=K17 kp=INFO-104.C2:axe lire=prop-axe titre="Le rendement du portefeuille"
Des parts, des rendements, un nombre par jour.
:::

:::carte ref=K18 kp=INFO-104.C2:axe titre="À chacun sa moyenne"
Après ce calcul, les actions deviennent comparables.
:::

:::piege ref=K19 kp=INFO-104.C2:axe confiance=oui titre="La même chose, par jour"
On change juste un 0 en 1.
--- apres ---
`keepdims=True` garde une dimension de 1 à la place de celle qui disparaît. C'est elle qui permet la diffusion.
:::

:::recap refs=P3,K15/1,K31/1 kp=INFO-104.C2:axe titre="Ce qui reste"
:::

## Le hasard qui se répète {#S5}

:::carte ref=K20 kp=INFO-104.C2:hasard titre="La graine"
Du hasard, mais pas n'importe lequel.
:::

:::classer ref=K21 kp=INFO-104.C2:hasard titre="Trois tirages"
Une cloche, un dé, un sac.
:::

:::carte ref=K32 kp=INFO-104.C2:hasard titre="Trois nombres dans la parenthèse"
Chacun a son rôle.
:::

:::carte ref=K23 kp=INFO-104.C2:hasard lire=def-hasard titre="Toujours les mêmes"
Une fonction dont on peut vérifier le résultat.
:::

:::carte ref=K25 kp=INFO-104.C2:hasard titre="Compter pour estimer"
Pas de formule : on compte les cas.
:::

:::recap refs=P4,K22/1 kp=INFO-104.C2:hasard titre="La borne du haut"
:::

## Comme un quant {#S6}

:::carte ref=K27 kp=INFO-104.C2:hasard titre="Mille jours inventés"
Cinq lignes, un seul ordre.
:::

:::carte ref=K26 kp=INFO-104.C2:resume titre="Le gain par unité de risque"
Le chiffre le plus demandé aux stratégies.
:::

:::piege ref=K28 kp=INFO-104.C2:hasard confiance=oui titre="La graine 7"
Six échecs, une réussite.
--- apres ---
Choisir la graine qui arrange, c'est choisir son résultat. Le même piège existe avec les périodes et les réglages.
:::

:::carte ref=K29/1 kp=INFO-104.C2:resume titre="Du jour à la période"
Sans programme, cette fois.
:::

:::recap refs=K24/1,K22/2 kp=INFO-104.C2:hasard titre="Combien de tirages ?"
:::
