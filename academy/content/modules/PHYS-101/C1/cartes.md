## Grandeur, valeur et unité {#S1}

:::mission ref=K01 kp=PHYS-101.C1:unites-derivees retour=S3 titre="Une sonde perdue pour une unité"
En septembre 1999, la sonde Mars Climate Orbiter est perdue en arrivant à Mars. Au sol, un logiciel écrivait les impulsions des petits propulseurs en livres-force seconde (lbf·s) ; le logiciel de navigation les lisait comme des newtons-secondes (N·s). Estime, et indique ta confiance : tu retrouveras cette question à la fin de la section sur les unités dérivées.
--- apres ---
Le logiciel au sol divisait par environ $4{,}45$ : $\dfrac{100}{4{,}45} \approx 22$. La navigation croyait donc à $22$ N·s au lieu de $100$ N·s. Chaque impulsion était sous-estimée d'un facteur $4{,}45$, et la trajectoire calculée était fausse : c'est la cause établie par la commission d'enquête de la NASA.
:::

:::predire ref=K02 kp=PHYS-101.C1:grandeur-unite confiance=oui titre="Même distance, autre nombre"
Le demi-grand axe de l'orbite de la Lune, qu'on appelle souvent distance moyenne Terre-Lune, vaut $384\,400$ km. Prédis ce que devient le nombre quand on écrit cette distance en mètres.
--- apres ---
$1$ km $= 1\,000$ m, donc $384\,400$ km $= 384\,400 \times 1\,000$ m $= 384\,400\,000$ m. L'unité est $1\,000$ fois plus petite, il en faut $1\,000$ fois plus : la valeur numérique est $1\,000$ fois plus grande. La distance, elle, n'a pas changé.
:::

:::carte kp=PHYS-101.C1:grandeur-unite lire=def-grandeur titre="Valeur fois unité"
Une grandeur s'écrit $G = \{G\} \times [G]$ : une valeur numérique multipliée par une unité. Changer d'unité change la valeur numérique, jamais la grandeur. On laisse une espace entre le nombre et le symbole, et un symbole ne prend jamais de « s » : $5$ km, pas $5$ kms.
:::

:::exemple kp=PHYS-101.C1:grandeur-unite ref=K03 pourquoi_apres=3 titre="Un jour en secondes, résolu"
Combien de secondes dure un jour ?
--- etape but="Jours en heures" ---
$1$ jour $= 24$ h.
--- etape but="Heures en minutes" ---
$24$ h $= 24 \times 60$ min $= 1\,440$ min.
--- etape but="Minutes en secondes" ---
$1\,440$ min $= 1\,440 \times 60$ s $= 86\,400$ s.
--- etape but="Contrôler" ---
La seconde est bien plus petite que le jour : le nombre de secondes doit être bien plus grand que $1$. C'est le cas.
:::

:::estompe ref=K04 kp=PHYS-101.C1:grandeur-unite montrer=1 parties=b titre="À toi, avec de l'aide"
Même méthode pour l'année julienne de $365{,}25$ jours, celle qui sert à définir l'année-lumière. La première étape est faite ; termine.
--- etape but="Jours en heures" ---
$365{,}25 \times 24 = 8\,766$ h.
--- etape but="Heures en secondes" ---
$1$ h $= 3\,600$ s, donc $8\,766 \times 3\,600 = 31\,557\,600$ s.
:::

:::carte ref=K05 kp=PHYS-101.C1:grandeur-unite titre="À toi, sans aide"
Sans aide : passe par les heures et les minutes, puis convertis en secondes.
:::

:::piege ref=K06 kp=PHYS-101.C1:grandeur-unite confiance=oui titre="Comparer deux durées"
--- apres ---
$90$ min $= 90 \times 60$ s $= 5\,400$ s, plus que $5\,000$ s. Comparer $90$ et $5\,000$ n'a pas de sens : ces deux nombres ne sont pas écrits dans la même unité. On convertit d'abord, on compare ensuite.
:::

:::memo ref=K07 kp=PHYS-101.C1:grandeur-unite titre="À retenir : nombre et unité"
:::

:::recap refs=K05,P1 titre="Sans regarder"
:::

