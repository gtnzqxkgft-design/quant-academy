## Le voisin aussi a baissé {#S1}

:::presentation
Une cantine passe aux petites assiettes, et ses restes diminuent d'un quart. Faut-il équiper toutes les autres ? Tout dépend de ce qui serait arrivé sans rien changer. Ce chapitre t'apprend à le deviner grâce à un témoin, à repérer un témoin trompeur, à ne pas prendre pour un succès ce qui revient tout seul à la normale, puis à dire si l'effet vaut son prix.
:::

:::objectifs
- Calculer l'effet propre d'un changement, avec son signe, à partir de deux groupes et de deux dates.
- Choisir un bon témoin, et dire ce qui cloche dans un mauvais.
- Reconnaître un retour à la moyenne quand on a choisi les pires ou les meilleurs.
- Comparer un effet au hasard, puis à son coût, avant de décider.
:::

La ville, ses cantines, les entreprises et tous leurs nombres sont fictifs. Le fil est un rapport de douze pages. Il propose d'équiper quarante cantines de petites assiettes, parce que l'une d'elles est passée de $120$ à $90$ g de restes par repas.

Une cantine voisine n'a rien changé. Elle est pourtant passée de $110$ à $95$ g. Quelque chose a donc fait baisser les restes partout : les menus, la saison, on ne sait pas. On n'a pas besoin de le savoir.

:::definition id=def-effet-propre titre="Témoin et effet propre"
Un **témoin** est un groupe comparable où l'on n'a rien changé. Il montre ce qui serait arrivé de toute façon.

La **variation** d'un groupe est sa valeur après, moins sa valeur avant. Une baisse est négative.

L'**effet propre** d'un changement est la variation du groupe changé **moins** celle du témoin. On dit aussi *double différence*.
:::

:::exemple titre="Les petites assiettes"
Cantine équipée : $120$ g, puis $90$ g. Témoin : $110$ g, puis $95$ g. Quel est l'effet propre ?

--- solution ---
1. Cantine équipée : $90 - 120 = -30$ g.
2. Témoin : $95 - 110 = -15$ g.
3. Effet propre : $-30 - (-15) = -15$ g par repas. La moitié de la baisse serait arrivée sans rien acheter.
:::

:::propriete id=prop-deux-lectures titre="Deux lectures, un seul nombre"
Comparer d'abord chaque groupe à lui-même, ou comparer d'abord les deux groupes entre eux, donne le même effet propre.
:::

:::demonstration de=prop-deux-lectures
**Idée.** Les quatre nombres sont les mêmes, avec les mêmes signes.

1. On note $a$ et $b$ l'avant et l'après du groupe changé, $c$ et $d$ ceux du témoin.
2. Première lecture : $(b - a) - (d - c) = b - a - d + c$.
3. Seconde lecture, l'écart entre groupes après, moins l'écart avant : $(b - d) - (a - c) = b - d - a + c$.
4. C'est la même somme. La seconde lecture sert à vérifier : ici, l'écart passe de $+10$ à $-5$ g, soit $-15$.
:::

:::attention
Un résultat **stable** n'est pas un effet nul. Une cantine reste à $100$ g pendant que son témoin monte de $100$ à $115$ : l'effet propre vaut $-15$ g. Et deux baisses ne s'ajoutent pas : celle du témoin est ce qu'il faut **retirer**.
:::

:::point id=P1 type=nombre reponse="-11" unite="kWh" tolerance="0.1"
Une école éteint son chauffage plus tôt : elle passe de $60$ à $52$ kWh par jour. Une école témoin passe de $54$ à $57$ kWh. Quel est l'effet propre, en kWh par jour ? (Négatif si la consommation baisse.)
:::

## Choisir un voisin honnête {#S2}

Avec un autre témoin, le résultat change. Il faut donc savoir lequel mérite confiance, et le choisir à temps.

:::definition id=def-temoin titre="Bon témoin"
Un bon témoin (ou *groupe contrôle*) remplit trois conditions :

- il **bougeait comme** le groupe changé avant le changement, même à un autre niveau ;
- il ne reçoit **rien** du changement, ni directement, ni par ricochet, et ne change rien de son côté ;
- il est choisi **avant** de connaître les résultats.
:::

De mars à juin, la cantine à équiper jette $126$, $118$, $124$ puis $120$ g. La voisine jette $116$, $108$, $114$, $110$ : dix grammes de moins, chaque mois. C'est un bon témoin. La cantine du port jette $121$, $125$, $118$, $122$ : le même niveau, mais à contretemps.

