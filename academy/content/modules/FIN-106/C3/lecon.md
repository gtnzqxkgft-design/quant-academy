## Première attaque : le seuil de Yannis {#S1}

:::presentation
Un armateur a fait son calcul : au-dessus de $83\,000$ passagers, son bateau ne perd plus d'argent. Il en attend davantage, il veut signer. Son calcul est juste, et sa conclusion ne l'est pas. Dans ce chapitre, tu joues l'avocat du diable. Tu attaques un projet jusqu'à savoir ce qui peut le faire tomber : trop peu de clients, une hypothèse qui dérape, un avenir plus sombre que la moyenne. Puis tu cherches la parade.
:::

:::objectifs
- Calculer un point mort comptable et un point mort en VAN, et dire ce qui les sépare.
- Mesurer l'effet d'une seule hypothèse sur la VAN, et la marge de sécurité qu'elle laisse.
- Calculer une VAN espérée, et dire ce qu'elle ne dit pas.
- Reconnaître le cas où la VAN de la demande moyenne trompe.
- Donner une valeur au droit de s'arrêter après un essai.
:::

Conventions du chapitre. L'investissement est payé aujourd'hui, les flux tombent en fin d'année. Le taux d'impôt $\tau$ est de $25$ %, et l'impôt est payé l'année du résultat. L'entreprise est bénéficiaire par ailleurs : une perte du projet réduit donc son impôt. L'amortissement est linéaire, jusqu'à zéro, et rien ne se revend, sauf mention contraire. On écrit $I$ l'investissement, $n$ la durée, $k$ le taux exigé, $q$ le volume en milliers et $A_n$ la valeur aujourd'hui de $1$ € par an pendant $n$ ans.

Cap Sirène et toutes les entreprises du chapitre sont fictives. Le projet de Cap Sirène : un bateau de $2\,400$ k€, amorti sur cinq ans, un billet à $12$ €, $2$ € de coût par passager, $350$ k€ de coûts fixes payés par an, un taux exigé de $8$ %.

:::definition id=def-point-mort titre="Point mort comptable"
Le **point mort comptable** (*accounting break-even*) est le volume pour lequel le résultat est nul :
$$\text{point mort comptable} = \frac{\text{coûts fixes payés} + \text{amortissement}}{\text{prix} - \text{coût variable}}.$$
:::

Pour Cap Sirène : $\frac{350 + 480}{10} = 83$ milliers de passagers. À ce volume, la caisse reçoit $480$ k€ par an, l'argent que l'amortissement n'a pas fait sortir. En cinq ans, $2\,400$ k€ : la mise, et rien pour l'attente.

:::definition id=def-pm-van titre="Point mort en VAN"
Le **point mort en VAN** (*NPV break-even*) est le volume pour lequel la VAN est nulle. À ce volume, le projet rend la mise et rapporte exactement le taux exigé.
:::

:::propriete id=prop-pm-van titre="La route à rebours"
Avec une marge $m$ par unité et des coûts fixes payés $C$ :
$$q_{VAN} = \frac{1}{m}\left(\frac{I / A_n - \tau \, I / n}{1 - \tau} + C\right).$$
Dès que le taux exigé est positif, ce volume est plus grand que le point mort comptable. À $k = 0$, les deux se confondent.
:::

:::demonstration de=prop-pm-van
**Idée.** Écrire « VAN nulle », puis isoler le volume.

1. Flux annuel : $(m q - C)(1 - \tau) + \tau \, I / n$. Le second terme est l'impôt évité grâce à l'amortissement.
2. VAN nulle : flux $\times A_n = I$, donc flux $= I / A_n$.
3. On retire l'impôt évité, on divise par $1 - \tau$, on ajoute $C$, on divise par $m$ : c'est la formule.
4. Si $k > 0$, chaque euro futur vaut moins de $1$ € : $A_n < n$, donc $I / A_n > I / n$. Le crochet dépasse alors $\frac{I/n - \tau I/n}{1 - \tau} + C = I/n + C$, celui du point mort comptable.
5. Si $k = 0$, $A_n = n$ et les deux sont égaux.
:::

:::exemple titre="Cap Sirène, à rebours"
Quel est le point mort en VAN de la navette, avec $A_5 = 3{,}993$ ?

--- solution ---

1. Flux à laisser : $\frac{2\,400}{3{,}993} = 601$ k€ par an.
2. Impôt évité : $0{,}25 \times 480 = 120$ k€. Reste $481$.
3. Avant impôt : $\frac{481}{0{,}75} = 641$. Avec les coûts fixes : $991$ k€.
4. Par passager : $\frac{991}{10} = 99{,}1$ milliers, contre $83$ au point mort comptable.
:::

