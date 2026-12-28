## Une marge à choisir {#S1}

:::mission ref=K01 kp=FIN-206.C1:annee-ecartee retour=S5 titre="Quelle marge pour demain ?"
Tu prépares les prévisions d'Orvaline, qui fabrique des batteries pour satellites. Première case à remplir : la marge. Tu as cinq ans de comptes, et une année bizarre.
--- apres ---
**20 %**, sans l'année de l'inondation. Le nombre compte moins que la phrase écrite à côté : ce que tu as écarté, et pourquoi. C'est elle qu'on te demandera de défendre.
:::

:::predire ref=K02 kp=FIN-206.C1:annee-ecartee confiance=oui titre="Un trou dans la série"
Avant de calculer quoi que ce soit, regarde la suite des marges.
--- apres ---
Un chiffre bizarre est une question, pas encore une donnée. La réponse se trouve dans le rapport annuel.
:::

:::piege ref=K03 kp=FIN-206.C1:ratios confiance=oui titre="Plus grosse, ou meilleure ?"
--- apres ---
Les euros mélangent la taille et la rentabilité. Il faut les séparer.
:::

:::carte ref=K05/1 kp=FIN-206.C1:ratios lire=def-ratio titre="Ramener aux ventes"
On divise chaque ligne par les **ventes** de la même année. La taille disparaît, et l'on peut comparer cinq ans d'un seul coup d'œil.
:::

:::estompe ref=K04 kp=FIN-206.C1:ratios montrer=1 parties=b titre="Et les salaires ?"
Première année : ventes 250, salaires 75. Année de l'inondation : ventes 270, salaires 94,5.
--- etape but="Enlever la taille" ---
On divise par les ventes : $\frac{75}{250} = 30$ %.
--- etape but="Refaire pour l'autre année" ---
Même calcul, autres nombres.
:::

:::recap refs=P1 kp=FIN-206.C1:ratios titre="Sans regarder"
:::

## Ce qui fait bouger chaque ligne {#S2}

:::predire ref=K08 kp=FIN-206.C1:ratios confiance=oui titre="Le BFR a grossi de dix millions"
Un associé s'inquiète : « Les clients paient de plus en plus tard ! » A-t-il raison ?
--- apres ---
Un BFR en euros monte avec les ventes. Pour juger les délais, on le traduit en jours.
:::

:::carte ref=K06/1 kp=FIN-206.C1:ratios lire=def-jours titre="Un BFR en jours"
$$\text{jours} = \frac{\text{BFR}}{\text{ventes}} \times 360$$
Cela répond à : combien de jours de ventes l'entreprise doit-elle avancer ?
:::

:::classer ref=K07 kp=FIN-206.C1:ratios titre="Qui tire quelle ligne ?"
Pour prévoir une ligne, cherche ce qui la fait bouger : les ventes, un plan, ou un contrat.
--- apres ---
C'est pour cela qu'on ne prolonge pas chaque ligne à la règle : elles n'obéissent pas à la même chose.
:::

:::pont ref=K19/1 kp=FIN-206.C1:poids domaine=physique titre="Le bouton le plus sensible"
Sur un instrument, un petit tour de bouton peut tout dérégler, ou ne rien changer. Une hypothèse, c'est pareil : on mesure d'abord ce que pèse **un point**.
:::

:::carte ref=K20 kp=FIN-206.C1:poids titre="À toi : où chercher d'abord ?"
Trois erreurs possibles. Traduis chacune en millions d'euros avant de répondre.
:::

:::recap refs=K05/2,K06/2 kp=FIN-206.C1:ratios titre="Sans regarder"
:::

## Le droit d'écarter une année {#S3}

:::predire ref=K10 kp=FIN-206.C1:annee-ecartee confiance=oui titre="Trois excuses, une seule bonne"
Tout le monde aimerait effacer ses mauvaises années.
--- apres ---
Trois conditions : un **fait daté**, **étranger au métier**, et **écrit** à côté du calcul.
:::

:::estompe ref=K09 kp=FIN-206.C1:annee-ecartee montrer=1 parties=b titre="Avec elle, puis sans elle"
Le BFR en jours, sur cinq ans : 56, 53, 70, 53, 54.
--- etape but="La moyenne des cinq" ---
$\frac{56 + 53 + 70 + 53 + 54}{5} = 57{,}2$ jours.
--- etape but="Sans l'inondation" ---
Retire 70, puis regarde combien d'années il reste.
:::

:::carte ref=K31 kp=FIN-206.C1:poids lire=def-ecartee figure=marges titre="Ce que ta décision déplace"
On calcule toujours les **deux** moyennes. Leur écart dit combien ta décision pèse.
:::

:::piege ref=K11 kp=FIN-206.C1:annee-ecartee confiance=oui titre="L'année d'après ment aussi"
--- apres ---
Une année abîmée fausse deux croissances : la sienne, et celle de l'année suivante.
:::

:::exemple ref=K12 kp=FIN-206.C1:croissance figure=enjamber pourquoi_apres=1 titre="Enjamber l'année abîmée"
Ventes : 300, puis 270 (inondation), puis 340.
--- etape but="Oublier le milieu" ---
On relie directement 300 à 340. Il s'écoule **deux** ans.
--- etape but="Trouver le multiplicateur total" ---
On divise l'arrivée par le départ.
--- etape but="Le ramener à un an" ---
Deux ans, donc deux multiplications identiques : on prend la racine carrée.
:::

