## Bouger, mais par rapport à quoi ? {#S1}

:::presentation
Tu lis cette phrase, assis. Es-tu immobile ? Pour ta chaise, oui. Pour le centre de la Terre, qui te voit tourner avec le sol, non : tu fais un tour complet chaque jour. Avant de calculer une vitesse, il faut donc dire par rapport à quoi on la mesure, où l'on place le zéro et dans quel sens on compte. Ce chapitre répond à la première question du module, *où ?*, avec trois outils simples : un référentiel, un axe orienté et un nombre avec son signe. Il répond ensuite à la question *à quelle vitesse ?*, et montre pourquoi la moyenne de deux vitesses n'est presque jamais la vitesse moyenne. Les exemples vont d'une piste d'athlétisme à un train de record, et d'un véhicule lunaire à un indice boursier. À la fin, tu calculeras ta vitesse, assis sur une chaise à l'équateur.
:::

:::objectifs
- Choisir un référentiel, puis un axe orienté avec son origine, et dire par rapport à quoi un objet bouge.
- Repérer une position, calculer un déplacement avec son signe et le distinguer de la distance parcourue.
- Calculer une vitesse moyenne avec son signe et son unité, et passer des km/h aux m/s et des minutes aux heures décimales.
- Calculer la vitesse moyenne d'un trajet en plusieurs étapes.
:::

Un passager dort dans un train lancé à pleine vitesse. Pour sa voisine de siège, il ne bouge pas. Pour quelqu'un resté sur le quai, il file. Les deux ont raison : « bouger » n'a pas de sens tant qu'on ne dit pas par rapport à quoi.

:::definition id=def-referentiel titre="Référentiel"
Un **référentiel** est un objet que l'on choisit de considérer comme immobile, muni d'une horloge, et par rapport auquel on décrit les mouvements : le sol, un train, le centre de la Terre, le Soleil. Un objet est **au repos** dans un référentiel si sa position n'y change pas au cours du temps ; sinon, il est **en mouvement** dans ce référentiel.
:::

Aucun référentiel n'est « le vrai ». On choisit le plus commode : le sol pour une voiture, le centre de la Terre pour un satellite, le Soleil pour une planète ou une sonde lointaine. Une vitesse annoncée sans référentiel est incomplète, même quand le référentiel semble évident. La Station spatiale internationale file à environ $27\,500$ km/h ; c'est par rapport au centre de la Terre, et non par rapport à l'astronaute qui flotte à l'intérieur.

:::propriete id=prop-changer-referentiel titre="Du train au quai"
Un train avance à la vitesse $v$ par rapport au sol. Un voyageur marche dans le train à la vitesse $u$ par rapport au train. Par rapport au sol, il avance à $v + u$ s'il marche vers l'avant, et à $v - u$ s'il marche vers l'arrière.
:::

:::demonstration de=prop-changer-referentiel
**Idée.** On regarde ce qui se passe pendant une seconde.

1. En une seconde, le train avance de $v$ mètres par rapport au sol et emporte le voyageur avec lui.
2. Pendant la même seconde, le voyageur avance de $u$ mètres dans le train. Vers l'avant, ces mètres s'ajoutent à ceux du train : il a parcouru $v + u$ mètres par rapport au sol.
3. Vers l'arrière, ils se retranchent : il a parcouru $v - u$ mètres par rapport au sol.
:::

:::exemple titre="Une passagère vue du quai"
Exemple fictif. Un train roule à $20$ m/s. Une passagère marche vers l'avant à $1$ m/s par rapport au train. Quelle est sa vitesse par rapport au quai ? Et si elle revient à sa place au même rythme ?

--- solution ---

Vers l'avant : $20 + 1 = 21$ m/s par rapport au quai. Vers l'arrière : $20 - 1 = 19$ m/s. Elle marche vers l'arrière du train et pourtant, vue du quai, elle avance toujours : le train l'emporte bien plus vite qu'elle ne recule. Pour son voisin resté assis, elle va à $1$ m/s dans les deux cas.
:::

