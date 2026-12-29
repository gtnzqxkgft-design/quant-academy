## Un an ou seize ans {#S1}

:::mission ref=K01 kp=QUANT-402.C4:incertitude retour=S6 titre="Deux gérants, deux durées"
Demande-toi ce que la chance aurait pu faire.
--- apres ---
Un résultat sans marge d'erreur ne veut rien dire. Celle d'un Sharpe annuel est d'environ 1 après un an, et 0,25 après seize ans.
:::

:::predire ref=K02 kp=QUANT-402.C4:baisse titre="Plus 20 %, moins 20 %"
Fais les deux calculs, l'un après l'autre.
--- apres ---
Une perte pèse plus qu'un gain du même pourcentage. C'est pour cela qu'on surveille les baisses.
:::

## Du jour à l'année {#S2}

:::predire ref=K03 kp=QUANT-402.C4:annualiser titre="256 jours de hasard"
Un pas en avant, un pas en arrière.
--- apres ---
Le gain moyen suit le **temps**. La volatilité suit la **racine** du temps.
:::

:::exemple ref=K04/1 kp=QUANT-402.C4:annualiser pourquoi_apres=1 titre="Annualiser un gain"
Gain moyen : 0,02 % par jour.
--- etape but="Compter les jours" ---
Environ 250 jours de bourse dans l'année.
--- etape but="Multiplier" ---
$250 \times 0{,}02 = 5$ % par an, sans composer.
:::

:::carte ref=K05/1 kp=QUANT-402.C4:annualiser lire=prop-racine titre="La règle de 16"
Pour calculer de tête, on compte 256 jours.
:::

:::estompe ref=K06 kp=QUANT-402.C4:annualiser montrer=0 titre="Un petit gain, un grand hasard"
**L'idée** : le gain grandit plus vite que le risque.
--- etape but="Le gain" ---
Multiplie par le temps.
--- etape but="Le risque" ---
Multiplie par la racine du temps.
--- etape but="Le rapport" ---
Divise l'un par l'autre.
:::

:::piege ref=K07 kp=QUANT-402.C4:annualiser confiance=oui titre="Le fonds trop calme"
Qui a mesuré ces gains, et quand ?
--- apres ---
Un mois ressemble-t-il au précédent ? Alors la racine du temps **sous-estime** le risque de l'année.
:::

:::recap refs=P1,K08/1 kp=QUANT-402.C4:annualiser titre="Jour, trimestre, année"
:::

## Le ratio de Sharpe {#S3}

:::predire ref=K09 kp=QUANT-402.C4:sharpe titre="12 % ou 6 % ?"
Le plus gros gain n'est pas toujours le meilleur.
--- apres ---
On compare des gains **à risque égal** : c'est ce que fait le ratio de Sharpe.
:::

:::carte ref=K10/1 kp=QUANT-402.C4:sharpe lire=def-sharpe titre="Gain par unité de risque"
Soustrais, puis divise.
:::

:::estompe ref=K12 kp=QUANT-402.C4:sharpe montrer=0 titre="Doubler la mise"
**L'idée** : emprunter change le gain et le risque, pas leur rapport.
--- etape but="Le Sharpe de départ" ---
Retire le taux sans risque.
--- etape but="Le gain avec levier" ---
Deux fois le gain, moins l'emprunt.
--- etape but="Le nouveau Sharpe" ---
Recommence le calcul.
:::

:::carte ref=K11 kp=QUANT-402.C4:sharpe titre="Le Sharpe annuel en Python"
Moyenne, écart-type, puis nombre de périodes.
:::

:::piege ref=K13 kp=QUANT-402.C4:sharpe confiance=oui titre="Un Sharpe de 3"
Que vend cette stratégie, exactement ?
--- apres ---
Où est le risque ? Dans un événement rare, absent des cinq ans de données. Le Sharpe ne mesure que ce qui est arrivé.
:::

:::recap refs=P2,K14/1 kp=QUANT-402.C4:sharpe titre="Du Sharpe au gain"
:::

