## Facteurs de conversion {#S1}

:::mission ref=K01 kp=PHYS-101.C3:deviner-loi retour=S6 titre="Un pendule quatre fois plus long"
Une horloge à balancier se règle en changeant la longueur de son pendule. Estime, et indique ta confiance : à la fin du chapitre, tu trouveras la réponse à partir des seules unités, sans aucune équation de mouvement.
--- apres ---
L'analyse dimensionnelle a donné $\tau = k\sqrt{\dfrac{\ell}{g}}$ : la période est proportionnelle à la racine carrée de la longueur. Un pendule quatre fois plus long bat donc $\sqrt{4} = 2$ fois plus lentement. La masse de la bille n'y change rien, et le calcul complet donne $k = 2\pi$.
:::

:::predire ref=K02 kp=PHYS-101.C3:facteur-conversion confiance=oui titre="Des km/h aux m/s"
Sur les panneaux, les vitesses sont en kilomètres par heure ; en physique, en mètres par seconde. Prédis la conversion.
--- apres ---
$90$ km en une heure, c'est $90\,000$ m en $3\,600$ s, soit $\dfrac{90\,000}{3\,600} = 25$ m chaque seconde. Le nombre diminue : une seconde est bien plus courte qu'une heure, et on y parcourt peu de mètres.
:::

:::carte kp=PHYS-101.C3:facteur-conversion lire=def-facteur-conversion figure=chaine-conversion titre="Multiplier par 1"
$\dfrac{1\,000 \text{ m}}{1 \text{ km}}$ vaut $1$ : en haut et en bas, c'est la même longueur. Multiplier une vitesse par ce facteur ne la change pas ; seuls le nombre et l'unité changent. On place chaque facteur pour que l'unité à faire disparaître se simplifie, comme une lettre dans une fraction.
:::

:::exemple kp=PHYS-101.C3:facteur-conversion ref=K03 pourquoi_apres=2 titre="72 km/h en m/s, résolu"
Une voiture roule à $72$ km/h. Quelle est sa vitesse en m/s ?
--- etape but="Écrire la vitesse comme un quotient" ---
$72 \text{ km/h} = \dfrac{72 \text{ km}}{1 \text{ h}}$.
--- etape but="Multiplier par deux facteurs égaux à 1" ---
$\dfrac{72 \, \cancel{\text{km}}}{1 \, \cancel{\text{h}}} \times \dfrac{1\,000 \text{ m}}{1 \, \cancel{\text{km}}} \times \dfrac{1 \, \cancel{\text{h}}}{3\,600 \text{ s}}$ : les kilomètres et les heures se simplifient.
--- etape but="Calculer" ---
$\dfrac{72 \times 1\,000}{3\,600} = 20$ m/s.
:::

:::estompe ref=K04 kp=PHYS-101.C3:facteur-conversion montrer=2 parties=b titre="À toi, avec de l'aide"
Même méthode pour $108$ km/h. Les deux facteurs sont posés ; termine.
--- etape but="Convertir les kilomètres" ---
$\dfrac{108 \text{ km}}{1 \text{ h}} \times \dfrac{1\,000 \text{ m}}{1 \text{ km}} = 108\,000$ m/h.
--- etape but="Convertir les heures" ---
$108\,000 \, \dfrac{\text{m}}{\text{h}} \times \dfrac{1 \text{ h}}{3\,600 \text{ s}}$.
--- etape but="Calculer" ---
$\dfrac{108\,000}{3\,600} = 30$ m/s.
:::

:::carte ref=K05 kp=PHYS-101.C3:facteur-conversion titre="À toi, sans aide"
Sans aide : écris les deux facteurs, barre les unités, puis calcule.
:::

:::carte kp=PHYS-101.C3:facteur-conversion titre="Le facteur 3,6"
Les deux facteurs ensemble valent $\dfrac{1\,000}{3\,600} = \dfrac{1}{3{,}6}$. Retiens : $1$ m/s $= 3{,}6$ km/h. Des km/h aux m/s, on divise par $3{,}6$ ; des m/s aux km/h, on multiplie. Contrôle : le nombre de km/h est toujours le plus grand des deux.
:::

