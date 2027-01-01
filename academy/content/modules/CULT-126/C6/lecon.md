## Le vingt et unième jour {#S1}

:::presentation
Ce chapitre construit un plan de trente jours. Il dit combien de temps prend vraiment une habitude. Il montre comment une petite phrase, « si… alors… », aide à commencer. Il place trois mesures sur le calendrier. Enfin, il apprend à corriger un plan qui boite, au lieu de le jeter.
:::

:::objectifs
- Dire combien de temps prend une habitude, et pourquoi la moyenne ne suffit pas.
- Écrire une phrase « si… alors… » qui tienne un mercredi de pluie.
- Calculer une vitesse de progrès entre deux dates.
- Recalculer un plan au dixième jour.
:::

## Combien de temps pour une habitude ? {#S2}

:::definition id=def-habitude titre="Une habitude"
Un geste qui **part presque tout seul quand un signal arrive** : un lieu, une heure, un autre geste.
:::

:::exemple titre="Trois semaines, ou deux mois ?"
On lit souvent qu'une habitude se prend en 21 jours. Des chercheurs ont suivi 96 volontaires, qui répétaient chaque jour un petit geste de leur choix. Le geste devenait presque automatique après 66 jours en moyenne. Que dire à quelqu'un qui se force encore au jour 21 ?

--- solution ---

Que c'est attendu. Le plus rapide a mis 18 jours. Pour le plus lent, les chercheurs ont estimé 254 jours, en prolongeant sa courbe. La moyenne ne te dit donc pas où tu te trouves. L'étude a aussi vu que manquer une seule occasion ne changeait presque rien.
:::

:::attention
Ces gestes étaient simples, comme boire un verre d'eau ou marcher un peu. Pour un travail plus difficile, compte large.
:::

:::point id=P1 type=nombre unite="jours" reponse="31"
Une habitude prend 66 jours en moyenne. Tu as commencé il y a 5 semaines. Combien de jours reste-t-il jusqu'à cette moyenne ?
:::

## Si ceci, alors cela {#S3}

:::definition id=def-sialors titre="Le plan « si… alors… »"
Une phrase qui relie **un moment que l'on reconnaît** à **un geste que l'on peut finir**. « Si je pose ma tasse, alors je fais cinq questions. »
:::

:::methode titre="Écrire un plan de trente jours"
1. Choisis un seul sujet.
2. Écris ce que tu sauras faire au jour 30.
3. Trouve un moment qui existe déjà chaque jour.
4. Écris la phrase « si… alors… ».
5. Prévois une version courte pour le pire jour.
6. Mets trois croix : jour 1, jour 10, jour 30.
:::

:::exemple titre="Quand l'étude devient très grande"
Une synthèse de 94 tests trouve que les phrases « si… alors… » aident nettement. Plus tard, on essaie des plans écrits avec 250 000 personnes inscrites à des cours en ligne. Qu'observe-t-on ?

--- solution ---

Le plan aide pendant les premières semaines, puis l'effet s'efface, et il ne fait pas finir plus de monde. Ce n'est pas une raison pour s'en passer. C'est une raison pour prévoir la suite : une mesure au jour 10, et une gomme. Les petites études donnent souvent des effets plus forts que les grandes. Il faut lire les deux.
:::

:::attention
« Si j'ai le temps » n'est pas un signal. Le temps n'arrive pas avec une clochette.
:::

:::point id=P2 type=nombre unite="points" reponse="30"
Sur 40 jours, tu tiens 34 jours avec une phrase « si… alors… », et 22 sans. Combien de points de pourcentage d'écart ?
:::

## Jour 1, jour 10, jour 30 {#S4}

:::definition id=def-mesurer titre="Se mesurer"
Refaire **le même petit test, à des dates choisies d'avance**, et écrire le résultat.
:::

:::exemple titre="Ce que disent 138 études"
On a réuni 138 études, avec près de 20 000 personnes à qui l'on demandait de suivre leurs progrès. Est-ce que cela les aidait ?

--- solution ---

Oui, en moyenne, à condition de le faire vraiment. L'effet était plus fort quand le résultat était écrit, ou montré à quelqu'un. Un élève fictif passe de 2 bonnes réponses sur 20 au jour 1 à 9 au jour 10, puis à 13 au jour 30. Sa vitesse tombe de $0{,}78$ à $0{,}2$ par jour. Sans la feuille, il dirait seulement : « je stagne ». Avec elle, il voit qu'il avance, et qu'il est temps de changer un geste.
:::