:::attention
Entre les deux seuils, l'entreprise affiche un bénéfice et la VAN est négative. À $90$ milliers de passagers, le résultat net de la navette est de $52{,}5$ k€ par an, et sa VAN de $-274$ k€.
:::

:::point id=P1 type=nombre reponse="20" unite="milliers"
Exemple fictif. Un minigolf coûte $200$ k€ à construire et s'use en cinq ans, à parts égales. Ses coûts fixes payés sont de $60$ k€ par an, et chaque partie laisse $5$ €. Quel est son point mort comptable, en milliers de parties par an ?
:::

## Deuxième attaque : une seule chose tourne mal {#S2}

:::definition id=def-sensibilite titre="Analyse de sensibilité"
Une **analyse de sensibilité** (*sensitivity analysis*) mesure ce que devient la VAN quand **une seule** hypothèse change, toutes les autres restant à leur niveau prévu. On range les effets du plus grand au plus petit : le dessin s'appelle une **tornade** (*tornado chart*).
:::

Avec $105$ milliers de passagers, la VAN de Cap Sirène est de $+175$ k€. Une dégradation de $10$ % de chaque hypothèse, prise seule, donne en k€ : prix $-377$, passagers $-314$, bateau $-192$, coûts fixes $-105$, coût par passager $-63$.

:::methode titre="Suivre l'argent, de l'année à la VAN"
1. Ce que l'année perd, avant impôt. Pour un prix : baisse $\times$ volume. Pour un volume : unités perdues $\times$ marge, car le coût variable disparaît avec le client.
2. Ce qu'il en reste après impôt : on multiplie par $1 - \tau$.
3. Toutes les années, ramenées à aujourd'hui : on multiplie par $A_n$.
:::

:::exemple titre="Le prix et les passagers"
Le billet baisse de $10$ %, puis, à part, $10$ % des passagers manquent. Que perd la VAN ?

--- solution ---

1. Prix : $1{,}20 \times 105 = 126$ ; $126 \times 0{,}75 \times 3{,}993 = 377$ k€ perdus.
2. Passagers : $10{,}5 \times 10 = 105$ ; $105 \times 0{,}75 \times 3{,}993 = 314$ k€ perdus.
3. L'écart vient des $2$ € : un absent ne les coûte plus.
:::

:::point id=P2 type=nombre reponse="-60" tolerance="1" unite="k€"
Exemple fictif. Un spa nordique paiera $20$ k€ de loyer de plus par an que prévu, pendant cinq ans. L'impôt est de $25$ % et $A_5 = 3{,}993$. De combien sa VAN change-t-elle, en k€, à l'unité et avec son signe ?
:::

:::definition id=def-marge titre="Marge de sécurité d'une hypothèse"
La **marge de sécurité** est la plus grande dégradation, en pourcentage, qu'une hypothèse supporte avant que la VAN soit nulle. Quand la VAN suit l'hypothèse en ligne droite :
$$\text{marge de sécurité} = \frac{\text{VAN de départ}}{\text{VAN perdue pour } 10\ \%} \times 10\ \%.$$
:::

Pour le prix du billet : $\frac{175}{377} \times 10 = 4{,}6$ %. Pour les passagers : $5{,}6$ %, et $105$ moins $5{,}6$ % donne $99$ milliers, le point mort en VAN.

:::point id=P3 type=nombre reponse="4" unite="%"
Exemple fictif. La VAN d'une patinoire est de $80$ k€. Une baisse de $10$ % du prix d'entrée lui enlève $200$ k€, en ligne droite. De quel pourcentage le prix peut-il baisser avant que la VAN soit nulle ?
:::

:::finance faits="inflation_france_2022_pct"
En 2022, les prix à la consommation ont augmenté de $5{,}2$ % en France, en moyenne annuelle (Insee). Si les coûts fixes de Cap Sirène, un exemple fictif, montaient d'autant sans que le billet suive, le flux perdrait $350 \times 0{,}052 \times 0{,}75 = 13{,}65$ k€ par an, et la VAN $55$ k€. Les prix d'une année passée ne disent rien des suivantes ; ils donnent un ordre de grandeur au choc que l'on teste.
:::

:::attention
Une tornade fait bouger chaque hypothèse du même pourcentage. La réalité, non. Un prix fixé par contrat a une longue barre et ne bougera pas ; un volume mal connu peut manquer de $30$ %. On vérifie d'abord l'hypothèse dont la barre est longue **et** qui peut vraiment s'écarter.
:::

