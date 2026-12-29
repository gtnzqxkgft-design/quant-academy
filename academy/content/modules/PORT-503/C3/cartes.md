## Deux points d'avance {#S1}

:::mission ref=K01 kp=PORT-503.C3:ratio retour=S6 figure=deux titre="Lequel choisir ?"
Même avance moyenne, deux chemins.
--- apres ---
Une avance ne prouve un talent que si elle est régulière. Il faut donc mesurer aussi ses **variations**.
:::

:::predire ref=K02 kp=PORT-503.C3:suivi titre="Janvier, février"
Le gérant n'est pas responsable de l'indice.
--- apres ---
Chaque mois, on regarde la différence : c'est le **rendement actif**.
:::

## S'écarter de l'indice {#S2}

:::estompe ref=K03 kp=PORT-503.C3:suivi montrer=0 titre="Quatre mois"
**L'idée** : l'écart type des différences.
--- etape but="L'avance moyenne" ---
Additionne, puis divise par quatre.
--- etape but="Les distances" ---
Au carré, en moyenne.
--- etape but="La racine" ---
Pour revenir à des points.
:::

:::piege ref=K05 kp=PORT-503.C3:suivi confiance=oui titre="Actif, vraiment ?"
Regarde de combien il s'éloigne.
--- apres ---
Un faible écart de suivi est-il une qualité ? Pour un fonds indiciel, oui. Pour un gérant payé à choisir, non.
:::

:::carte ref=K06 kp=PORT-503.C3:suivi lire=def-suivi titre="L'écart de suivi, en Python"
La distance à l'avance moyenne.
:::

:::piege ref=K08 kp=PORT-503.C3:suivi confiance=oui titre="Immobile, mais loin"
Différence avec quoi ?
--- apres ---
Un fonds calme suit-il bien son indice ? Pas si l'indice, lui, bouge beaucoup.
:::

:::recap refs=P1,K07/1 kp=PORT-503.C3:suivi titre="Écart et avance"
:::

## Le ratio d'information {#S3}

:::predire ref=K09 kp=PORT-503.C3:ratio titre="A ou B ?"
Divise l'avance par le risque pris.
--- apres ---
Ratio d'information = avance ÷ écart de suivi.
:::

:::estompe ref=K10 kp=PORT-503.C3:ratio montrer=0 titre="Un bon gérant"
**L'idée** : un bon ratio n'évite pas les mauvaises années.
--- etape but="L'avance" ---
Fonds moins indice.
--- etape but="Le ratio" ---
Par point d'écart de suivi.
--- etape but="Une année difficile" ---
Un écart type plus bas.
:::

:::piege ref=K12 kp=PORT-503.C3:ratio confiance=oui titre="Combien d'années de preuve ?"
Essaie plusieurs valeurs de T.
--- apres ---
Quelques bonnes années suffisent-elles ? Non : même un très bon gérant met longtemps à le prouver.
:::

:::carte ref=K14 kp=PORT-503.C3:ratio titre="Compter les années"
La boucle tourne tant que la preuve est trop faible.
:::

:::manipuler ref=K13 kp=PORT-503.C3:ratio modele=fonction famille=affine m=0.5 p=0 x=0 x_min=0 x_max=10 x_pas=1 niveau=3 y_min=0 y_max=5.5 nom_x="écart de suivi (%)" nom_y="avance (points)" sans=formule,racines masquer=antecedent titre="Oser s'écarter"
Augmente l'écart, cran par cran.
:::

:::recap refs=P2,K11/1 kp=PORT-503.C3:ratio titre="Deux ratios"
:::

## Un petit talent, souvent {#S4}

:::predire ref=K15 kp=PORT-503.C3:paris titre="Un pari, ou quatre cents"
Pense à un casino.
--- apres ---
Un petit avantage devient presque sûr quand on le répète beaucoup.
:::

:::estompe ref=K16 kp=PORT-503.C3:paris montrer=0 titre="La loi fondamentale"
**L'idée** : le talent, multiplié par une racine.
--- etape but="Cent paris" ---
La racine de 100.
--- etape but="Quatre cents" ---
La racine de 400.
--- etape but="Tripler" ---
Quelle racine vaut 3 ?
:::

:::piege ref=K18 kp=PORT-503.C3:paris confiance=oui titre="Quatre cents fois le pétrole"
Que se passe-t-il si le pétrole chute ?
--- apres ---
Beaucoup de lignes font-elles beaucoup de paris ? Seulement si elles peuvent se tromper séparément.
:::

:::classer ref=K19 kp=PORT-503.C3:paris titre="Trois façons de progresser"
Qualité, nombre ou liberté ?
:::

:::recap refs=P3,K17/1 kp=PORT-503.C3:paris titre="Deux lois fondamentales"
:::

## Un budget de risque {#S5}

:::predire ref=K20 kp=PORT-503.C3:budget titre="Quatre pour cent de liberté"
Retourne la formule du ratio.
--- apres ---
L'écart de suivi est un **budget** : on le dépense pour chercher de l'avance.
:::

:::estompe ref=K21 kp=PORT-503.C3:budget montrer=0 titre="Deux gérants ensemble"
**L'idée** : les avances s'ajoutent, les risques se compensent en partie.
--- etape but="L'avance" ---
Une addition.
--- etape but="Le risque" ---
Une racine de carrés.
--- etape but="Le ratio" ---
Compare avec 0,5.
:::

:::carte ref=K24 kp=PORT-503.C3:budget titre="Réunir des gérants"
Que peut-on additionner ?
:::

:::carte ref=K25 kp=PORT-503.C3:budget titre="Donner un mandat"
Chaque étape a besoin de la précédente.
:::

:::recap refs=P4,K22/1 kp=PORT-503.C3:budget titre="Deux avances attendues"
:::

## Comme en entretien {#S6}

:::carte ref=K26 kp=PORT-503.C3:ratio titre="Un ratio de 2"
Combien d'années derrière ce chiffre ?
:::

:::carte ref=K23 kp=PORT-503.C3:budget titre="6 et 8"
Se trompent-ils toujours ensemble ?
:::

:::exemple ref=K28/1 kp=PORT-503.C3:suivi pourquoi_apres=1 titre="Un cœur et un satellite"
85 % dans l'indice, 15 % dans un fonds dont l'écart de suivi est de 10 %.
--- etape but="Le cœur" ---
Il suit l'indice : aucun écart.
--- etape but="Le satellite" ---
15 % de 10, soit 1,5.
--- etape but="L'ensemble" ---
Un écart de suivi de 1,5 %, pris par une petite partie de l'argent.
:::

:::carte ref=K29 kp=PORT-503.C3:budget titre="Juste pour payer les frais"
Combien de points doit-il rapporter ?
:::

:::carte ref=K30/1 kp=PORT-503.C3:ratio titre="Du mois à l'année"
Le haut et le bas ne grandissent pas pareil.
:::

:::recap refs=K27/1,K27/2 kp=PORT-503.C3:ratio titre="Deux longues attentes"
:::