:::carte ref=K13/1 kp=FIN-206.C1:croissance lire=def-croissance titre="La croissance moyenne"
$$g = \left(\frac{\text{arrivée}}{\text{départ}}\right)^{1/n} - 1$$
où $n$ compte les **années écoulées**, pas les colonnes du tableau.
:::

:::recap refs=P2,P3 kp=FIN-206.C1:croissance titre="Sans regarder"
:::

## D'où vient la croissance ? {#S4}

:::manipuler ref=K16 kp=FIN-206.C1:croissance modele=fonction famille=exponentielle u0=400 taux=0.25 x=1 x_min=0 x_max=10 x_pas=1 niveau=2000 nom_x="années" nom_y="ventes" unite_x=ans unite_y=M€ sans=formule masquer=antecedent titre="25 % par an, pour toujours ?"
Avance année par année, jusqu'à dépasser le marché entier.
:::

:::carte ref=K30 kp=FIN-206.C1:croissance titre="Pourquoi le rythme retombe"
Orvaline prévoit 25 %, puis 20 %, puis 10 %.
:::

:::piege ref=K14 kp=FIN-206.C1:croissance confiance=oui titre="Le passé, ou les contrats ?"
--- apres ---
Le passé te servira de contrôle : si le carnet annonce le double du rythme habituel, demande si l'usine peut suivre.
:::

:::classer ref=K15 kp=FIN-206.C1:croissance titre="Que vaut cette source ?"
Pour chacune, demande-toi : qui s'engage, et que perd-il s'il se trompe ?
--- apres ---
Une source faible n'est pas interdite. On écrit seulement qu'elle est faible.
:::

:::carte ref=K17 kp=FIN-206.C1:hypothese-ecrite lire=def-hypothese-ecrite figure=fiche titre="Valeur, source, raison"
Une hypothèse sans sa source est une opinion. Quatre lignes suffisent pour qu'un inconnu puisse la vérifier.
:::

:::carte ref=K18 kp=FIN-206.C1:hypothese-ecrite titre="À toi : dans quel ordre ?"
Le choix arrive presque à la fin.
:::

:::recap refs=K13/2,K19/2 kp=FIN-206.C1:croissance titre="Sans regarder"
:::

## Le classeur d'Orvaline {#S5}

:::fichier nom=orvaline-historique.xlsx ref=K21 kp=FIN-206.C1:ratios titre="À toi : cinq ans, quatre hypothèses" corrige=orvaline-historique-corrige.xlsx
Sur ordinateur, environ 30 minutes. Remplis la feuille Ratios avec des formules, puis la feuille Hypothèses : valeur, source, raison. La feuille Contrôles te répond « juste » ou « à revoir ».
--- apres ---
Garde ce classeur : les chapitres suivants construisent le modèle à partir de ces hypothèses.
:::

:::carte ref=K28 kp=FIN-206.C1:annee-ecartee titre="Et si on pondérait ?"
Un collègue propose une autre moyenne pour régler le problème.
:::

:::carte ref=K22 kp=FIN-206.C1:hypothese-ecrite titre="La phrase à envoyer"
Le modèle part ce soir chez la directrice financière.
:::

:::recap refs=P4,K13/3 kp=FIN-206.C1:poids titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K23 kp=FIN-206.C1:croissance titre="Relis ce candidat"
Il parle vite et bien. Une de ses phrases est fausse.
:::

:::carte ref=K25 kp=FIN-206.C1:croissance titre="Une croissance achetée"
« Les ventes montent de 30 %. » Bonne nouvelle ?
:::

:::carte ref=K24 kp=FIN-206.C1:ratios lire=def-douze titre="Les douze derniers mois"
On est fin mars : le dernier exercice publié a déjà trois mois. On fait **glisser la fenêtre** : on ajoute le trimestre nouveau, on retire l'ancien.
:::

:::carte ref=K26 kp=FIN-206.C1:croissance titre="Volume et prix"
Deux hausses à la fois. Ne les additionne pas trop vite.
:::

:::carte ref=K27 kp=FIN-206.C1:annee-ecartee titre="La dernière année est la meilleure"
Le recruteur attend ta première phrase.
:::

:::carte ref=K29 kp=FIN-206.C1:croissance titre="La crosse de hockey"
Plate, plate, plate, puis très raide.
:::

:::travail duree=25 titre="Une vraie société, cinq ans"
Choisis une société cotée qui te plaît. Dans ses rapports annuels, relève cinq ans de ventes et d'EBITDA. Calcule les marges, repère l'année la plus étrange et trouve sa cause dans le texte. Écris une hypothèse de marge en quatre lignes.
--- grille ---
- Chaque chiffre porte l'année et la page du rapport.
- L'année étrange a une cause écrite par la société, pas devinée.
- L'hypothèse donne une valeur, une source, une raison et le poids d'un point.
--- apres ---
Beaucoup de sociétés publient un EBITDA « ajusté » : regarde ce qu'elles ont retiré, et si cela revient chaque année.
:::

:::recap refs=K05/3,K06/3 kp=FIN-206.C1:ratios titre="Sans regarder"
:::