:::python
```python
# VAN en k€ ; q en milliers de passagers
A5 = 3.993

def van(prix, q):
    avant_impot = (prix - 2) * q - 350
    flux = 0.75 * avant_impot + 120
    return flux * A5 - 2400

for prix in (11, 12, 13):
    for q in (85, 105, 125):
        print(prix, q, round(van(prix, q)))
```

```sortie
11 85 -678
11 105 -139
11 125 400
12 85 -423
12 105 175
12 125 774
13 85 -169
13 105 490
13 125 1149
```
:::

## Troisième attaque : trois avenirs, un seul bateau {#S3}

:::definition id=def-van-esperee titre="VAN espérée"
Un **scénario** est un avenir cohérent, avec sa probabilité. La **VAN espérée** (*expected NPV*) est la somme des VAN de chaque scénario, chacune multipliée par sa probabilité. Les probabilités font un total de $1$.
:::

C'est une moyenne pondérée. En mathématiques, elle s'appelle l'**espérance** ; un module de probabilités la formalise. Elle dit ce que rapporteraient en moyenne un grand nombre de projets semblables. Elle ne dit pas ce que rapportera celui-ci, ni combien il peut perdre.

:::exemple titre="Le droit d'accoster"
Exemple fictif. Une ligne a une VAN de $-600$ k€ (probabilité $0{,}3$), $+400$ ($0{,}5$) ou $+900$ ($0{,}2$), avant de payer un droit d'accostage. Combien peut-on payer ce droit au plus ?

--- solution ---

1. $0{,}3 \times (-600) + 0{,}5 \times 400 + 0{,}2 \times 900 = -180 + 200 + 180 = 200$ k€.
2. Un droit payé aujourd'hui s'enlève à chaque avenir, donc à la moyenne : au plus $200$ k€.
3. À ce prix, la ligne perd toujours de l'argent trois fois sur dix.
:::

:::point id=P4 type=nombre reponse="65" unite="k€"
Exemple fictif. La VAN d'un camping sera de $-100$ k€ (probabilité $0{,}2$), $+50$ k€ ($0{,}5$) ou $+200$ k€ ($0{,}3$). Quelle est sa VAN espérée, en k€ ?
:::

:::definition id=def-moyenne titre="VAN du scénario moyen"
La **VAN du scénario moyen** est la VAN calculée avec la demande moyenne. C'est la VAN **d'une** moyenne. La VAN espérée est la moyenne **des** VAN.
:::

:::propriete id=prop-affine titre="Quand les deux coïncident"
Si la VAN suit la demande en ligne droite, la VAN espérée est égale à la VAN de la demande moyenne. Si un plafond empêche de servir la demande au-delà d'un volume, la VAN espérée est inférieure ou égale à celle de la demande moyenne.
:::

:::demonstration de=prop-affine
**Idée.** Écrire la moyenne des VAN et regrouper.

1. En ligne droite, $VAN = a q + b$, avec $a > 0$. Pour des demandes $q_1, q_2, \dots$ de probabilités $p_1, p_2, \dots$ dont la somme vaut $1$ :
$$p_1 (a q_1 + b) + p_2 (a q_2 + b) + \dots = a (p_1 q_1 + p_2 q_2 + \dots) + b.$$
C'est la VAN de la demande moyenne.
2. Avec un plafond $c$, on ne transporte que le plus petit des deux nombres, $q$ ou $c$. Les volumes servis sont donc, en moyenne, au plus la demande moyenne ; et, chacun étant au plus $c$, leur moyenne est au plus $c$.
3. La moyenne des volumes servis est ainsi au plus le volume que l'on servirait à la demande moyenne. Comme $a > 0$, la VAN espérée est au plus celle du scénario moyen.
:::

:::exemple titre="La navette et ses 115 000 places"
La demande est de $60$, $105$ ou $150$ milliers, avec des probabilités de $25$, $50$ et $25$ %. Le bateau en transporte $115$ au plus. Quelle est la VAN espérée ?

--- solution ---

1. VAN à $60$ : $-1\,172$ k€. À $105$ : $+175$. À $150$, seuls $115$ embarquent : $+475$.
2. $0{,}25 \times (-1\,172) + 0{,}5 \times 175 + 0{,}25 \times 475 = -87$ k€.
3. La demande moyenne est pourtant de $105$, dont la VAN est de $+175$. Le signe a changé.
4. Sans plafond, la VAN à $150$ serait de $+1\,523$, et la VAN espérée de $+175$ : la même que celle de la demande moyenne.
:::

:::point id=P5 type=nombre reponse="17.5" unite="personnes"
Exemple fictif. Une salle de contes a $20$ places. Chaque soir, $10$ personnes veulent entrer (probabilité $0{,}25$), ou $20$ ($0{,}5$), ou $30$ ($0{,}25$). Combien de personnes entrent par soir, en moyenne ?
:::