## Les sept unités de base du SI {#S2}

:::predire ref=K08 kp=PHYS-101.C1:unites-base confiance=oui titre="Ce qui définit le kilogramme"
Une unité doit rester la même partout et toujours. Prédis ce qui définit le kilogramme depuis le 20 mai 2019.
--- apres ---
Depuis 2019, la constante de Planck $h$ a une valeur exacte, fixée par définition, et le kilogramme s'en déduit. Avant, c'était la masse d'un cylindre de métal, le prototype international, conservé près de Paris. Un objet peut s'user ou se salir ; une constante de la nature ne change pas.
:::

:::carte kp=PHYS-101.C1:unites-base lire=def-unites-base titre="Sept unités de base"
Toutes les unités du SI se construisent à partir de sept unités de base : la seconde (s), le mètre (m), le kilogramme (kg), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Chacune est fixée par une constante dont la valeur est exacte : six constantes de la physique et, pour la candela, une constante technique.
:::

:::classer ref=K09 kp=PHYS-101.C1:unites-base titre="À chaque grandeur son unité"
Pour chaque grandeur, choisis son unité de base.
:::

:::carte kp=PHYS-101.C1:seconde-metre titre="La seconde"
La fréquence d'une transition de l'atome de césium 133 vaut exactement $9\,192\,631\,770$ Hz, soit autant d'oscillations par seconde. La seconde est donc la durée de $9\,192\,631\,770$ oscillations du rayonnement correspondant. Les horloges atomiques comptent ces oscillations.
:::

:::predire ref=K10 kp=PHYS-101.C1:seconde-metre confiance=oui titre="Un mètre de lumière"
La lumière va très vite, mais pas infiniment vite. Prédis l'ordre de grandeur de la durée qu'il lui faut pour parcourir un mètre dans le vide.
--- apres ---
$t = \dfrac{1}{299\,792\,458}$ s $\approx 0{,}000\,000\,003\,34$ s, environ $3{,}34$ ns. Le mètre est défini exactement ainsi : la distance parcourue par la lumière dans le vide en $\dfrac{1}{299\,792\,458}$ de seconde.
:::

:::carte kp=PHYS-101.C1:seconde-metre titre="Le mètre"
La vitesse de la lumière dans le vide vaut exactement $c = 299\,792\,458$ m/s : ce nombre est fixé, on ne le mesure plus. Le mètre s'en déduit à partir de la seconde, et ce sont les instruments de mesure des longueurs qui se règlent sur $c$.
:::

:::exemple kp=PHYS-101.C1:seconde-metre ref=K11 pourquoi_apres=2 titre="La lumière en une nanoseconde, résolu"
Quelle distance la lumière parcourt-elle dans le vide en $1$ ns ?
--- etape but="Convertir la durée" ---
$1$ ns $= 10^{-9}$ s $= 0{,}000\,000\,001$ s.
--- etape but="Multiplier" ---
$d = c \times t = 299\,792\,458\ \text{m/s} \times 0{,}000\,000\,001\ \text{s} \approx 0{,}30$ m.
--- etape but="Interpréter" ---
Environ $30$ cm. Un récepteur de navigation par satellites calcule des distances à partir de durées de trajet : une erreur d'une microseconde y fait environ $300$ m.
:::

:::estompe ref=K12 kp=PHYS-101.C1:seconde-metre montrer=1 parties=b titre="À toi, avec de l'aide"
Même méthode pour $1$ µs. La conversion est faite ; termine.
--- etape but="Convertir la durée" ---
$1$ µs $= 10^{-6}$ s $= 0{,}000\,001$ s.
--- etape but="Multiplier" ---
$d = 299\,792\,458 \times 0{,}000\,001 \approx 299{,}79$ m, soit environ $300$ m.
:::

:::carte ref=K13 kp=PHYS-101.C1:seconde-metre titre="À toi, sans aide"
Sans aide, et dans l'autre sens : on connaît la distance, on cherche la durée. Convertis d'abord les kilomètres en mètres.
:::

