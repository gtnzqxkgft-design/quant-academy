## Une tonne a un prix {#S1}

:::presentation
Un prix du carbone arrive, et le directeur commercial promet que la marge ne bougera pas, puisque les clients paieront. Peut-on signer cette promesse ? Ce chapitre montre qui paie une tonne de CO₂, ce qu'il reste au résultat, et pourquoi une sécheresse ou une règle peut coûter plus cher que prévu. Toutes les sociétés, toutes les tonnes et tous les prix du carbone sont inventés, sauf mention contraire.
:::

:::objectifs
- Calculer ce que des émissions coûtent à une entreprise, quotas gratuits compris.
- Trouver la marge après un prix du carbone, avec ou sans hausse des tarifs.
- Séparer le risque physique du risque de transition, et dire quelle ligne du compte de résultat chacun touche.
:::

Dans tout le chapitre, **résultat** veut dire résultat d'exploitation, en euros, et **marge** veut dire ce résultat divisé par les ventes, en %. Une **tonne** est une tonne de CO₂ équivalent : tous les gaz sont ramenés à l'effet du CO₂.

Une cheminée ne reçoit pas de facture d'elle-même. Un État peut en créer une de deux façons :

- avec une **taxe**, il fixe le prix de la tonne ; le nombre de tonnes s'ajuste ;
- avec un **marché de quotas**, il fixe le nombre de tonnes permises ; le prix s'ajuste. Un quota est un droit d'émettre une tonne. Il s'achète et se revend.

L'Union européenne a un marché de quotas. Un pays peut avoir les deux systèmes côte à côte. Souvent, une partie des quotas est donnée aux usines.

:::definition id=def-payantes titre="Tonnes payantes et coût du carbone"
Les **tonnes payantes** sont les tonnes émises, moins les quotas reçus gratuitement. Avec un prix $c$ de la tonne :
$$\text{coût du carbone} = \text{tonnes payantes} \times c.$$
En général, on ne compte ici que les émissions directes, celles du périmètre $1$ : ce qui brûle ou s'échappe chez l'entreprise. La règle exacte dépend du pays. Une usine qui reçoit plus de quotas qu'elle n'émet de tonnes n'a rien à payer, et peut revendre le reste.
:::

:::exemple titre="Une papeterie et la lettre de l'État"
Exemple fictif. Une papeterie émet $250\,000$ tonnes. Elle reçoit $220\,000$ quotas gratuits. Un quota coûte $60$ €.

--- solution ---
1. Tonnes payantes : $250\,000 - 220\,000 = 30\,000$.
2. Coût : $30\,000 \times 60 = 1\,800\,000$ €, soit $1{,}8$ M€.
3. En multipliant toutes les tonnes par le prix, on aurait trouvé $15$ M€ : plus de huit fois trop.
:::

Les tonnes couvertes par un quota gratuit comptent-elles pour rien ? Non. Si la papeterie évite une tonne, elle n'a plus besoin de ce quota : elle peut le revendre. L'utiliser, c'est renoncer à cette vente. On parle de **coût d'opportunité** : ce que rapporterait la meilleure autre façon de s'en servir.

:::methode titre="Faut-il éviter une tonne ?"
Compare ce que coûte une tonne évitée au prix d'un quota (ou à la taxe). Si elle coûte moins, l'éviter fait gagner la différence, que la tonne soit couverte par un quota gratuit ou non. Vérifie une chose avant de conclure : que l'État ne reprenne pas les quotas gratuits de celui qui émet moins.
:::

:::point id=P1 type=nombre reponse="102" unite="k€"
Exemple fictif. Une usine reçoit autant de quotas gratuits qu'elle émet de tonnes. Elle peut éviter $6\,000$ tonnes pour $35$ € chacune. Le quota se vend $52$ €, et l'État ne reprend rien. Combien gagne-t-elle à le faire, en milliers d'euros ?
:::

## Qui encaisse le choc ? {#S2}

Le même prix de la tonne peut effacer le résultat d'une tuilerie et se remarquer à peine dans une imprimerie. La marge ne suffit pas à le prévoir. Il faut un second nombre : combien de tonnes payantes se cachent derrière un euro de ventes.