:::attention
Une seule prudence à la fois. Baisser la prévision moyenne **et** monter le taux exigé pour la même crainte, c'est compter le même risque deux fois. Le taux exigé rémunère déjà le risque ; les prévisions, elles, doivent rester des moyennes.
:::

## La parade : et si l'on pouvait s'arrêter ? {#S4}

:::definition id=def-essai titre="Le droit de s'arrêter"
Un **essai** achète une information avant la dépense principale. Une fois la réponse connue, on investit si la VAN est positive, on renonce sinon. Une branche perdante vaut alors $0$, pas sa perte. Un droit de ce genre, attaché à un projet réel, s'appelle une **option réelle** (*real option*).
:::

:::methode titre="Évaluer un projet avec un essai"
1. Pour chaque avenir, garder le plus grand de deux nombres : la VAN de l'investissement, ou $0$.
2. Calculer leur moyenne pondérée, à la date où l'on décide.
3. La ramener à aujourd'hui, puis retirer le prix de l'essai.
4. Comparer à ce que l'on ferait sans essai : investir tout de suite, ou ne rien faire.
:::

:::exemple titre="Louer un an avant d'acheter"
Un bateau loué un an coûte $60$ k€ nets, payés aujourd'hui, et révèle la demande. Les VAN sont comptées au jour de l'achat, un an plus tard, au taux de $8$ %.

--- solution ---

1. Demande faible : $0$, on n'achète pas. Centrale : $+175$. Forte : $+475$.
2. Moyenne : $0{,}25 \times 0 + 0{,}5 \times 175 + 0{,}25 \times 475 = 206{,}3$ k€.
3. Aujourd'hui, l'essai payé : $\frac{206{,}3}{1{,}08} - 60 = 131$ k€.
4. Sans essai : $-87$ k€ en achetant tout de suite, $0$ en renonçant. L'essai l'emporte.
:::

:::attention
Un essai qui ne peut changer aucune décision ne vaut rien. Si l'on investirait quelle que soit la réponse, il coûte et n'apporte pas d'argent.
:::

:::point id=P6 type=nombre reponse="80" unite="k€"
Exemple fictif. Un planétarium a une VAN de $+250$ ou de $-350$ k€, une chance sur deux chacune. Un essai de quelques jours, à $45$ k€, dit lequel des deux avenirs arrivera. Combien vaut le projet avec cet essai, une fois celui-ci payé, en k€ ? Néglige l'actualisation.
:::

## Comme en entretien {#S5}

Devant un projet, avance dans le même ordre. Le volume qui annule la VAN, et sa distance à la prévision. L'hypothèse qui porte le projet, et ce qu'elle peut réellement faire. Les avenirs possibles, pesés. Enfin, ce que l'on pourrait apprendre avant de dépenser. Termine par une décision, pas par un tableau.

:::exemple titre="Une minute sur Cap Sirène"
« Yannis attend $105\,000$ passagers. Signerais-tu ? »

--- solution ---

1. Le point mort en VAN est à $99\,100$ : la marge n'est que de $5{,}6$ %.
2. En pesant trois demandes, et avec $115\,000$ places, la VAN espérée est de $-87$ k€.
3. Un an de location coûte $60$ k€ et évite le pire cas : le projet vaut alors $131$ k€.
4. Réponse : « Pas aujourd'hui. Je loue un an, et j'achète si les passagers viennent. »
:::

:::resume
- Le point mort comptable annule le résultat ; le point mort en VAN annule la VAN. Entre les deux, on gagne de l'argent et on détruit de la valeur.
- La sensibilité bouge une hypothèse à la fois. Effet sur la VAN : perte de l'année $\times (1 - \tau) \times A_n$.
- La marge de sécurité dit jusqu'où l'on peut se tromper ; on la compare à ce qui peut vraiment arriver.
- La VAN espérée pèse chaque avenir par sa probabilité. Elle n'est la VAN d'aucun d'eux en particulier.
- Avec un plafond, la VAN de la demande moyenne est trop optimiste.
- Le droit de s'arrêter remplace une perte par zéro. Il vaut quelque chose s'il peut changer la décision.
:::

:::references
- [bma-corporate-finance] couvre : analyse de sensibilité, scénarios, point mort en VAN et options réelles (en anglais).
- [vernimmen] couvre : l'analyse du risque d'un investissement, avec le vocabulaire français.
- [mit-15-401] couvre : le choix d'investissement et la VAN (cours en anglais).
:::