:::piege ref=K14 kp=PHYS-101.C1:unites-base confiance=oui titre="Une masse en unités SI"
--- apres ---
L'unité de base de la masse est le kilogramme, pas le gramme : c'est la seule unité de base dont le nom contient déjà un préfixe. Dans une formule écrite en unités SI, une masse s'écrit en kg : $250$ g $= 0{,}25$ kg.
:::

:::memo ref=K15 kp=PHYS-101.C1:unites-base titre="À retenir : la masse"
:::

:::memo ref=K16 kp=PHYS-101.C1:seconde-metre titre="À retenir : le mètre"
:::

:::recap refs=K13,K14,P2 titre="Sans regarder"
:::

## Unités dérivées {#S3}

:::predire ref=K17 kp=PHYS-101.C1:unites-derivees confiance=oui titre="Un newton, en unités de base"
Une force de $1$ N donne à une masse de $1$ kg une accélération de $1$ m/s² : c'est la relation $F = m a$. Prédis l'écriture du newton en unités de base.
--- apres ---
On remplace chaque grandeur par son unité : $\text{N} = \text{kg} \times \text{m/s}^2 = \text{kg} \cdot \text{m} \cdot \text{s}^{-2}$. L'exposant $-2$ veut dire « divisé par des secondes au carré », comme $10^{-2} = \dfrac{1}{10^2}$.
:::

:::carte kp=PHYS-101.C1:unites-derivees lire=def-unites-derivees titre="Quatre noms à connaître"
Le newton pour une force : $\text{N} = \text{kg} \cdot \text{m} \cdot \text{s}^{-2}$. Le joule pour une énergie : $\text{J} = \text{N} \cdot \text{m}$. Le watt pour une puissance : $\text{W} = \text{J/s}$. Le pascal pour une pression : $\text{Pa} = \text{N/m}^2$.
:::

:::carte kp=PHYS-101.C1:unites-derivees lire=prop-unite-produit titre="Calculer sur les unités"
On calcule séparément sur les nombres et sur les unités, et une unité se manipule comme un facteur : $(\text{m/s})^2 = \text{m}^2 \cdot \text{s}^{-2}$. Un nombre pur, comme le $\dfrac{1}{2}$ d'une formule, n'a pas d'unité.
:::

:::exemple kp=PHYS-101.C1:unites-derivees ref=K18 pourquoi_apres=2 titre="L'unité de l'énergie cinétique, résolu"
L'énergie cinétique d'un objet de masse $m$ et de vitesse $v$ vaut $E = \dfrac{1}{2} m v^2$. Quelle est son unité SI ?
--- etape but="Remplacer" ---
On remplace chaque grandeur par son unité : $\text{kg} \times (\text{m} \cdot \text{s}^{-1})^2$.
--- etape but="Laisser le nombre pur" ---
Le facteur $\dfrac{1}{2}$ n'a pas d'unité : il disparaît du calcul des unités.
--- etape but="Regrouper" ---
$(\text{m} \cdot \text{s}^{-1})^2 = \text{m}^2 \cdot \text{s}^{-2}$, donc l'unité est $\text{kg} \cdot \text{m}^2 \cdot \text{s}^{-2}$.
--- etape but="Reconnaître" ---
C'est le joule, l'unité du travail d'une force : $\text{J} = \text{N} \cdot \text{m}$.
:::

:::estompe ref=K19 kp=PHYS-101.C1:unites-derivees montrer=1 parties=a titre="À toi, avec de l'aide"
Même méthode pour la pression $P = \dfrac{F}{S}$, une force divisée par une surface. La première étape est faite ; termine.
--- etape but="Remplacer" ---
$\text{Pa} = \dfrac{\text{N}}{\text{m}^2} = \dfrac{\text{kg} \cdot \text{m} \cdot \text{s}^{-2}}{\text{m}^2}$.
--- etape but="Regrouper" ---
Diviser par $\text{m}^2$, c'est multiplier par $\text{m}^{-2}$ : $\text{m}^{1 - 2} = \text{m}^{-1}$. Donc $\text{Pa} = \text{kg} \cdot \text{m}^{-1} \cdot \text{s}^{-2}$.
:::