:::definition id=def-poids titre="Le poids du carbone"
On note $i$ les tonnes payantes par euro de ventes. C'est une **intensité** par euro, comme au chapitre précédent, mais on n'y compte que les tonnes qui se paient. On l'écrit en **kg par euro**, plus lisible : $1$ kg par euro vaut $0{,}001$ tonne par euro. Le **poids du carbone** est la part des ventes que le carbone prend :
$$ic = \frac{\text{coût du carbone}}{\text{ventes}}.$$
On note $m$ la marge avant carbone. Si l'entreprise ne change pas ses tarifs, sa marge passe de $m$ à $m - ic$. Elle tombe à zéro au prix
$$c^* = \frac{m}{i}.$$
:::

Pourquoi a-t-on le droit de soustraire ? Parce que $m$ et $ic$ sont deux parts des **mêmes** ventes. Dès que les ventes changeront, cette soustraction deviendra fausse.

:::exemple titre="La grosse marge tombe la première"
Exemple fictif. Avant tout coût du carbone, une tuilerie gagne $12$ % de ses ventes ; elle émet $1{,}2$ kg payant par euro. Une imprimerie gagne $4$ % et émet $0{,}05$ kg. Aucune ne change ses tarifs. La tonne coûte $80$ €.

--- solution ---
1. Tuilerie : $0{,}0012 \times 80 = 0{,}096$. Le carbone prend $9{,}6$ % des ventes ; il reste $2{,}4$ %.
2. Imprimerie : $0{,}00005 \times 80 = 0{,}004$. Le carbone prend $0{,}4$ % ; il reste $3{,}6$ %.
3. Prix qui efface tout : $0{,}12 / 0{,}0012 = 100$ € pour la tuilerie, $0{,}04 / 0{,}00005 = 800$ € pour l'imprimerie.
:::

:::attention
Une grosse marge ne protège pas à elle seule. Ce qui protège, c'est une grosse marge **par tonne payante**.
:::

La même question se pose à une vraie société, à l'envers : combien de tonnes faudrait-il pour lui faire mal ?