:::attention
« Je suis au repos » n'est ni vrai ni faux : la phrase est incomplète. Ajoute toujours « par rapport à… ». Et l'addition des vitesses vaut pour des vitesses très petites devant celle de la lumière, ce qui est le cas de tous les trains, avions et sondes de ce module.
:::

:::point id=P1 type=nombre reponse="4" unite="m/s"
Exemple fictif. Un tapis roulant de gare avance à $1$ m/s par rapport au sol. Un voyageur pressé y court, dans le sens du tapis, à $3$ m/s par rapport au tapis. Quelle est sa vitesse par rapport au sol, en m/s ?
:::

## Une position, un signe {#S2}

« Rendez-vous sur la route, à trois kilomètres du village. » Sur une route droite, deux endroits conviennent : un de chaque côté. Pour n'en garder qu'un, il faut un sens. En physique, ce sens est un signe.

:::definition id=def-position titre="Axe orienté et position"
Pour repérer un objet sur une ligne droite, on choisit un **axe orienté** : une **origine** $O$, où la position vaut $0$, un **sens positif** et une unité de longueur. La **position** $x$ de l'objet est alors un nombre **avec un signe** : positif du côté du sens positif, négatif de l'autre côté. L'origine, le sens et l'unité forment un **repère**, attaché au référentiel.
:::

Tout énoncé qui utilise des signes doit dire où est l'origine et quel est le sens positif. Sur un axe horizontal, on prend souvent le sens positif vers la droite ou vers l'est ; sur un axe vertical, vers le haut.

:::definition id=def-deplacement titre="Déplacement"
Un objet passe de la position $x_1$, à l'instant $t_1$, à la position $x_2$, à l'instant $t_2$. Son **déplacement** est
$$\Delta x = x_2 - x_1,$$
la position d'arrivée moins la position de départ. La lettre grecque $\Delta$, « delta », se lit « variation de ». Le signe donne le sens : $\Delta x > 0$ si l'objet est allé dans le sens positif, $\Delta x < 0$ s'il est allé dans l'autre sens.
:::

:::exemple titre="Un véhicule sur la Lune"
Exemple fictif. Un véhicule lunaire roule sur une piste droite. L'origine est la base, et le sens positif va vers l'est. Il passe de $x_1 = 350$ m à $x_2 = -130$ m. Où est-il allé, et de combien ?

--- solution ---

$\Delta x = x_2 - x_1 = -130 - 350 = -480$ m. Le signe est négatif : il s'est déplacé vers l'ouest, de $480$ m. Il est passé devant la base, puis l'a dépassée. Le nombre $-130$ dit où il est ; le nombre $-480$ dit de combien il a changé de place.
:::

:::propriete id=prop-origine titre="Le déplacement ne dépend pas de l'origine"
Si l'on change l'origine de l'axe en gardant le même sens et la même unité, toutes les positions changent d'un même nombre, et les déplacements ne changent pas.
:::

:::demonstration de=prop-origine
**Idée.** Changer l'origine ajoute le même nombre à toutes les positions, et ce nombre disparaît dans la différence.

1. On déplace l'origine : chaque position $x$ devient $x + c$, avec le même nombre $c$ pour tous les points.
2. Le nouveau déplacement vaut $(x_2 + c) - (x_1 + c) = x_2 + c - x_1 - c = x_2 - x_1$.
3. C'est l'ancien déplacement : il ne dépend pas du choix de l'origine.
:::

C'est une bonne nouvelle : deux observateurs qui n'ont pas mis le zéro au même endroit ne sont pas d'accord sur les positions, mais ils sont d'accord sur les déplacements, donc sur les vitesses.