Trois défauts reviennent souvent. Le témoin est trop différent, comme une cantine d'un autre pays. Il agit aussi, comme une cantine qui lance ses propres cours contre le gaspillage. Ou il reçoit une partie du changement, comme la cantine d'en face qui récupère des élèves.

:::propriete id=prop-sort titre="Le tirage au sort (admis)"
Si le sort décide qui reçoit le changement, parmi des candidats comparables et assez nombreux, les deux groupes se ressemblent en moyenne pour toutes les autres causes, même celles que l'on ignore.
:::

Comparer des volontaires à ceux qui ont refusé mélange le changement et la motivation. On tire donc au sort **parmi les volontaires**. Avec une seule cantine de chaque côté, le tirage est honnête mais ne protège de rien : un chantier devant l'une d'elles suffit à tout fausser.

:::exemple titre="Le plan d'un essai"
Vingt cantines sont volontaires. Comment mesurer l'effet des petites assiettes ?

--- solution ---
1. Écrire ce que l'on comparera, et sur quels mois.
2. Peser les restes des vingt cantines, sans que personne sache qui sera équipé.
3. Tirer au sort les dix cantines équipées.
4. Peser de nouveau les vingt, de la même façon.
5. Retrancher la variation moyenne des témoins de celle des équipées.
:::

:::attention
Si l'on ne peut pas garder de témoin parce que tout le monde sera équipé, on tire au sort **l'ordre** des livraisons. Ceux qui attendent leur tour servent de témoins.
:::

## Les pires vont mieux tout seuls {#S3}

Une conseillère visite les cinq pires cantines de septembre : $150$ g en moyenne. En octobre, elles sont à $128$ g. Les quarante cantines, elles, sont restées à $100$ g de moyenne. Le conseil a-t-il fait gagner $22$ g ?

:::definition id=def-retour titre="Retour à la moyenne"
Un résultat mélange un **niveau durable** et la **chance** du moment. Quand on choisit des cas parce qu'ils sont extrêmes, on choisit aussi une chance extrême, qui ne se répète pas. Leur résultat suivant est donc, en moyenne, plus proche de la moyenne générale : c'est le **retour à la moyenne**.
:::

:::exemple titre="Soixante pour cent de l'écart"
La moyenne est de $100$ g. D'un mois à l'autre, une cantine garde en moyenne $60$ % de son écart (exemple fictif). Où attendre une cantine à $150$ g ? Et une cantine à $50$ g ?

--- solution ---
1. $150 - 100 = +50$ ; il en reste $0{,}6 \times 50 = 30$ : on l'attend à $130$ g.
2. $50 - 100 = -50$ ; il en reste $-30$ : on l'attend à $70$ g.
3. Les pires descendent, les meilleures remontent, sans que personne n'agisse.
:::

Notre fichier de quarante cantines est simulé, sans aucune action. Les cinq plus hautes de septembre passent de $149{,}4$ à $125{,}6$ g. Les cinq plus basses passent de $53{,}6$ à $68{,}2$ g.

:::attention
Ce n'est pas une force qui resserre le groupe. Dans le fichier, l'écart-type vaut $28$ g les deux mois. D'autres cantines prennent la place en haut et en bas. Le mouvement vient de la façon dont on a **choisi** les cas.
:::

Pour juger une action réservée aux pires, le témoin doit donc être fait d'**autres pires**, tirés au sort. Conseillées : $150$ puis $128$ g. Non conseillées : $149$ puis $130$ g. Effet propre : $-22 - (-19) = -3$ g.