:::piege ref=K06 kp=PHYS-101.C3:facteur-conversion confiance=oui titre="Dans l'autre sens"
--- apres ---
En une heure, il y a $3\,600$ s : on parcourt $20 \times 3\,600 = 72\,000$ m, soit $72$ km. Donc $20$ m/s $= 72$ km/h, c'est-à-dire $20 \times 3{,}6$. Diviser par $3{,}6$ donnerait un nombre de km/h plus petit que le nombre de m/s, ce qui est impossible.
:::

:::pont ref=K07 kp=PHYS-101.C3:facteur-conversion domaine=physique titre="La Station spatiale en km/h"
La Station spatiale internationale tourne autour de la Terre, à quelques centaines de kilomètres d'altitude. Sa vitesse se donne en kilomètres par seconde.
--- apres ---
$7{,}7 \times 3\,600 = 27\,720$ km/h. Avec $7{,}6$ km/s, on trouve $27\,360$ km/h ; la fiche de l'ESA arrondit à environ $27\,500$ km/h. Attention : le facteur $3{,}6$ ne vaut que pour des mètres par seconde.
:::

:::memo ref=K08 kp=PHYS-101.C3:facteur-conversion titre="À retenir : le sens du facteur"
:::

:::recap refs=K05,P1 titre="Sans regarder"
:::

## Chaînes de conversions {#S2}

:::predire ref=K09 kp=PHYS-101.C3:chaine-conversions confiance=oui titre="L'année-lumière en kilomètres"
Au chapitre précédent, tu as calculé l'année-lumière en mètres. Prédis sa valeur en kilomètres.
--- apres ---
C'est près de dix mille milliards de kilomètres. Avant tout calcul, demande-toi si le nombre doit grandir ou diminuer : un kilomètre est mille fois plus long qu'un mètre, il en faut donc mille fois moins.
:::

:::carte kp=PHYS-101.C3:chaine-conversions titre="Une chaîne de facteurs"
Pour passer par plusieurs unités, on enchaîne les facteurs : chacun vaut $1$ et chacun fait disparaître une unité. Des jours aux secondes : $\dfrac{24 \text{ h}}{1 \text{ j}} \times \dfrac{60 \text{ min}}{1 \text{ h}} \times \dfrac{60 \text{ s}}{1 \text{ min}}$, soit $86\,400$ s par jour. On écrit les unités à chaque étape et on ne calcule qu'à la fin.
:::

:::exemple kp=PHYS-101.C3:chaine-conversions ref=K10 pourquoi_apres=2 titre="L'heure-lumière, résolu"
Quelle distance la lumière parcourt-elle en une heure, en kilomètres ?
--- etape but="Poser la chaîne" ---
$d = 299\,792\,458 \, \dfrac{\text{m}}{\text{s}} \times \dfrac{3\,600 \text{ s}}{1 \text{ h}} \times 1 \text{ h} \times \dfrac{1 \text{ km}}{1\,000 \text{ m}}$.
--- etape but="Simplifier les unités" ---
Les secondes, les heures et les mètres se simplifient : il reste des kilomètres.
--- etape but="Calculer" ---
$299\,792\,458 \times 3{,}6 \approx 1{,}079 \times 10^{9}$ km : environ un milliard de kilomètres en une heure.
:::

:::estompe ref=K11 kp=PHYS-101.C3:chaine-conversions montrer=2 parties=b titre="À toi, avec de l'aide"
Même méthode pour un jour. Le produit est posé ; termine.
--- etape but="Compter les secondes d'un jour" ---
$24 \times 3\,600 = 86\,400$ s.
--- etape but="Poser le produit" ---
$d = 299\,792{,}458 \, \dfrac{\text{km}}{\text{s}} \times 86\,400 \text{ s}$.
--- etape but="Calculer" ---
$d \approx 2{,}590 \times 10^{10}$ km, environ $25{,}9$ milliards de kilomètres.
:::

:::carte ref=K12 kp=PHYS-101.C3:chaine-conversions titre="À toi, sans aide"
Sans aide : convertis d'abord la durée en secondes, puis multiplie.
:::