:::definition id=def-distance titre="Distance parcourue"
La **distance parcourue** est la longueur totale du chemin suivi, demi-tours compris. C'est un nombre positif ou nul, celui que donne un compteur kilométrique. Sur un axe, si l'objet ne fait jamais demi-tour, elle est égale à $\lvert \Delta x \rvert$ ; dès qu'il fait demi-tour, elle est plus grande.
:::

:::exemple titre="Un aller et un retour partiel"
Exemple fictif. Le véhicule lunaire part de $x = 100$ m, roule vers l'est jusqu'à $x = 500$ m, puis revient jusqu'à $x = 200$ m. Quel est son déplacement ? Quelle distance a-t-il parcourue ?

--- solution ---

Déplacement : $200 - 100 = 100$ m. Seuls le départ et l'arrivée comptent. Distance parcourue : $400$ m à l'aller, puis $300$ m au retour, soit $400 + 300 = 700$ m. La batterie a payé $700$ m ; la carte, elle, ne montre que $100$ m de changement.
:::

:::finance faits="sp500_fin_2021,sp500_fin_2022,sp500_fin_2023"
Le S&P 500, un indice de 500 grandes entreprises américaines, clôture à $4\,766{,}18$ points fin 2021, à $3\,839{,}50$ points fin 2022 et à $4\,769{,}83$ points fin 2023. Lis ces niveaux comme des positions sur un axe. Déplacement sur les deux ans : $4\,769{,}83 - 4\,766{,}18 = +3{,}65$ points, presque rien. Distance parcourue, de clôture annuelle en clôture annuelle : $926{,}68$ points de baisse, puis $930{,}33$ points de hausse, soit $1\,857{,}01$ points. Un investisseur qui ne regarde que le départ et l'arrivée croit qu'il ne s'est rien passé ; celui qui a vécu le trajet a vu son placement perdre près d'un cinquième de sa valeur, puis le regagner. Le chemin réel, séance par séance, est encore bien plus long. Ces chiffres décrivent le passé ; ils ne disent rien des cours futurs.
:::

:::attention
Une position n'est pas un déplacement, et un déplacement n'est pas une distance. $x = 300$ m dit où l'on est ; $\Delta x = 300$ m dit de combien on a changé de place ; $300$ m parcourus disent la longueur du chemin. Après un aller-retour complet, le déplacement est nul et la distance ne l'est pas.
:::

:::point id=P2 type=nombre reponse="-75" unite="m"
Exemple fictif. Un axe est orienté vers le nord, son origine est un puits. Une randonneuse passe de $x_1 = 30$ m à $x_2 = -45$ m. Quel est son déplacement, en mètres, avec son signe ?
:::

:::point id=P3 type=nombre reponse="19" unite="m"
Exemple fictif. Un chat part de $x = 2$ m, avance jusqu'à $x = 12$ m, puis revient jusqu'à $x = 3$ m. Quelle distance a-t-il parcourue, en mètres ?
:::

## La vitesse moyenne {#S3}

Le 16 août 2009, à Berlin, Usain Bolt court le $100$ m en $9{,}58$ s : c'est le record du monde. Peut-on résumer toute cette course par un seul nombre ? Oui, à condition de savoir ce qu'il cache.

:::definition id=def-vitesse-moyenne titre="Vitesse moyenne"
Un objet se déplace de $\Delta x = x_2 - x_1$ pendant la **durée** $\Delta t = t_2 - t_1$. Sa **vitesse moyenne** est
$$v_m = \dfrac{\Delta x}{\Delta t} = \dfrac{x_2 - x_1}{t_2 - t_1}.$$
Si $\Delta x$ est en mètres et $\Delta t$ en secondes, $v_m$ est en mètres par seconde (m/s). La durée est toujours positive : $v_m$ a donc le signe du déplacement, et ce signe donne le sens du mouvement. La **valeur de la vitesse**, $\lvert v_m \rvert$, est le nombre positif qui dit seulement à quel rythme on va.
:::

