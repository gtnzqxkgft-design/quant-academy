## Cent jours à pile ou face {#S1}

:::mission ref=K01 kp=INFO-203.C3:marche retour=S6 titre="Où sera l'action ?"
Un euro de plus, ou un euro de moins, cent fois.
--- apres ---
Additionner des pas au hasard donne une **marche aléatoire**. Elle s'éloigne lentement, comme la racine du temps.
:::

:::predire ref=K02 kp=INFO-203.C3:marche titre="Des pas aux positions"
Quatre pas, un chemin.
--- apres ---
`cumsum` remplace la boucle : elle garde toutes les étapes du chemin.
:::

## Des milliers de marches {#S2}

:::carte ref=K04 kp=INFO-203.C3:marche lire=def-marche titre="D'où l'on part"
Le même geste, avec un prix de départ.
:::

:::predire ref=K06 kp=INFO-203.C3:marche titre="Dans quel sens cumuler ?"
Mille scénarios dans un seul tableau.
--- apres ---
Une ligne, un scénario : garde toujours la même convention, et note-la dans le programme.
:::

:::carte ref=K07 kp=INFO-203.C3:marche titre="L'arrivée de chacun"
Le dernier jour de chaque scénario.
:::

:::piege ref=K27 kp=INFO-203.C3:marche figure=marches confiance=oui titre="La marche qui monte"
Cinq marches, la même pièce.
--- apres ---
Avant de croire à une tendance, compare-la à ce que donnent quelques marches au hasard.
:::

:::recap refs=P1,K03/1,K05/1 kp=INFO-203.C3:marche titre="Des pas"
:::

## Des rendements aux prix {#S3}

:::predire ref=K08 kp=INFO-203.C3:prix titre="Un aller, un retour"
Des rendements logarithmiques, cette fois.
--- apres ---
Ils s'additionnent, comme les pas d'une marche. Un prix simulé est l'exponentielle d'une marche.
:::

:::estompe ref=K10 kp=INFO-203.C3:prix montrer=2 titre="Le chemin d'un prix"
**L'idée** : une marche sur les rendements, puis une exponentielle.
--- etape but="Les rendements" ---
Un par jour, en logarithme.
--- etape but="Le cumul" ---
Le rendement total depuis le départ.
--- etape but="Le prix" ---
Le départ, multiplié par une exponentielle.
:::

:::piege ref=K11 kp=INFO-203.C3:prix confiance=oui titre="Un prix sans exponentielle"
Plus simple à écrire, et la moyenne est bonne.
--- apres ---
Un modèle peut avoir la bonne moyenne et produire des scénarios impossibles. Regarde aussi le plus petit et le plus grand.
:::

:::carte ref=K29 kp=INFO-203.C3:prix lire=def-lognormal titre="Moyenne et milieu"
Deux nombres qui semblent se contredire.
:::

:::recap refs=P2,K28/1,K09/1 kp=INFO-203.C3:prix titre="Aller et retour"
:::

## Le temps et la volatilité {#S4}

:::exemple ref=K12/1 kp=INFO-203.C3:echelle pourquoi_apres=1 titre="De la semaine au mois"
Une volatilité de 2 % par semaine.
--- etape but="La variance" ---
Pour quatre semaines : $4 \times 2^2 = 16$.
--- etape but="L'écart-type" ---
$\sqrt{16} = 4$ %, et pas 8 %.
:::

:::classer ref=K14 kp=INFO-203.C3:echelle titre="Quatre fois plus de temps"
Trois nombres, deux vitesses.
:::

:::carte ref=K15 kp=INFO-203.C3:echelle lire=prop-pas titre="Découper l'année"
La moyenne et la volatilité ne se découpent pas pareil.
:::

:::piege ref=K17 kp=INFO-203.C3:echelle confiance=oui titre="Un hasard bien centré"
Le tirage vaut 0 en moyenne.
--- apres ---
La dispersion gonfle la moyenne de $e^{\sigma^2 \div 2}$. On compense en partant un peu plus bas.
:::

:::recap refs=P3,K13/1,K16/1 kp=INFO-203.C3:echelle titre="Un pas"
:::

## Le chemin et son contrôle {#S5}

:::carte ref=K21 kp=INFO-203.C3:verifier lire=met-controle titre="Une seule fois sous 80"
Le contrat regarde tous les jours.
:::

:::estompe ref=K20 kp=INFO-203.C3:verifier montrer=2 titre="Toucher la barrière"
**L'idée** : une question à chaque jour, puis une réponse par scénario.
--- etape but="Les chemins" ---
Un tableau, une ligne par scénario.
--- etape but="La probabilité" ---
La moyenne des réponses.
--- etape but="La réponse d'un scénario" ---
Est-il passé à `b` ou plus bas, au moins un jour ?
:::

:::piege ref=K22 kp=INFO-203.C3:verifier confiance=oui titre="Une photo par mois"
Beaucoup de scénarios, peu de dates.
--- apres ---
Deux erreurs différentes : le bruit, que les scénarios réduisent, et le pas de temps, que seuls des pas plus courts réduisent.
:::

:::classer ref=K19 kp=INFO-203.C3:verifier titre="Quel contrôle ?"
Trois simulations, trois références.
:::

:::recap refs=P4,K18/1,K23/1 kp=INFO-203.C3:verifier titre="Avant de croire le résultat"
:::

## Comme un quant {#S6}

:::carte ref=K24 kp=INFO-203.C3:verifier titre="Cinq gestes"
De la pièce au prix, contrôle compris.
:::

:::carte ref=K25 kp=INFO-203.C3:verifier titre="Six mille prix"
Le programme, en désordre.
:::

:::carte ref=K30 kp=INFO-203.C3:prix titre="Du hasard aux prix"
Tous les chemins d'un coup.
:::

:::carte ref=K26 kp=INFO-203.C3:echelle titre="L'oubli le plus courant"
La moyenne doit tomber juste.
:::

:::recap refs=K05/2,K16/2,K18/2 kp=INFO-203.C3:echelle titre="Marche, correction, moyenne"
:::