:::carte kp=PHYS-101.C3:chaine-conversions lire=prop-facteur-puissance titre="Une unité au cube"
$1$ m $= 100$ cm, donc $1 \text{ m}^3 = (100 \text{ cm})^3 = 10^{6} \text{ cm}^3$ : un mètre cube contient un million de petits cubes d'un centimètre. Pour une unité au carré ou au cube, le facteur s'élève à la même puissance.
:::

:::piege ref=K13 kp=PHYS-101.C3:chaine-conversions confiance=oui titre="Une masse volumique"
--- apres ---
Deux unités à convertir : les grammes, $\dfrac{1 \text{ kg}}{1\,000 \text{ g}}$, et les centimètres cubes, $\dfrac{10^{6} \text{ cm}^3}{1 \text{ m}^3}$. Résultat : $\dfrac{10^{6}}{10^{3}} = 1\,000$ kg/m³. Avec le facteur $100$ au lieu de $10^{6}$, on trouverait $0{,}1$ : dix mille fois trop peu.
:::

:::python kp=PHYS-101.C3:chaine-conversions titre="Des unités dans les noms"
```python
vitesse_km_h = 90
M_PAR_KM = 1000
S_PAR_H = 3600
vitesse_m_s = vitesse_km_h * M_PAR_KM / S_PAR_H
print(vitesse_m_s)
```
```sortie
25.0
```
--- apres ---
$90 \times 1\,000 / 3\,600 = 25$. Python affiche `25.0` parce que la division `/` donne toujours un nombre à virgule. Les noms portent les unités : `vitesse_m_s` dit au lecteur dans quelle unité est le nombre, et `M_PAR_KM` dit ce que vaut le facteur.
:::

:::pont ref=K14 kp=PHYS-101.C3:chaine-conversions domaine=info titre="Les unités dans le code"
Dans un programme, un nombre n'a pas d'unité : seul le nom de la variable peut la porter. Au premier chapitre, la sonde Mars Climate Orbiter a été perdue parce qu'un logiciel lisait des livres-force secondes comme des newtons-secondes.
--- apres ---
`vitesse_km_h / 3.6` vaut `25.0`. Multiplier par `3.6` ferait l'erreur inverse, et le nom `vitesse_m_s` mentirait sur le contenu de la variable. Un nom qui porte l'unité aide à repérer ce genre d'erreur à la relecture.
:::

:::pont ref=K15 kp=PHYS-101.C3:chaine-conversions domaine=finance titre="Un rendement par séance, converti par an"
Un rendement est un taux par unité de temps : il se convertit comme une vitesse. Les données viennent des cours de clôture ajustés du fonds indiciel SPY en 2025.
--- apres ---
$0{,}0727 \times 250 \approx 18{,}2$ % ; la somme exacte des $250$ rendements vaut $18{,}17$ %. Pourtant, le cours a progressé de $17{,}72$ % sur l'année : chaque rendement s'applique à un capital qui a déjà changé, les rendements se composent. Ces chiffres décrivent 2025 ; ils ne disent rien des rendements futurs.
:::

:::memo ref=K16 kp=PHYS-101.C3:chaine-conversions titre="À retenir : le cube"
:::

:::recap refs=K12,P2 titre="Sans regarder"
:::

## Unités de l'astronomie {#S3}

:::predire ref=K17 kp=PHYS-101.C3:unites-astronomie confiance=oui titre="Trois unités pour l'espace"
Le kilomètre est trop petit pour l'espace. Les astronomes utilisent l'unité astronomique, l'année-lumière et le parsec. Prédis leur ordre.
--- apres ---
À chaque unité son domaine : l'unité astronomique pour les planètes, l'année-lumière et le parsec pour les étoiles. En unités astronomiques, même l'étoile la plus proche serait à plus de $268\,000$ ua.
:::

:::carte kp=PHYS-101.C3:unites-astronomie lire=def-unites-astronomie titre="Trois définitions exactes"
L'unité astronomique vaut exactement $149\,597\,870\,700$ m. L'année-lumière est la distance parcourue par la lumière en une année julienne de $365{,}25$ jours. Le parsec est la distance d'où une unité astronomique est vue sous un angle d'une seconde d'arc : $\dfrac{648\,000}{\pi}$ ua exactement.
:::