Un **instant** est une date lue sur l'horloge, $t_1$ ou $t_2$ ; une **durée** est la différence de deux instants. « À $9{,}58$ s » est un instant, « pendant $9{,}58$ s » est une durée.

:::exemple titre="Le record du 100 mètres"
Quelle est la vitesse moyenne d'Usain Bolt sur ce $100$ m couru en $9{,}58$ s ?

--- solution ---

On oriente l'axe dans le sens de la course, origine sur la ligne de départ : $\Delta x = 100 - 0 = 100$ m. La durée vaut $\Delta t = 9{,}58$ s. Donc $v_m = \dfrac{100}{9{,}58} \approx 10{,}44$ m/s, soit $10{,}44 \times 3{,}6 \approx 37{,}6$ km/h. Contrôle : en $10$ s exactement, on trouverait $10$ m/s ; il met un peu moins de temps, sa vitesse est un peu plus grande.
:::

Bolt part arrêté. Au début de la course, il va donc moins vite que $10{,}44$ m/s ; pour que la moyenne soit atteinte, il va forcément plus vite ensuite. Une vitesse moyenne résume un trajet, elle ne dit pas la vitesse à chaque instant.

:::exemple titre="Une vitesse négative"
Exemple fictif. Sur une piste orientée vers l'est, un véhicule lunaire passe de $x_1 = 120$ m à $x_2 = 30$ m en $45$ s. Quelle est sa vitesse moyenne ?

--- solution ---

$\Delta x = 30 - 120 = -90$ m et $\Delta t = 45$ s, donc $v_m = \dfrac{-90}{45} = -2$ m/s. Le véhicule parcourt en moyenne $2$ m par seconde, vers l'ouest : il va vers les positions plus petites. Une vitesse négative n'est ni une erreur ni un ralentissement, c'est un sens.
:::

:::python
```python
def vitesse_moyenne(x1, x2, duree):
    return (x2 - x1) / duree

print(vitesse_moyenne(120, 30, 45))
print(vitesse_moyenne(30, 120, 45))
```
```sortie
-2.0
2.0
```
:::

La fonction applique la définition : arrivée moins départ, divisé par la durée. L'ordre des deux premiers nombres compte : échanger le départ et l'arrivée change le signe, donc le sens du mouvement. Écrire `(x1 - x2)` dans la fonction ferait reculer tous les mobiles qui avancent, sans aucun message d'erreur.

La même égalité se lit dans trois sens. Avec la vitesse moyenne et la durée, on trouve le déplacement : $\Delta x = v_m \times \Delta t$. Avec le déplacement et la vitesse moyenne, on trouve la durée : $\Delta t = \dfrac{\Delta x}{v_m}$.

:::attention
On divise le **déplacement**, jamais la position d'arrivée : un mobile qui va de $x = 40$ m à $x = 100$ m en $20$ s a une vitesse moyenne de $\dfrac{60}{20} = 3$ m/s, pas de $\dfrac{100}{20} = 5$ m/s. Et après un aller-retour complet, $\Delta x = 0$, donc $v_m = 0$, même si l'on a couru tout le temps : la vitesse moyenne ainsi définie ne connaît que le départ et l'arrivée.
:::

:::point id=P4 type=nombre reponse="-0.4" unite="m/s"
Exemple fictif. L'axe est orienté vers le haut. Un drone photographe descend de $x_1 = 50$ m à $x_2 = 18$ m en $80$ s. Quelle est sa vitesse moyenne, en m/s, avec son signe ?
:::

## Des km/h aux m/s {#S4}

Dans la vie courante, on mesure en kilomètres et en heures ; dans une formule, on mélange souvent des mètres et des secondes. C'est là, et dans les minutes, que se glissent les erreurs les plus discrètes.

:::propriete id=prop-facteur titre="Passer des km/h aux m/s"
$$1 \text{ m/s} = 3{,}6 \text{ km/h}.$$
Des km/h aux m/s, on divise par $3{,}6$ ; des m/s aux km/h, on multiplie par $3{,}6$.
:::