## Les baisses {#S4}

:::predire ref=K15 kp=QUANT-402.C4:baisse titre="100, 120, 90, 110"
Cherche le plus haut point, puis ce qui suit.
--- apres ---
Une baisse se mesure toujours depuis le dernier **sommet**.
:::

:::carte ref=K16/1 kp=QUANT-402.C4:baisse figure=baisse lire=def-baisse titre="Du sommet au creux"
Le sommet est la référence.
:::

:::carte ref=K17 kp=QUANT-402.C4:baisse titre="Suivre le sommet"
Une ligne garde la mémoire du plus haut.
:::

:::estompe ref=K18 kp=QUANT-402.C4:baisse montrer=0 titre="Sept mois de relevés"
**L'idée** : profondeur, remontée, durée.
--- etape but="La profondeur" ---
Du sommet au creux.
--- etape but="La remontée" ---
Repars du creux.
--- etape but="La durée" ---
Compte les mois entre les deux sommets égaux.
:::

:::piege ref=K19 kp=QUANT-402.C4:baisse confiance=oui titre="Jamais plus de 12 %"
Un record, c'est fait pour quoi ?
--- apres ---
Que se passera-t-il l'an prochain ? Personne ne le sait. Beaucoup préparent une baisse nettement plus forte que celle du test.
:::

:::recap refs=P3,K20/1 kp=QUANT-402.C4:baisse titre="Descendre et remonter"
:::

## La marge d'erreur {#S5}

:::predire ref=K21 kp=QUANT-402.C4:incertitude titre="Rien, mais bien noté"
Une seule année, et beaucoup de hasard.
--- apres ---
Toute mesure faite sur un échantillon a une **erreur type**. Le Sharpe n'y échappe pas.
:::

:::carte ref=K22/1 kp=QUANT-402.C4:incertitude lire=prop-erreur titre="Un sur racine du temps"
Quatre fois plus d'années, deux fois moins d'erreur.
:::

:::manipuler ref=K23 kp=QUANT-402.C4:incertitude modele=limite u="2/n^0.5" limite=0 epsilon=1 epsilon_crans=0.4,0.6,1 rang=1 rang_min=1 rang_max=30 rang_pas=1 n_max=34 y_min=-1.2 y_max=2.2 titre="Les années qu'il faut attendre"
Choisis la marge 0,6, puis avance d'année en année.
:::

:::piege ref=K24 kp=QUANT-402.C4:incertitude confiance=oui titre="Plus de données, ou plus de temps ?"
Compte ce que tu as vraiment observé.
--- apres ---
Combien d'années as-tu vues ? Deux, dans les deux cas. Des données quotidiennes aident à mesurer la volatilité, pas le gain moyen.
:::

:::recap refs=P4,K26/1 kp=QUANT-402.C4:incertitude titre="Erreur type et borne basse"
:::

## Comme un quant {#S6}

:::carte ref=K25/1 kp=QUANT-402.C4:annualiser titre="Quand les mois se ressemblent"
La corrélation s'ajoute au risque.
:::

:::carte ref=K27 kp=QUANT-402.C4:baisse titre="Le sommet, ligne par ligne"
Suis `haut` à chaque tour.
:::

:::carte ref=K28/1 kp=QUANT-402.C4:incertitude titre="La formule complète"
Un terme de plus, souvent tout petit.
:::

:::carte ref=K29/1 kp=QUANT-402.C4:incertitude titre="Combien d'années de preuve ?"
Retourne la formule.
:::

:::carte ref=K30 kp=QUANT-402.C4:annualiser titre="Un Sharpe à corriger"
Regarde le bas de la fraction.
:::

:::carte ref=K31 kp=QUANT-402.C4:incertitude titre="La meilleure de cent"
Le chapitre 2 et celui-ci, ensemble.
:::

:::recap refs=K20/2,K16/2 kp=QUANT-402.C4:baisse titre="Deux derniers contrôles"
:::