:::carte kp=PHYS-101.C3:unites-astronomie lire=prop-conversions-astro titre="Les conversions à connaître"
$1$ al $\approx 63\,241$ ua, et $1$ pc $\approx 206\,265$ ua $\approx 3{,}26$ al. Le parsec est seulement présenté ici : le facteur $\dfrac{648\,000}{\pi}$ vient des angles en radians, et tu le retrouveras dans le module de lumière et d'astronomie d'observation, avec la parallaxe des étoiles.
:::

:::exemple kp=PHYS-101.C3:unites-astronomie ref=K18 pourquoi_apres=2 titre="Du parsec à l'année-lumière, résolu"
Combien d'années-lumière y a-t-il dans un parsec ?
--- etape but="Écrire le parsec en ua" ---
$1$ pc $= \dfrac{648\,000}{\pi}$ ua $\approx 206\,265$ ua.
--- etape but="Choisir le facteur" ---
$1$ al $\approx 63\,241$ ua, et les ua doivent disparaître : on multiplie par $\dfrac{1 \text{ al}}{63\,241 \text{ ua}}$.
--- etape but="Calculer" ---
$206\,265 \times \dfrac{1}{63\,241} \approx 3{,}26$ : $1$ pc $\approx 3{,}26$ al.
:::

:::estompe ref=K19 kp=PHYS-101.C3:unites-astronomie montrer=1 parties=b titre="À toi, avec de l'aide"
Même méthode pour la lumière qui va de la Terre à la Lune. La vitesse est convertie ; termine.
--- etape but="Convertir la vitesse de la lumière" ---
$299\,792\,458 \, \dfrac{\text{m}}{\text{s}} \times \dfrac{1 \text{ km}}{1\,000 \text{ m}} = 299\,792{,}458$ km/s.
--- etape but="Diviser la distance par la vitesse" ---
$t = \dfrac{384\,400 \text{ km}}{299\,792{,}458 \text{ km/s}} \approx 1{,}28$ s.
:::

:::carte ref=K20 kp=PHYS-101.C3:unites-astronomie titre="À toi, sans aide"
Sans aide : des ua aux secondes, puis des secondes aux minutes.
:::

:::piege ref=K21 kp=PHYS-101.C3:unites-astronomie confiance=oui titre="Une distance, pas une durée"
--- apres ---
L'année-lumière est une longueur : $9{,}461 \times 10^{12}$ km. « À $10$ années-lumière » veut dire que la lumière de l'étoile a voyagé $10$ ans pour nous parvenir. Une sonde, bien plus lente que la lumière, mettrait bien plus longtemps pour y aller.
:::

:::memo ref=K22 kp=PHYS-101.C3:unites-astronomie titre="À retenir : le parsec"
:::

:::recap refs=K20,P3 titre="Sans regarder"
:::

## Dimensions et homogénéité {#S4}

:::predire ref=K23 kp=PHYS-101.C3:dimensions confiance=oui titre="Des mètres et des secondes"
Prédis le résultat de cette somme.
--- apres ---
Des mètres et des kilomètres s'ajoutent, après conversion : ce sont toujours des longueurs. Des mètres et des secondes, jamais. Cette nature, commune à toutes les unités de longueur, s'appelle la dimension.
:::

:::carte kp=PHYS-101.C3:dimensions lire=def-dimension titre="Longueur, masse, temps"
En mécanique, toute grandeur est faite de trois dimensions de base : la longueur $\mathrm{L}$, la masse $\mathrm{M}$ et le temps $\mathrm{T}$. Une vitesse a la dimension $\mathrm{L}\,\mathrm{T}^{-1}$, qu'on la mesure en m/s ou en km/h. Un nombre pur, comme $2$ ou $\pi$, est sans dimension.
:::

:::exemple kp=PHYS-101.C3:dimensions ref=K24 pourquoi_apres=2 titre="La dimension d'une force, résolu"
Une force vaut une masse multipliée par une accélération : $F = m\,a$. Quelle est sa dimension ?
--- etape but="Dimension de la masse" ---
$\operatorname{dim}(m) = \mathrm{M}$.
--- etape but="Dimension de l'accélération" ---
Une accélération est une vitesse divisée par une durée : $\dfrac{\mathrm{L}\,\mathrm{T}^{-1}}{\mathrm{T}} = \mathrm{L}\,\mathrm{T}^{-2}$.
--- etape but="Multiplier" ---
$\operatorname{dim}(F) = \mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}$.
:::