:::demonstration de=prop-facteur
**Idée.** On compte les mètres parcourus en une heure.

1. À $1$ m/s, on parcourt $1$ m chaque seconde. Une heure compte $60 \times 60 = 3\,600$ secondes.
2. En une heure, on parcourt donc $3\,600$ m, c'est-à-dire $3{,}6$ km : la vitesse est de $3{,}6$ km/h.
3. Une vitesse de $n$ m/s vaut donc $n \times 3{,}6$ km/h, et une vitesse de $k$ km/h vaut $\dfrac{k}{3{,}6}$ m/s.
:::

:::methode titre="Les minutes dans une division"
Une calculatrice compte en dixièmes, une horloge en soixantièmes. Avant de diviser par une durée :

1. choisis l'unité de temps de la réponse : l'heure pour des km/h, la seconde pour des m/s ;
2. pour des heures, garde les heures entières et ajoute les minutes divisées par $60$ : $2$ h $15$ min $= 2 + \dfrac{15}{60} = 2{,}25$ h ;
3. pour des secondes, multiplie : $2$ min $15$ s $= 2 \times 60 + 15 = 135$ s ;
4. contrôle : $2$ h $15$ min est un peu plus de $2$ h, et moins de $2{,}5$ h.
:::

:::exemple titre="Un avion-cargo"
Exemple fictif. Un avion-cargo parcourt $5\,400$ km en $6$ h $45$ min. Quelle est sa vitesse moyenne, en km/h, puis en m/s ?

--- solution ---

Durée : $6 + \dfrac{45}{60} = 6{,}75$ h. Vitesse : $\dfrac{5\,400}{6{,}75} = 800$ km/h, puis $\dfrac{800}{3{,}6} \approx 222$ m/s. Taper $6{,}45$ à la place de $6{,}75$ aurait donné $837$ km/h : un résultat plausible, donc une erreur qui passe inaperçue.
:::

**Un train de record.** Le 26 mai 2001, un TGV relie Calais à Marseille, $1\,067$ km, en $3$ h $29$ min. La durée vaut $3 + \dfrac{29}{60} \approx 3{,}483$ h, et la vitesse moyenne $\dfrac{1\,067}{3{,}483} \approx 306$ km/h. Aujourd'hui, la vitesse maximale en service des TGV est de $320$ km/h : une moyenne de $306$ km/h sur plus de mille kilomètres, départ et arrivée compris, suppose de rouler presque partout à très grande vitesse. Celui qui tape $3{,}29$ au lieu de $3{,}483$ trouve $324$ km/h, et déclare le train plus rapide qu'il ne l'a été.

:::attention
On ne multiplie jamais des km/h par des secondes. À $54$ km/h, une voiture ne fait pas $540$ m en $10$ s : elle roule à $15$ m/s et parcourt $150$ m. Convertis d'abord, calcule ensuite.
:::

:::point id=P5 type=nombre reponse="80" unite="km/h"
Exemple fictif. Un bateau rapide parcourt $136$ km en $1$ h $42$ min. Quelle est sa vitesse moyenne, en km/h ?
:::

## Un trajet en plusieurs étapes {#S5}

Tu vas chez des amis à $60$ km/h et tu reviens par la même route, à $40$ km/h à cause des bouchons. Quelle est ta vitesse moyenne sur l'aller-retour ? La réponse qui vient tout de suite est $50$. Elle est fausse.

Sur un aller-retour, le déplacement est nul : la vitesse moyenne de la section précédente vaudrait $0$, ce qui n'intéresse pas un conducteur. Pour un trajet, on utilise la distance parcourue, celle du compteur.