:::carte ref=K20 kp=PHYS-101.C1:unites-derivees titre="À toi, sans aide"
Sans aide : écris chaque unité en unités de base, puis regroupe les puissances de la seconde. Un produit additionne les exposants, un quotient les retranche.
:::

:::pont ref=K21 kp=PHYS-101.C1:unites-derivees domaine=maths titre="Les exposants des unités"
Les règles des exposants de MATH-101 s'appliquent aux unités comme aux nombres : $a^m \times a^n = a^{m + n}$ et $\dfrac{a^m}{a^n} = a^{m - n}$.
--- apres ---
$\text{s}^{-2} \times \text{s} = \text{s}^{-2 + 1} = \text{s}^{-1}$. C'est le calcul qui transforme le newton en newton-seconde : $\text{N} \cdot \text{s} = \text{kg} \cdot \text{m} \cdot \text{s}^{-1}$, l'unité d'une impulsion.
:::

:::carte kp=PHYS-101.C1:unites-derivees titre="Retour à la mission"
L'impulsion d'une poussée $F$ maintenue pendant une durée $\Delta t$ vaut $I = F \times \Delta t$, en N·s. Une livre-force vaut exactement $4{,}448\,221\,615\,260\,5$ N. Lire des lbf·s comme des N·s divise donc chaque impulsion par environ $4{,}45$.
:::

:::piege ref=K22 kp=PHYS-101.C1:energie-puissance confiance=oui titre="Le kilowattheure"
--- apres ---
Le kWh est un produit : une puissance de $1$ kW pendant $1$ h, soit $1\,000\ \text{W} \times 3\,600\ \text{s} = 3\,600\,000$ J. C'est une énergie. L'écriture « kW/h » est fausse : ce serait une puissance divisée par une durée.
:::

:::carte ref=K23 kp=PHYS-101.C1:energie-puissance titre="Des kilowattheures en joules"
Pour convertir, écris le kilowattheure comme un produit, puis convertis chaque facteur en unités SI : $1\ \text{kWh} = 10^3\ \text{W} \times 3\,600\ \text{s}$.
:::

:::memo ref=K24 kp=PHYS-101.C1:unites-derivees titre="À retenir : le joule"
:::

:::recap refs=K23,P3 titre="Sans regarder"
:::

## Préfixes du SI {#S4}

:::carte kp=PHYS-101.C1:prefixes lire=def-prefixes figure=prefixes titre="Du nano au téra"
Un préfixe multiplie l'unité par une puissance de dix : nano $10^{-9}$, micro $10^{-6}$, milli $10^{-3}$, kilo $10^{3}$, méga $10^{6}$, giga $10^{9}$, téra $10^{12}$. Il se colle au symbole de l'unité : ns, km, GW. La casse compte : m pour milli, M pour méga.
:::

:::serie ref=K25 kp=PHYS-101.C1:prefixes sinon=rappel-prefixes titre="Trois préfixes"
Un test rapide sur les préfixes, en puissances de dix.
:::

:::carte id=rappel-prefixes kp=PHYS-101.C1:prefixes titre="Rappel : changer de préfixe"
Pour passer d'un préfixe à un autre, compare leurs exposants : $1$ GW $= 10^{9}$ W et $1$ MW $= 10^{6}$ W, donc $1$ GW $= 10^{9 - 6}$ MW $= 10^{3}$ MW. Un exposant négatif désigne une fraction : $1$ µs $= 10^{-6}$ s, un millionième de seconde.
:::

:::predire ref=K26 kp=PHYS-101.C1:prefixe-puissance confiance=oui titre="Un kilomètre carré"
Un carré mesure $1$ km de côté. Prédis sa surface en mètres carrés.
--- apres ---
Le côté mesure $1\,000$ m, donc la surface vaut $1\,000 \times 1\,000 = 1\,000\,000$ m². Le carré porte sur le kilomètre entier, préfixe compris : $(10^3\ \text{m})^2 = 10^6\ \text{m}^2$.
:::