:::finance sans_donnees="raisonnement général, sans aucun chiffre réel"
On retient souvent un gérant de fonds après sa meilleure année. L'année suivante est en moyenne moins bonne, même s'il est compétent, car une très bonne année contient de la chance. Devant un palmarès, on demande la durée, le témoin (un indice, ou l'ensemble des fonds comparables) et ce que sont devenus les fonds fermés depuis.
:::

:::point id=P2 type=nombre reponse="75" unite="appels" tolerance="0.1"
Dans un centre d'appels, un conseiller traite $60$ appels par jour en moyenne. D'un mois à l'autre, chacun garde la moitié de son écart à cette moyenne. Un conseiller vient d'en traiter $90$ par jour. Combien en attend-on le mois suivant ?
:::

## De l'effet à la décision {#S4}

Un effet propre n'est jamais tout à fait nul, même quand rien n'a changé. Il faut donc savoir ce que le hasard donne tout seul.

:::definition id=def-blanc titre="Essai à blanc"
Un **essai à blanc** refait tout le calcul là où rien n'a changé. Son résultat ne vient que du hasard habituel. Un effet propre plus petit, en taille, que ce que donnent plusieurs essais à blanc ne permet pas de conclure : **on ne sait pas encore**.
:::

:::exemple titre="Deux essais, deux conclusions"
Six essais à blanc donnent $+4$, $-3$, $+6$, $-5$, $+2$ et $-1$ g. Que dire d'un effet de $-15$ g ? Et de $-5$ g ?

--- solution ---
1. Le plus grand essai à blanc atteint $6$ g.
2. $-15$ g est bien au-delà : le changement a sans doute agi, d'environ $15$ g, à quelques grammes près.
3. $-5$ g est dans ce que le hasard donne : on ne sait pas encore. Pour savoir, il faut plus de cantines.
:::

:::attention
En unités ou en pour cent ? Une cantine passe de $200$ à $180$ g, son témoin de $100$ à $85$ g. En grammes, l'effet propre vaut $-20 - (-15) = -5$ : un progrès. En pour cent, $-10 - (-15) = +5$ points : un recul. Les deux calculs sont justes. Un petit écart de niveau au départ ne gêne pas ; du simple au double, on ne sait plus quelle variation copier. On choisit la mesure **avant**, et un témoin de niveau proche.
:::

:::propriete id=prop-seuil titre="Seuil de rentabilité d'un effet"
Un effet rembourse sa dépense quand
$$\text{effet par unité} \times \text{nombre d'unités} \times \text{prix d'une unité évitée} \geq \text{coût}.$$
Le plus petit effet qui convient est le **seuil de rentabilité**. On le calcule avant l'essai.
:::

:::exemple titre="Une location à soixante mille euros"
La ville sert $1\,680\,000$ repas par an, et un kilo jeté coûte $3$ €. Un équipement coûte $60\,000$ € par an. À partir de combien de grammes évités est-il remboursé ?

--- solution ---
1. Un gramme par repas : $1\,680$ kg par an, soit $5\,040$ €.
2. $60\,000 \div 5\,040 \approx 11{,}9$.
3. Il faut au moins $12$ g : le gain est alors de $12 \times 5\,040 - 60\,000 = 480$ €.
:::

Enfin, un essai dans une seule cantine ne dit presque rien des trente-neuf autres. Une conclusion solide précise ce que l'on a mesuré, où, et comparé à quoi.

:::point id=P3 type=nombre reponse="2" unite="kWh" tolerance="0.1"
Deux écoles où rien n'a changé. La première passe de $47$ à $44$ kWh par jour, la seconde de $51$ à $46$. Prends la seconde comme témoin : quel « effet propre » trouves-tu, avec son signe ?
:::

:::point id=P4 type=nombre reponse="8" unite="g" tolerance="0.05"
Une ville sert $1\,000\,000$ de repas par an. Un kilo jeté coûte $3$ €. Un équipement coûte $24\,000$ € par an. Combien de grammes par repas doit-il éviter pour être juste remboursé ?
:::

## Comme en entretien {#S5}

Quand on te montre un « avant, après », quatre questions suffisent, dans l'ordre. Et sans le changement ? Comment les cas ont-ils été choisis ? Est-ce plus grand que le hasard habituel ? Et combien cela coûte-t-il ?

:::exemple titre="Le magasin rénové et son voisin"
Deux magasins vendaient autant. On rénove le premier : $+10$ %. Le second, à $300$ m, sert de témoin : $-6$ %. La rénovation rapporte-t-elle $16$ points ?

--- solution ---
1. Le calcul donne bien $10 - (-6) = 16$ points.
2. Mais pour $100$ € vendus dans chacun au départ, le réseau passe de $200$ à $110 + 94 = 204$ € : $+2$ %.
3. Des clients ont changé de magasin. Le témoin n'était pas à l'abri. Il en faut un hors du quartier.
:::

:::attention
« On ne sait pas encore » est une vraie réponse, à condition de dire ce qui permettrait de savoir et ce que cela coûte. Mais si la décision reste la même avec l'effet le plus faible encore plausible, inutile de mesurer mieux : on peut décider.
:::

:::resume
- Effet propre : variation du groupe changé **moins** variation du témoin, avec les signes.
- Bon témoin : il bougeait pareil avant, il ne reçoit rien, on l'a choisi avant les résultats. Le mieux : le sort, avec plusieurs cas de chaque côté.
- Quand on choisit les pires ou les meilleurs, ils reviennent en moyenne vers le milieu : leur témoin, ce sont d'autres extrêmes.
- Un effet plus petit que les essais à blanc : on ne sait pas encore.
- La mesure (unités ou pour cent) et le seuil de rentabilité se fixent avant l'essai.
:::

:::references
- [openstax-business-statistics] couvre : la construction d'une expérience, le groupe témoin et le tirage au sort des groupes (en anglais).
:::