:::definition id=def-vitesse-trajet titre="Vitesse moyenne d'un trajet"
La **vitesse moyenne d'un trajet** est le quotient de la distance parcourue totale par la durée totale, arrêts compris :
$$\text{vitesse moyenne du trajet} = \dfrac{\text{distance parcourue totale}}{\text{durée totale}}.$$
C'est un nombre positif. Si l'objet avance toujours dans le sens positif, elle est égale à $v_m$.
:::

:::propriete id=prop-moyenne-durees titre="Quand la moyenne simple est juste"
Un trajet a deux étapes, aux vitesses $v$ et $w$. Si les deux étapes ont la même **durée**, la vitesse moyenne du trajet est $\dfrac{v + w}{2}$. Si les deux étapes ont la même **distance** et si $v \neq w$, elle est plus petite que $\dfrac{v + w}{2}$.
:::

:::demonstration de=prop-moyenne-durees
**Idée.** On écrit la distance totale et la durée totale dans chaque cas.

1. Même durée $D$ pour chaque étape. Distances : $vD$ et $wD$. Vitesse moyenne : $\dfrac{vD + wD}{2D} = \dfrac{(v + w)D}{2D} = \dfrac{v + w}{2}$.
2. Même distance $d$ pour chaque étape. L'étape lente dure plus longtemps que l'étape rapide. On passe donc plus de la moitié du temps à la vitesse la plus basse, et la moyenne se rapproche d'elle.
3. En formule : durées $\dfrac{d}{v}$ et $\dfrac{d}{w}$, donc vitesse moyenne $\dfrac{2d}{\frac{d}{v} + \frac{d}{w}} = \dfrac{2vw}{v + w}$. L'écart avec la moyenne simple vaut $\dfrac{v + w}{2} - \dfrac{2vw}{v + w} = \dfrac{(v + w)^2 - 4vw}{2(v + w)} = \dfrac{(v - w)^2}{2(v + w)}$, un nombre positif quand $v \neq w$.
:::

:::exemple titre="Aller à 60, retour à 40"
Une route de $120$ km est parcourue à $60$ km/h à l'aller et à $40$ km/h au retour. Quelle est la vitesse moyenne du trajet complet ?

--- solution ---

Aller : $\dfrac{120}{60} = 2$ h. Retour : $\dfrac{120}{40} = 3$ h. Distance totale : $240$ km ; durée totale : $5$ h. Vitesse moyenne : $\dfrac{240}{5} = 48$ km/h, et non $50$. On a roulé trois heures à $40$ km/h et seulement deux heures à $60$ km/h. Avec une route de $60$ km ou de $600$ km, on trouverait la même chose : la longueur se simplifie.
:::

:::exemple titre="Deux étapes inégales"
Exemple fictif. Un camion parcourt $180$ km à $90$ km/h, puis $60$ km à $40$ km/h. Quelle est la vitesse moyenne du trajet ?

--- solution ---

Première étape : $\dfrac{180}{90} = 2$ h. Seconde étape : $\dfrac{60}{40} = 1{,}5$ h. Au total, $240$ km en $3{,}5$ h : $\dfrac{240}{3{,}5} \approx 68{,}6$ km/h. La moyenne des deux vitesses, $65$ km/h, ne tient compte ni des distances ni des durées.
:::

:::methode titre="Vitesse moyenne d'un trajet en étapes"
1. Pour chaque étape, écris la distance et la durée ; s'il en manque une, calcule-la avec $\text{durée} = \dfrac{\text{distance}}{\text{vitesse}}$ ou $\text{distance} = \text{vitesse} \times \text{durée}$. Un arrêt compte : distance nulle, durée non nulle.
2. Additionne les distances, puis additionne les durées, dans la même unité.
3. Divise le total des distances par le total des durées.
4. Contrôle : le résultat est entre la plus petite et la plus grande vitesse, plus près de celle qui a duré le plus longtemps.
:::