:::estompe ref=K25 kp=PHYS-101.C3:dimensions montrer=1 titre="À toi, avec de l'aide"
La dimension de l'énergie cinétique, en trois étapes. La première est faite ; termine.
--- etape but="Le facteur un demi" ---
$\dfrac{1}{2}$ est un nombre pur, sans dimension : il disparaît.
--- etape but="Dimension de la vitesse au carré" ---
$(\mathrm{L}\,\mathrm{T}^{-1})^2 = \mathrm{L}^{2}\,\mathrm{T}^{-2}$.
--- etape but="Multiplier par la masse" ---
$\operatorname{dim}(E) = \mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-2}$.
:::

:::carte ref=K26 kp=PHYS-101.C3:dimensions titre="À toi, sans aide"
Sans aide : écris la dimension de chaque facteur, puis additionne les exposants de chaque dimension.
:::

:::carte kp=PHYS-101.C3:dimensions lire=prop-homogeneite titre="Une loi physique est homogène"
Une égalité est homogène quand ses deux membres ont la même dimension. Une loi physique l'est toujours : sinon, changer de mètres en kilomètres changerait un membre et pas l'autre. Une formule non homogène est donc fausse.
:::

:::serie ref=K27 kp=PHYS-101.C3:dimensions sinon=rappel-homogeneite titre="Trois formules à contrôler"
Un test rapide : compare les dimensions des deux membres.
:::

:::carte id=rappel-homogeneite kp=PHYS-101.C3:dimensions titre="Rappel : contrôler une formule"
Calcule la dimension de chaque membre avec $\operatorname{dim}(v) = \mathrm{L}\,\mathrm{T}^{-1}$ et $\operatorname{dim}(g) = \mathrm{L}\,\mathrm{T}^{-2}$, puis compare. Les nombres purs ne comptent pas. Exemple : $\operatorname{dim}(v\,t) = \mathrm{L}\,\mathrm{T}^{-1} \times \mathrm{T} = \mathrm{L}$, une longueur.
:::

:::piege ref=K28 kp=PHYS-101.C3:dimensions confiance=oui titre="Homogène ne veut pas dire juste"
--- apres ---
$\operatorname{dim}(2\,g\,t^2) = \mathrm{L}\,\mathrm{T}^{-2} \times \mathrm{T}^{2} = \mathrm{L}$ : la formule est homogène. Mais la loi de la chute sans frottement est $d = \dfrac{1}{2}\,g\,t^2$ : la proposition est quatre fois trop grande, et l'analyse des dimensions ne voit pas les nombres purs.
:::

:::pont ref=K29 kp=PHYS-101.C3:dimensions domaine=ia titre="Des données sans dimension"
Un modèle d'apprentissage automatique reçoit des tailles en mètres, des masses en kilogrammes, des prix en euros. Pour les comparer, on les rend souvent sans dimension.
--- apres ---
$x - m$ et $s$ ont la même unité : leur quotient n'en a pas. Si l'on passe des mètres aux centimètres, $x$, $m$ et $s$ sont tous multipliés par $100$, et $z$ ne change pas. Le modèle ne dépend plus du choix des unités.
:::

:::memo ref=K30 kp=PHYS-101.C3:dimensions titre="À retenir : la force"
:::

:::recap refs=K26,P4 titre="Sans regarder"
:::

## Deviner une loi par l'analyse dimensionnelle {#S5}

:::predire ref=K31 kp=PHYS-101.C3:deviner-loi confiance=oui titre="Plomb ou bois ?"
Prédis l'effet de la masse sur la période d'un pendule.
--- apres ---
Les deux pendules battent ensemble. Pas besoin de laboratoire pour le prévoir : les dimensions de la masse, de la longueur et de la pesanteur suffisent. C'est l'objet de cette section.
:::

:::carte kp=PHYS-101.C3:deviner-loi titre="Deviner avec les dimensions"
Liste les grandeurs dont le résultat peut dépendre. Écris le résultat comme $k \times$ un produit de puissances de ces grandeurs, avec $k$ sans dimension. Égale les exposants de $\mathrm{M}$, $\mathrm{L}$ et $\mathrm{T}$ des deux membres : un petit système donne les puissances.
:::