:::carte kp=PHYS-101.C1:prefixe-puissance lire=prop-prefixe-puissance figure=km-carre titre="Le préfixe s'élève aussi"
Le symbole $\text{km}^2$ se lit $(\text{km})^2$ : la puissance porte sur le préfixe et sur l'unité ensemble. $1\ \text{km}^2 = (10^3\ \text{m})^2 = 10^6\ \text{m}^2$ et $1\ \text{cm}^3 = (10^{-2}\ \text{m})^3 = 10^{-6}\ \text{m}^3$.
:::

:::exemple kp=PHYS-101.C1:prefixe-puissance ref=K27 pourquoi_apres=2 titre="Des litres en mètres cubes, résolu"
Le litre est défini comme un décimètre cube : $1$ L $= 1$ dm³. Combien de litres contient $1$ m³ ?
--- etape but="Écrire le préfixe" ---
$1$ dm $= 10^{-1}$ m.
--- etape but="Élever au cube" ---
$1\ \text{dm}^3 = (10^{-1}\ \text{m})^3 = 10^{-3}\ \text{m}^3$.
--- etape but="Conclure" ---
$1$ L $= 10^{-3}$ m³, donc $1$ m³ $= 10^{3}$ L $= 1\,000$ L.
:::

:::estompe ref=K28 kp=PHYS-101.C1:prefixe-puissance montrer=1 parties=b titre="À toi, avec de l'aide"
Combien de litres contient un réservoir de $2{,}5$ m³ ? La première étape est faite ; termine.
--- etape but="Convertir l'unité" ---
$1$ m $= 10$ dm, donc $1\ \text{m}^3 = (10\ \text{dm})^3 = 1\,000\ \text{dm}^3 = 1\,000$ L.
--- etape but="Multiplier" ---
$2{,}5 \times 1\,000 = 2\,500$ L.
:::

:::carte ref=K29 kp=PHYS-101.C1:prefixe-puissance titre="À toi, sans aide"
Sans aide, et dans l'autre sens : des centimètres carrés vers les mètres carrés. Commence par écrire $1$ cm² en m².
:::

:::piege ref=K30 kp=PHYS-101.C1:prefixes confiance=oui titre="Une majuscule de différence"
--- apres ---
M majuscule est le préfixe méga, $10^{6}$ : $1$ Mm $= 1\,000\,000$ m, mille kilomètres. Le millimètre s'écrit mm, avec un m minuscule, et vaut $10^{-3}$ m. Les deux unités diffèrent d'un facteur $10^{9}$.
:::

:::python kp=PHYS-101.C1:prefixe-puissance
```python
km = 10**3        # 1 km en m
print(3 * km**2)  # 3 km² en m²
```
```sortie
3000000
```
--- apres ---
`km**2` élève tout le kilomètre au carré, préfixe compris : $3 \times (10^3)^2 = 3 \times 10^6$. Python ne connaît pas les unités : c'est le nom de la variable qui garde l'unité visible.
:::

:::pont ref=K31 kp=PHYS-101.C1:grandeur-unite domaine=finance titre="Une monnaie est une unité"
En finance, une monnaie joue le rôle d'une unité, et un cours de change celui d'un facteur de conversion. Le 2025-12-31, $1$ EUR valait $1{,}1747$ USD.
--- apres ---
Des euros vers les dollars, on multiplie par $1{,}1747$ ; dans l'autre sens, on divise. Ce cours décrit une date passée et ne dit rien des cours futurs. Les préfixes servent aussi : $12\,500$ kEUR $= 12{,}5$ MEUR.
:::

:::memo ref=K32 kp=PHYS-101.C1:prefixe-puissance titre="À retenir : le kilomètre carré"
:::

:::memo ref=K33 kp=PHYS-101.C1:prefixes titre="À retenir : micro"
:::

:::recap refs=K29,K31,P4 titre="Sans regarder"
:::

## Ce qu'il faut retenir {#S5}

:::classer ref=K34 kp=PHYS-101.C1:unites-derivees titre="Quelle unité ?"
Pour chaque grandeur, choisis son unité SI.
:::

:::recap refs=K05,K13,K23,K29 titre="Tout le chapitre, sans regarder"
Quatre questions à nouvelles valeurs, une par grande idée du chapitre : durées, lumière, énergie, préfixes.
:::