:::finance sans_donnees="exemple fictif : prix moyen payé pour des parts achetées en deux fois"
Exemple fictif, sans frais. Tu achètes pour $1\,200$ € de parts d'un fonds à $20$ € la part, puis pour $1\,200$ € à $30$ € la part. Quel prix as-tu payé en moyenne ? Pas $25$ €. Le premier achat donne $60$ parts, le second $40$ : $2\,400$ € pour $100$ parts, soit $24$ € par part. C'est le calcul de l'aller-retour, avec des euros à la place des kilomètres et des parts à la place des heures : à somme égale, on achète plus de parts quand elles sont bon marché, et la moyenne penche vers le prix bas. Cela ne garantit aucun gain : si le prix tombe ensuite à $15$ €, les parts valent moins que ce qu'elles ont coûté.
:::

**Ta vitesse, assis à l'équateur.** Le rayon de la Terre à l'équateur vaut $6\,378{,}1$ km ; un tour mesure donc $2\pi \times 6\,378{,}1 \approx 40\,075$ km. Par rapport au centre de la Terre, tu le parcours en $24$ h environ : $\dfrac{40\,075}{24} \approx 1\,670$ km/h, soit $\dfrac{1\,670}{3{,}6} \approx 464$ m/s. C'est plus que la vitesse du son dans l'air à $15$ degrés, $340$ m/s. Par rapport à ta chaise, ta vitesse est nulle. Les deux nombres sont justes, chacun dans son référentiel. Les lanceurs se servent du premier : le chapitre sur les vecteurs y revient.

:::attention
Additionner des vitesses n'a pas de sens pour des étapes successives : on additionne des distances, on additionne des durées, puis on divise. Et une pause compte dans la durée : quarante minutes d'arrêt font baisser la moyenne, même si l'on n'a jamais roulé moins vite entre-temps.
:::

:::point id=P6 type=nombre reponse="16" unite="km/h"
Exemple fictif. Une sportive parcourt $28$ km à vélo à $20$ km/h, puis $4$ km à pied en $36$ min. Quelle est la vitesse moyenne du trajet complet, en km/h ?
:::

## Ce qu'il faut retenir {#S6}

:::resume
- Un mouvement se décrit dans un référentiel : « au repos » et « en mouvement » demandent toujours « par rapport à quoi ? ».
- Sur un axe orienté, la position $x$ a un signe. Le déplacement $\Delta x = x_2 - x_1$, arrivée moins départ, ne dépend pas de l'origine ; son signe donne le sens.
- La distance parcourue compte tout le chemin, demi-tours compris : elle est au moins égale à $\lvert \Delta x \rvert$.
- La vitesse moyenne $v_m = \dfrac{\Delta x}{\Delta t}$ a le signe du déplacement. Elle résume le trajet et cache ses variations.
- $1$ m/s $= 3{,}6$ km/h. Les minutes se divisent par $60$ avant d'entrer dans une division : $2$ h $15$ min $= 2{,}25$ h.
- Pour un trajet en étapes : distance totale divisée par durée totale, arrêts compris. La moyenne des vitesses n'est juste que si les étapes ont la même durée.
:::

:::references
- [mit-8-01sc] couvre : la position, le déplacement et la vitesse moyenne en une dimension ; cours en anglais.
- [uai-2015-b3] couvre : le rayon équatorial nominal de la Terre ; en anglais.
- [esa-fiche-iss] couvre : la vitesse orbitale de la Station spatiale internationale ; en anglais.
- [world-athletics-bolt-2009] couvre : le record du monde du 100 m, 9,58 s, à Berlin le 16 août 2009 ; en anglais.
- [guinness-tgv-2001] couvre : le trajet de Calais à Marseille du 26 mai 2001, sa distance et sa durée ; en anglais.
- [sncf-connect-vitesse-trains] couvre : la vitesse maximale des trains à grande vitesse en service ; en français.
- [cambridge-atmosphere-type] couvre : la vitesse du son dans l'air à 15 °C, 340,3 m/s ; en anglais.
:::