:::exemple kp=PHYS-101.C3:deviner-loi ref=K32 pourquoi_apres=3 figure=pendule titre="La période du pendule, résolu"
Un pendule simple : une masse $m$, un fil de longueur $\ell$, la pesanteur $g$. Sa période $\tau$, en secondes, dépend de quoi ?
--- etape but="Écrire la forme" ---
$\tau = k\,m^{a}\,\ell^{b}\,g^{c}$, avec $k$ sans dimension.
--- etape but="Écrire les dimensions" ---
$\mathrm{T} = \mathrm{M}^{a}\,\mathrm{L}^{b}\,(\mathrm{L}\,\mathrm{T}^{-2})^{c} = \mathrm{M}^{a}\,\mathrm{L}^{b + c}\,\mathrm{T}^{-2c}$.
--- etape but="Égaler les exposants" ---
Pour $\mathrm{M}$ : $a = 0$. Pour $\mathrm{T}$ : $-2c = 1$. Pour $\mathrm{L}$ : $b + c = 0$.
--- etape but="Résoudre" ---
$c = -\dfrac{1}{2}$ et $b = \dfrac{1}{2}$, donc $\tau = k\sqrt{\dfrac{\ell}{g}}$.
:::

:::estompe ref=K33 kp=PHYS-101.C3:deviner-loi montrer=3 titre="À toi, avec de l'aide"
La vitesse d'un objet en chute, par la méthode du pendule. Les équations sont posées ; résous-les.
--- etape but="Écrire les dimensions" ---
$\mathrm{L}\,\mathrm{T}^{-1} = \mathrm{M}^{a}\,\mathrm{L}^{b}\,(\mathrm{L}\,\mathrm{T}^{-2})^{c}$.
--- etape but="Développer" ---
$\mathrm{L}\,\mathrm{T}^{-1} = \mathrm{M}^{a}\,\mathrm{L}^{b + c}\,\mathrm{T}^{-2c}$.
--- etape but="Égaler les exposants" ---
Pour $\mathrm{M}$ : $a = 0$. Pour $\mathrm{T}$ : $-2c = -1$. Pour $\mathrm{L}$ : $b + c = 1$.
--- etape but="Résoudre" ---
$c = 0{,}5$ et $b = 0{,}5$, donc $v = k\sqrt{g\,h}$.
:::

:::carte ref=K34 kp=PHYS-101.C3:deviner-loi titre="À toi, sans aide"
Sans aide : regarde où se trouve $\ell$ dans la loi, et ce qui l'entoure.
:::

:::carte kp=PHYS-101.C3:deviner-loi titre="Ce que l'analyse ne dit pas"
Elle ne donne pas la constante : le calcul complet donne $\tau = 2\pi\sqrt{\dfrac{\ell}{g}}$ pour de petites oscillations. Elle suppose la bonne liste de grandeurs. Et un rapport sans dimension lui échappe : l'angle de départ, en radians, peut modifier la période sans changer aucune dimension.
:::

:::piege ref=K35 kp=PHYS-101.C3:deviner-loi confiance=oui titre="Une constante invisible"
--- apres ---
Tout nombre pur, $1$, $3$ ou $2\pi$, laisse les dimensions équilibrées : l'analyse ne peut pas choisir. Le calcul complet donne $k = 2\pi \approx 6{,}28$. Prendre $k = 1$ donnerait une période plus de six fois trop courte.
:::

:::memo ref=K36 kp=PHYS-101.C3:deviner-loi titre="À retenir : la loi du pendule"
:::

:::recap refs=K34,P5 titre="Sans regarder"
:::

## Ce qu'il faut retenir {#S6}

:::classer ref=K37 kp=PHYS-101.C3:deviner-loi titre="Quel outil ?"
Demande-toi ce que tu cherches : changer d'unité, contrôler une formule, ou trouver une loi.
:::

:::recap refs=K05,K12,K20,K26,K34 titre="Tout le chapitre, sans regarder"
Cinq questions à nouvelles valeurs, une par grande idée du chapitre : facteur, chaîne, unités de l'astronomie, dimensions, loi du pendule.
:::
