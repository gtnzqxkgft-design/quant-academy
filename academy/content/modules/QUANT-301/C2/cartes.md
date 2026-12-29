## De quelle taille, les pas ? {#S1}

:::mission ref=K01 kp=QUANT-301.C2:calibrer retour=S6 titre="20 % par an, et par semaine ?"
Une année agitée, découpée en 52 semaines.
--- apres ---
La volatilité grandit comme la **racine** du temps. Chaque pas doit donc bouger de $\sigma \sqrt{\Delta t}$.
:::

:::predire ref=K02 kp=QUANT-301.C2:calibrer titre="Une hausse, puis une baisse"
Fois 1,25, puis fois 0,8.
--- apres ---
Quand $d = 1/u$, une hausse et une baisse s'annulent. L'arbre reste compact.
:::

## Régler l'arbre {#S2}

:::exemple ref=K03/1 kp=QUANT-301.C2:calibrer pourquoi_apres=2 titre="La taille d'un pas"
Une volatilité de 30 % par an, **neuf** pas par an.
--- etape but="La durée d'un pas" ---
$\Delta t = \frac{1}{9}$ d'année.
--- etape but="Sa racine" ---
$\sqrt{\Delta t} = \frac{1}{3}$.
--- etape but="La taille" ---
$0{,}3 \times \frac{1}{3} = 0{,}1$.
:::

:::estompe ref=K04 kp=QUANT-301.C2:calibrer montrer=0 titre="Du pas au cours"
**L'idée** : une seule taille de pas règle les deux branches.
--- etape but="La taille" ---
Quatre pas par an : $\Delta t = \frac{1}{4}$.
--- etape but="La hausse" ---
On multiplie par $e^{\sigma \sqrt{\Delta t}}$.
--- etape but="Le retour" ---
La baisse multiplie par l'inverse.
:::

:::piege ref=K05 kp=QUANT-301.C2:calibrer confiance=oui titre="Douze fois 2 %"
Un partage qui semble logique.
--- apres ---
Des mouvements au hasard se compensent en partie. On divise par la **racine** du nombre de pas.
:::

:::manipuler ref=K06 kp=QUANT-301.C2:calibrer modele=fonction famille=exponentielle u0=100 taux=0.1052 x=0 x_min=-6 x_max=8 x_pas=1 niveau=150 y_min=0 y_max=240 nom_x="hausses moins baisses" nom_y="cours" unite_y=€ sans=formule masquer=antecedent titre="Seul l'écart compte"
Déplace le nombre de hausses nettes. L'ordre n'a aucune importance.
:::

:::recap refs=P1,K07/1 kp=QUANT-301.C2:calibrer titre="Taille et position"
:::

## La probabilité dans cet arbre {#S3}

:::predire ref=K08 kp=QUANT-301.C2:proba titre="Des pas de plus en plus courts"
Un mois, un jour, une heure.
--- apres ---
Sur un pas minuscule, $q$ est tout près de **0,5**. Le petit écart qui reste porte le taux.
:::

:::carte ref=K09/1 kp=QUANT-301.C2:proba lire=def-crr titre="Calculer q"
La même formule qu'au chapitre 1.
:::

:::classer ref=K10 kp=QUANT-301.C2:proba titre="Trois réglages"
Chacun agit à un endroit différent.
:::

:::piege ref=K11 kp=QUANT-301.C2:proba confiance=oui titre="Où mettre les 12 % ?"
Une prévision, et un arbre à régler.
--- apres ---
Le rendement attendu n'entre **ni** dans les branches, **ni** dans $q$.
:::

:::recap refs=P2,K13/1 kp=QUANT-301.C2:proba titre="q et volatilité"
:::

## Valoriser à plusieurs pas {#S4}

:::predire ref=K14 kp=QUANT-301.C2:valoriser titre="Un arbre aux nombres ronds"
Il double, ou il est divisé par deux.
--- apres ---
Ici, chaque nœud vaut $0{,}4 \times$ (haut + bas). On garde cet arbre pour toute la section.
:::

:::estompe ref=K15 kp=QUANT-301.C2:valoriser montrer=0 figure=put titre="Un put européen"
**L'idée** : les gains à la fin, puis on remonte.
--- etape but="Après une hausse" ---
Suites : 0 € et 10 €.
--- etape but="Après une baisse" ---
Suites : 10 € et 40 €.
--- etape but="Aujourd'hui" ---
Suites : les deux réponses précédentes.
:::

:::piege ref=K18 kp=QUANT-301.C2:valoriser confiance=oui titre="Une action deux fois plus agitée"
Et un droit de vendre.
--- apres ---
Un dérivé qui ne peut pas faire perdre plus que son prix **gagne** à voir les branches s'écarter.
:::

:::carte ref=K16/1 kp=QUANT-301.C2:valoriser titre="Combien de chemins ?"
Toutes les routes vers un même cours.
:::

:::recap refs=P3,K19/1 kp=QUANT-301.C2:valoriser titre="Un nœud, vite"
:::

## Attendre ou exercer {#S5}

:::predire ref=K20 kp=QUANT-301.C2:americaine figure=put titre="Le même put, mais américain"
Tu peux maintenant l'utiliser avant la fin.
--- apres ---
À chaque nœud, l'option américaine vaut le **plus grand** des deux : exercer ou attendre.
:::

:::carte ref=K21 kp=QUANT-301.C2:americaine lire=prop-americaine titre="Le prix de cette liberté"
On repart avec 30 € à la place de 20 €.
:::

:::piege ref=K22 kp=QUANT-301.C2:americaine confiance=oui titre="Prendre le gain tout de suite ?"
Un call très gagnant, aucun dividende.
--- apres ---
Sans dividende, un call américain ne s'exerce pas plus tôt. Un put, parfois.
:::

:::recap refs=P4,K23/1 kp=QUANT-301.C2:americaine titre="Choisir, nœud par nœud"
:::

## Comme un quant {#S6}

:::carte ref=K12 kp=QUANT-301.C2:proba titre="Une probabilité de 1,8"
Quelque chose ne va pas dans l'arbre.
:::

:::carte ref=K25 kp=QUANT-301.C2:valoriser titre="Des prix qui sautillent"
Un pas de plus, et le résultat change.
:::

:::carte ref=K26/1 kp=QUANT-301.C2:valoriser titre="Plus de pas, moins d'erreur"
Mais de combien ?
:::

:::carte ref=K28/1 kp=QUANT-301.C2:valoriser titre="La copie, au premier nœud"
Le prix ne suffit pas : il faut se couvrir.
:::

:::recap refs=K29,K30 kp=QUANT-301.C2:valoriser titre="Avant de continuer"
:::