:::attention
Entre le jour 1 et le jour 10, il s'écoule 9 jours, et non 10. Compte les nuits.
:::

:::point id=P3 type=nombre unite="par jour" reponse="1.5"
Au jour 1, tu as 5 bonnes réponses. Au jour 9, tu en as 17. Combien de bonnes réponses gagnées par jour, en moyenne ?
:::

## Corriger le plan {#S5}

:::definition id=def-corriger titre="Corriger un plan"
**Changer une seule chose, puis mesurer encore.** L'heure, la durée, le lieu ou le but, mais un seul à la fois.
:::

:::propriete id=prop-retard titre="Partager un retard"
Tu avais prévu $x$ minutes par jour pendant $n$ jours. Au jour $t$, il manque $k$ séances. Pour tout rattraper, il faut maintenant $x + \dfrac{k \times x}{n - t}$ minutes par jour.
:::

:::demonstration de=prop-retard
Le but total est $n \times x$. Au jour $t$, tu as fait $(t - k) \times x$. Il reste $n \times x - (t - k) \times x = (n - t) \times x + k \times x$. On partage par les $n - t$ jours qui restent : $x + \dfrac{k \times x}{n - t}$. Le premier morceau est le plan d'origine. Le second est le retard, étalé. Plus tu attends, plus $n - t$ devient petit, et plus le second morceau grossit.
:::

:::python
```python
but = 600
fait = 120
for jour in [10, 20, 25]:
    reste = but - fait
    print(jour, reste / (30 - jour))
```
```sortie
10 24.0
20 48.0
25 96.0
```
:::

:::exemple titre="Treize vertus et un carnet"
Benjamin Franklin raconte dans ses mémoires qu'il avait choisi treize vertus. Il en travaillait une par semaine, et il notait ses fautes d'un point noir. Treize semaines, puis il recommençait, quatre fois par an. A-t-il réussi ?

--- solution ---

$13 \times 4 = 52$ : son année était pleine. Pourtant, il écrit que l'ordre lui a donné beaucoup de mal, et qu'il n'est jamais arrivé où il voulait. Il ajoute qu'en essayant, il est devenu un homme meilleur et plus heureux qu'il ne l'aurait été sans cela. C'est son propre récit, écrit des années après. Mais il contient une bonne idée : on peut manquer un but et avoir fait du chemin.
:::

:::attention
Un plan corrigé trois fois dans la semaine n'est plus un plan. Attends la croix du jour 10.
:::

:::point id=P4 type=nombre unite="min" reponse="24"
Ton but demande 600 minutes en 30 jours. Au jour 10, tu en as fait 120. Combien de minutes par jour jusqu'à la fin ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le volet d'en face"
Ma grand-mère habitait en face de mon école. Elle vivait seule. Nous avions fait un marché. Si elle ouvrait son volet, alors je levais la main. Cela se passait à huit heures dix, et cela durait une seconde. Nous l'avons fait pendant cinq ans. À quoi cela servait-il ?

--- solution ---

Elle disait que c'était pour voir si j'avais mon bonnet. Ma mère disait que c'était pour savoir si elle allait bien. Un matin de février, le volet n'a pas bougé. J'ai traversé la rue sans regarder. Elle avait trop dormi. Elle était en robe de chambre, et très vexée. Elle m'a fait un chocolat, et elle a écrit un mot pour la maîtresse : « C'est ma faute. » J'ai quarante ans. Je passe devant cette école pour aller travailler. Le volet est à d'autres gens. Je lève la main quand même. L'autre jour, un petit garçon, sur le trottoir, a cru que c'était pour lui. Il a levé la sienne.
:::

## Récapitulatif {#S7}

:::resume
Une habitude prend souvent plus de deux mois, et un jour manqué n'y change presque rien. Accroche ton geste à un moment qui existe déjà : « si… alors… ». Passe le même test aux jours 1, 10 et 30, et écris le résultat. Au jour 10, corrige une seule chose. Prévois ton plan pour le pire jour.
:::

:::references
- [lally-2010] couvre : la durée de formation d'une habitude.
- [gollwitzer-sheeran-2006] couvre : les plans « si… alors… ».
- [harkin-2016] couvre : suivre ses progrès, et les écrire.
- [kizilcec-2020] couvre : les plans écrits à très grande échelle.
- [franklin-vertus] couvre : les treize vertus et le carnet.
:::