:::finance faits="thermador_ca_2025_keur,thermador_resultat_operationnel_2025_keur,thermador_marge_operationnelle_2025_pct"
Thermador Groupe a publié pour 2025 un chiffre d'affaires de $501\,744$ milliers d'euros et un résultat opérationnel (pris ici comme résultat d'exploitation) de $59\,445$ milliers d'euros, soit $11{,}85$ % de ses ventes. Ses émissions ne figurent pas dans les documents de ce cours. Avec un prix fictif de $100$ € par tonne et des tarifs inchangés, il faudrait $594\,450$ tonnes payantes pour effacer ce résultat, soit $1{,}18$ kg par euro de ventes. Le nombre à chercher dans son rapport est donc celui de ses tonnes. Ce calcul ne dit rien de l'intérêt d'acheter l'action.
:::

:::point id=P2 type=nombre reponse="150" unite="€"
Exemple fictif. Avant tout coût du carbone, une société gagne $9$ % de ses ventes ; elle émet $0{,}6$ kg payant par euro vendu. Elle ne change pas ses tarifs. À quel prix de la tonne sa marge tombe-t-elle à zéro ?
:::

## Qui paie à la fin ? {#S3}

Une entreprise peut mettre une partie du coût dans ses prix. Cela change **deux** nombres à la fois : le résultat, et les ventes par lesquelles on le divise.

:::definition id=def-repercuter titre="Répercuter un coût"
**Répercuter** un coût (*pass-through*), c'est le mettre dans ses prix de vente. La part répercutée s'écrit $\theta$ (« thêta ») : $\theta = 0$ quand l'entreprise paie tout, $\theta = 1$ quand les clients paient tout. **À volumes égaux** veut dire : aucun client ne part, on vend les mêmes quantités.
:::

:::propriete id=prop-marge titre="La marge après répercussion"
À volumes égaux et sans tenir compte de l'impôt :
$$\text{nouvelle marge} = \frac{m - (1 - \theta)\,ic}{1 + \theta\,ic}.$$
Pour retrouver exactement la marge $m$, il faut répercuter la part
$$\theta = \frac{1}{1 - m},$$
donc plus que le coût entier dès que $m$ est positive.
:::

:::demonstration de=prop-marge
**Idée.** Raisonner sur un seul euro de ventes, puis corriger le haut et le bas de la fraction.

1. Avant le carbone, $1$ € de ventes laisse $m$ € de résultat. Le carbone coûte $ic$ € sur cet euro.
2. Les clients paient $\theta\,ic$ de plus. Les ventes deviennent $1 + \theta\,ic$.
3. L'entreprise garde à sa charge $(1 - \theta)\,ic$. Le résultat devient $m - (1 - \theta)\,ic$.
4. La nouvelle marge est le quotient des deux : c'est la première formule.
5. On veut que ce quotient vaille $m$ : $m - (1 - \theta)\,ic = m\,(1 + \theta\,ic)$.
6. On retire $m$ des deux côtés et on divise par $ic$, qui n'est pas nul : $-(1 - \theta) = m\,\theta$.
7. Donc $\theta - m\,\theta = 1$, c'est-à-dire $\theta\,(1 - m) = 1$. Comme $m$ est plus petite que $1$, on peut diviser : $\theta = \dfrac{1}{1 - m}$.
:::

Le prix de la tonne a disparu à la sixième ligne. Il change la facture en euros, pas la **part** à répercuter pour garder son taux.

:::exemple titre="Le résultat tient, la marge baisse"
Exemple fictif, à volumes égaux. Un fabricant de verre vend pour $150$ M€ et gagne $21$ M€, soit $14$ %. Un prix du carbone arrive et lui coûte $10$ M€. Il le met entièrement dans ses prix.

--- solution ---
1. Résultat : $21 - 10 + 10 = 21$ M€. Il n'a pas perdu un euro.
2. Ventes : $150 + 10 = 160$ M€.
3. Marge : $21 / 160 = 13{,}1$ %. Elle a baissé.
4. Pour garder $14$ %, il devrait répercuter $1 / 0{,}86$ du coût, soit environ $116$ %.
:::

:::attention
« Nous n'avons rien perdu » et « notre marge a baissé » peuvent être vrais ensemble. Le résultat se compte en euros, la marge en %. Répercuter un coût n'est pas tricher ; le payer soi-même n'est pas une preuve de vertu. Ce sont deux façons de partager une facture.
:::

Le petit programme qui suit part d'une marge de $12$ % et d'un poids du carbone de $10$ %. Il affiche la part répercutée, puis la nouvelle marge. Tu peux le sauter : les cartes n'en ont pas besoin.

```python
# Exemple fictif, à volumes égaux
def marge(m, ic, theta):
    resultat = m - (1 - theta) * ic
    ventes = 1 + theta * ic
    return resultat / ventes

for theta in (0, 0.5, 1):
    taux = marge(0.12, 0.10, theta)
    print(f"{theta:.0%} : {taux:.1%}")
```

```sortie
0% : 2.0%
50% : 6.7%
100% : 10.9%
```

« À volumes égaux » est une hypothèse, pas un fait. Une hausse de prix peut faire partir des clients. On compare alors les résultats en séparant les coûts variables, qui suivent les volumes, des coûts fixes, qui restent.

:::point id=P3 type=nombre reponse="13.5" unite="%"
Exemple fictif, à volumes égaux. Une société vend pour $180$ M€ et gagne $27$ M€. Un prix du carbone arrive et lui coûte $20$ M€, qu'elle met entièrement dans ses prix. Quelle est sa nouvelle marge ?
:::

## L'eau, la grêle et la règle {#S4}

:::definition id=def-deux-risques titre="Risque physique, risque de transition"
Le **risque physique** vient du climat lui-même : une crue, une sécheresse, une chaleur qui touche un site, une récolte ou une route. Le **risque de transition** vient du passage à une économie qui émet moins : une règle, une technique ou une demande des clients change pour cela.
:::

Le risque physique peut frapper d'un coup (une crue : on le dit **aigu**) ou s'installer peu à peu (des étés plus chauds, la mer qui monte : on le dit **chronique**). Et toute règle nouvelle n'est pas un risque de transition : une norme de sécurité sur les portes d'une usine coûte de l'argent, mais ne vise pas les émissions.

Les deux arrivent parfois par un tiers. Une sécheresse chez un cultivateur devient une hausse de prix chez le meunier, puis une charge chez le fabricant de pâtes. Le coût du carbone d'un producteur d'électricité arrive dans la facture de courant de ses clients.

:::methode titre="Trois questions pour chaque risque"
1. **Quand** l'argent sort-il, et quand le résultat baisse-t-il ? Ce n'est pas toujours la même année.
2. **Quelle ligne** du compte de résultat bouge en premier : ventes, achats, énergie, dotations ?
3. **Quelle donnée** permet de chiffrer : une hauteur de fleuve, un nombre de tonnes payantes, une date de règle ?
:::

:::exemple titre="Un four condamné, qui tourne encore"
Exemple fictif. Un four a coûté $50$ M€, amortis en parts égales sur vingt-cinq ans. Il en a quinze. Une règle l'interdira dans cinq ans, et il ne se revendra pas.

--- solution ---
1. Dotation d'origine : $50 / 25 = 2$ M€ par an.
2. Déjà comptés : $15 \times 2 = 30$ M€. Il reste $20$ M€ à répartir.
3. Sur cinq ans au lieu de dix : $20 / 5 = 4$ M€ par an.
4. Le résultat baisse de $2$ M€ dès cette année, sans qu'un euro sorte de la caisse (impôt mis à part).
:::

Si le four ne rapporte plus assez pour couvrir ce qui reste de son prix, une mauvaise nouvelle s'ajoute : on constate une **dépréciation**, c'est-à-dire une baisse immédiate de sa valeur au bilan, comptée comme une charge.

:::definition id=def-rare titre="Deux nombres pour un risque rare"
Pour un choc qui coûte $K$ et qui arrive une année sur $n$ en moyenne, le **coût moyen par an** vaut $\dfrac{K}{n}$. Le **résultat de l'année du choc** est le résultat d'une année calme, moins $K$. Le premier sert à comparer des prix sur une longue durée ; le second dit si l'entreprise tient cette année-là.
:::

:::exemple titre="La moyenne qui n'arrive jamais"
Exemple fictif. Une scierie gagne $6$ M€ les années calmes. Une tempête, une année sur dix en moyenne, lui coûte $9$ M€.

--- solution ---
1. Coût moyen : $9 / 10 = 0{,}9$ M€ par an. Résultat moyen : $6 - 0{,}9 = 5{,}1$ M€.
2. Année de la tempête : $6 - 9 = -3$ M€.
3. Sur dix ans avec une seule tempête, aucune année ne finit à $5{,}1$ M€. Neuf finissent à $6$, une à $-3$.
4. Une assurance à $1{,}1$ M€ par an coûte plus que la moyenne. Elle évite pourtant l'année à $-3$ M€.
:::

:::attention
« Une année sur vingt » décrit un rythme, pas un calendrier. Si les années ne s'influencent pas, une crue l'an dernier ne rend pas la suivante moins probable. En vingt ans, la chance de n'en voir aucune vaut $0{,}95^{20} \approx 0{,}36$ : on en voit donc au moins une avec environ $64$ chances sur $100$. Ce rythme est tiré du passé ; si le climat change, il change aussi.
:::

:::point id=P4 type=nombre reponse="2.4" unite="M€"
Exemple fictif. Un entrepôt a coûté $40$ M€, amortis en parts égales sur vingt-cinq ans. Il en a dix. Une règle l'oblige à fermer dans six ans, sans valeur de revente. De combien le résultat de chaque année baisse-t-il ?
:::

## Comme en entretien {#S5}

On te demandera rarement « qu'est-ce que le risque climatique ? ». On te donnera une entreprise et on attendra un chemin. Compte d'abord les tonnes **payantes**. Transforme-les en euros, puis en part des ventes. Demande qui paie, et corrige les ventes autant que le résultat. Dis l'hypothèse la plus fragile : les volumes, ou le prix futur de la tonne. Termine par la donnée qu'il te manque.

:::resume
- Seules les tonnes sans quota gratuit se paient, mais une tonne couverte vaut aussi son prix dès que le quota se revend.
- Le prix qui efface une marge vaut $c^* = m / i$ : la marge, divisée par les tonnes payantes par euro de ventes.
- À volumes égaux, tout répercuter garde le résultat en euros et fait baisser le taux de marge.
- Pour garder son taux, il faut répercuter $1 / (1 - m)$ du coût, quel que soit le prix de la tonne.
- Risque physique : le climat frappe. Risque de transition : une règle, une technique ou une demande change pour émettre moins.
- Raccourcir la vie d'un four baisse le résultat tout de suite, sans sortie d'argent.
- Pour un choc rare, donne le coût moyen **et** le résultat de l'année du choc.
:::

:::references
- [thermador-annuel-2025] couvre : le chiffre d'affaires et le résultat opérationnel de Thermador Groupe en 2025, seuls nombres réels du chapitre.
- [info-financiere] couvre : le site où chercher le rapport d'une société cotée, pour le travail sur une vraie entreprise.
- [openstax-finance] couvre : la lecture d'un compte de résultat et des marges, en anglais.
- [cfa-programme] couvre : les thèmes d'analyse des entreprises et des risques ; vue d'ensemble du programme.
:::
