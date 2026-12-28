## Quatre dessins {#S1}

:::mission ref=K01 kp=FIN-205.C4:put-protection retour=S6 titre="Cent actions, et une mauvaise nouvelle"
Un contrat d'éoliennes perdu, et le cours s'effondre. Un mois plus tôt, une actionnaire avait acheté un droit, un seul. Que lui reste-t-il à perdre ? Réponds, puis indique ta confiance.
--- apres ---
Sans ce droit, elle perdait $2\,800$ €. Avec, son pire cas est connu **d'avance** : $8$ € par action, même si l'entreprise fait faillite. Et si le cours dépasse $83$ €, elle gagne, sans plafond. Tu sauras fabriquer ce dessin, et bien d'autres.
:::

:::predire ref=K02 kp=FIN-205.C4:quatre-positions confiance=oui titre="Trois euros, tout de suite"
Notre actionnaire a acheté un droit. Quelqu'un le lui a donc vendu. Mets-toi à la place de cette personne : trois euros pour une promesse.
--- apres ---
Tu viens de vendre un **put**, le droit de vendre qu'avait notre actionnaire. Trois euros reçus, soixante-douze risqués : vingt-quatre fois plus. Qui signe cela ? Beaucoup de monde, et tu verras pourquoi.
:::

:::carte ref=K03 kp=FIN-205.C4:quatre-positions lire=def-positions titre="Un droit, ou une promesse"
**Call** : droit d'**acheter** au prix d'exercice $K$. **Put** : droit de **vendre** à $K$. L'acheteur paie la **prime** et choisit. Le vendeur l'encaisse et obéit. À l'échéance, un call vaut $\max(S_T - K ; 0)$, un put $\max(K - S_T ; 0)$ : c'est leur **valeur à l'échéance** (*payoff*). Prime comprise, on parle de **gain net**.
:::

:::classer ref=K04 kp=FIN-205.C4:quatre-positions figure=quatre-profils titre="Quatre dessins, quatre personnes"
Deux droits, deux côtés : quatre personnes. Chacune a son dessin. Avant de répondre, demande-toi quel jour elle sourit.
--- apres ---
Pour un même droit, le dessin du vendeur est celui de l'acheteur retourné de haut en bas, comme un reflet dans l'eau : ce que l'un gagne, l'autre le perd. Deux formes à retenir, pas quatre.
:::

:::exemple ref=K05 kp=FIN-205.C4:quatre-positions pourquoi_apres=3 titre="Le vendeur, ligne par ligne"
Exemple fictif. Tu as vendu un put de prix d'exercice $75$ € pour $P = 3$ €. L'action finit à $60$ €. (Le prix d'un call s'écrit $C$ ; un chapitre plus ancien l'écrivait $c$.)
--- etape but="Le droit de l'acheteur" ---
$\max(75 - 60 ; 0) = 15$ €.
--- etape but="Ce que cela te fait" ---
Tu dois ces $15$ € : $-15$.
--- etape but="Avec la prime" ---
$3 - 15 = -12$ €. On additionne sans tenir compte du mois qui sépare les deux paiements : c'est l'habitude pour ces dessins.
:::

:::estompe ref=K06 kp=FIN-205.C4:quatre-positions montrer=1 parties=b,c titre="L'autre promesse : vendre"
Cette fois, la promesse porte sur une action que le vendeur n'a pas. Si on la lui réclame, il devra d'abord l'acheter, au prix du jour.
--- etape but="Le droit de l'acheteur" ---
$\max(100 - 88 ; 0) = 12$ €.
--- etape but="Le vendeur, prime comprise" ---
$2{,}50 - 12 = -9{,}50$ €.
--- etape but="Et plus haut encore" ---
$2{,}50 - (180 - 88) = -89{,}50$ €. À $300$ €, ce serait $-209{,}50$ €.
:::

:::piege ref=K08 kp=FIN-205.C4:quatre-positions confiance=oui titre="Du plus petit risque au plus grand"
Quatre contrats sur ton bureau. Les primes se ressemblent. Les catastrophes, non.
--- apres ---
Retiens l'ordre : l'acheteur risque sa prime, le vendeur du put risque presque le prix d'exercice, et le vendeur d'un call sans l'action risque une somme que personne ne peut écrire. On l'appelle **call nu** (*naked call*).
:::

:::recap refs=K07,P1 kp=FIN-205.C4:quatre-positions titre="Sans regarder"
:::

## Le prix de l'attente {#S2}

:::predire ref=K09 kp=FIN-205.C4:valeur-temps titre="Trois euros vingt de trop ?"
Tu sais dessiner une option le dernier jour. Mais elle s'achète et se vend tous les jours avant. Et là, son prix a quelque chose d'étrange.
--- apres ---
Ces $3{,}20$ € paient l'incertitude : le temps pendant lequel il peut encore se passer quelque chose. Tant qu'il en reste, le prix de l'option a deux étages.
:::

:::carte ref=K10 kp=FIN-205.C4:valeur-temps lire=def-valeur-temps figure=deux-etages titre="Deux étages dans un prix"
**Valeur intrinsèque** : ce que l'option rapporterait si l'échéance était maintenant, au moins $0$. **Valeur temps** : tout le reste du prix. À l'échéance, il n'y a plus d'étage du haut. Une option sans valeur intrinsèque n'est donc pas gratuite pour autant.
:::

:::estompe ref=K11 kp=FIN-205.C4:valeur-temps montrer=1 parties=b,c titre="Une semaine plus tard"
Une semaine a passé et l'action a perdu neuf euros. Démonte les deux nouveaux prix, étage par étage.
--- etape but="Le put, exercé ce matin" ---
$\max(75 - 71 ; 0) = 4$ €.
--- etape but="Ce qui reste au put" ---
$6{,}20 - 4 = 2{,}20$ € de valeur temps.
--- etape but="Le call, exercé ce matin" ---
$\max(71 - 75 ; 0) = 0$ € : ses $2{,}34$ € ne sont que du temps.
:::

:::piege ref=K12 kp=FIN-205.C4:valeur-temps confiance=oui titre="Un mois pour rien"
Tu paries sur l'éolien. Un mois plus tard, le cours n'a pas bougé d'un centime. Tu n'as donc rien gagné, rien perdu ?
--- apres ---
Une action peut attendre sans rien coûter. Une option, elle, fond. Il ne suffit pas d'avoir raison : il faut avoir raison **à temps**. Et le vendeur, lui, est payé pour cette attente.
:::

:::predire ref=K13 kp=FIN-205.C4:exercice titre="Deux boutons"
Sur l'écran, deux boutons côte à côte : « Exercer » et « Vendre l'option ». Le premier a l'air fait pour toi. Fais quand même les deux comptes.
--- apres ---
L'exercice ne donne que l'étage du bas. La revente donne les deux. Exercer tôt peut parfois se défendre, par exemple juste avant un dividende : un prochain module dira quand.
:::

:::carte ref=K14 kp=FIN-205.C4:exercice lire=def-exercice titre="Européenne, américaine : oublie la carte"
Une option **européenne** s'exerce seulement à l'échéance. Une option **américaine** s'exerce n'importe quel jour jusqu'à l'échéance. Le mot ne dit rien du pays. **Exercer**, c'est se servir du droit. Ce n'est pas la seule sortie.
:::

:::recap refs=K10,P2 kp=FIN-205.C4:valeur-temps titre="Sans regarder"
:::

## Assurer ce qu'on détient {#S3}

:::predire ref=K15 kp=FIN-205.C4:put-protection titre="Garder le haut, couper le bas"
Tu as une action, et les quatre positions sous la main. Il s'agit maintenant d'en choisir une et de la poser **par-dessus** l'action.
--- apres ---
Reste à savoir ce que cela coûte et ce que cela sauve. Plutôt qu'une formule, un curseur : promène le cours, et regarde les deux résultats.
:::

:::manipuler ref=K16 kp=FIN-205.C4:put-protection modele=fonction famille=option k=75 prime=8 x=100 x_min=40 x_max=110 x_pas=1 lettre=s sans=formule compare=affine compare_m=1 compare_p=-80 nom_a="action + put" nom_b="action seule" nom_x="cours final" nom_y="gain net" unite_x=€ unite_y=€ masquer=seuil,prime,k titre="Le plancher"
Descends le cours jusqu'à $40$ €, puis remonte. Où la courbe de l'investisseuse cesse-t-elle de tomber ? Où repasse-t-elle au-dessus de zéro ?
--- apres ---
Une action **plus** un put a la forme d'un call : plat, puis il monte. Aucun call dans l'affaire, pourtant. Ce n'est pas un hasard : le prochain chapitre en fera une égalité.
:::

:::exemple ref=K18 kp=FIN-205.C4:put-protection pourquoi_apres=2 titre="Pourquoi le plancher est plat"
Exemple fictif. Action payée $80$ €, put de prix d'exercice $75$ € payé $3$ € : $83$ € dépensés. Deux cas suffisent.
--- etape but="Si le cours finit sous 75 €" ---
L'action vaut $S_T$, le put $75 - S_T$. Ensemble : $75$ €.
--- etape but="Si le cours finit à 75 € ou plus" ---
L'action vaut $S_T$, le put $0$. Ensemble : $S_T$.
--- etape but="Les deux cas en une ligne" ---
Le plus grand des deux, moins la dépense : $\max(S_T ; 75) - 83$.
:::

:::carte ref=K17 kp=FIN-205.C4:put-protection lire=prop-put-protection figure=somme titre="Le put de protection"
Acheter un put sur l'action que l'on détient s'appelle un **put de protection** (*protective put*). Gain net à l'échéance : $\max(S_T ; K) - (S_0 + P)$. La figure montre l'addition, trait par trait. Lis-y le pire cas avant de répondre sur une autre action.
:::

:::piege ref=K19 kp=FIN-205.C4:put-protection confiance=oui titre="Une assurance tous les mois"
Un plancher à trois euros, cela semble donné. Pourquoi ne pas vivre protégé en permanence ? Estime d'abord, calcule ensuite.
--- apres ---
Pour rentrer dans ses frais, il faudrait que l'action prenne $45$ % en un an. Une protection n'est pas gratuite, elle se choisit : quel mois, quel plancher, quel prix. Les professionnels passent leur temps là-dessus.
:::

:::pont ref=K20 kp=FIN-205.C4:put-protection domaine=finance titre="Pour de vrai : dix-sept mois de chute"
Voici l'une des plus fortes baisses de la Bourse américaine. L'indice est réel, l'option est inventée : aucun put n'était vendu exactement ainsi.
--- apres ---
Quatre euros en ont sauvé presque quarante-trois. Mais personne ne savait, en octobre $2007$, que ce serait cette année-là. Et plus la peur monte, plus les puts coûtent cher : on ne s'assure pas facilement quand la maison brûle.
:::

:::recap refs=K17,K07,P3 kp=FIN-205.C4:put-protection titre="Sans regarder"
:::

## Vendre sa hausse {#S4}

:::predire ref=K21 kp=FIN-205.C4:call-couvert titre="Un revenu tombé du ciel"
Payer trois euros ne te plaît pas ? Renverse la situation. Tu détiens l'action, tu vends un call dessus : c'est toi qu'on paie. Puis l'éolien s'envole.
--- apres ---
Tu n'as pas perdu d'argent : tu as gagné $10{,}50$ €. Tu as vendu ta hausse, et l'acheteur l'a encaissée. L'action était à toi, donc tu l'as livrée sans courir l'acheter. Le risque du call nu a disparu.
:::

:::carte ref=K22 kp=FIN-205.C4:call-couvert lire=prop-call-couvert figure=call-couvert titre="Le call couvert"
Vendre un call sur l'action que l'on détient s'appelle un **call couvert** (*covered call*). Gain net à l'échéance : $\min(S_T ; K) - (S_0 - C)$, où $\min$ est le plus petit des deux. Plus la prime $C$ est haute, plus le trait monte. Le coude, lui, reste au prix d'exercice.
:::

:::estompe ref=K24 kp=FIN-205.C4:call-couvert montrer=1 parties=b,c titre="Trois cours, trois soirs"
La prime est encaissée dès le départ. Range-la tout de suite dans le prix d'achat, et le reste devient simple.
--- etape but="Le call n'est pas exercé" ---
$69 - (66 - 1{,}90) = 69 - 64{,}10 = 4{,}90$ €.
--- etape but="Le call est exercé : on livre à 72 €" ---
$72 - 64{,}10 = 7{,}90$ €.
--- etape but="Le seuil" ---
$S_T = 64{,}10$ € : la dépense nette.
:::

:::piege ref=K23 kp=FIN-205.C4:call-couvert confiance=oui titre="« Cette fois, je suis protégée »"
C'est ce que notre investisseuse a répondu à son frère, le jour où elle a encaissé la prime. Puis les mauvaises nouvelles sont arrivées.
--- apres ---
« Couvert » veut dire : je possède ce que j'ai promis de livrer. Pas : je suis à l'abri. Contre la baisse, la prime est un coussin de $2{,}50$ €. Le mot trompe chaque année beaucoup de débutants.
:::

:::classer ref=K25 kp=FIN-205.C4:call-couvert titre="Que dirais-tu à ces clients ?"
Exemple fictif. Tu ne donnes pas de conseil, tu fais le tri : quel dessin ressemble à ce que chacun demande ?
--- apres ---
Un plancher, un revenu, toute la hausse : on peut en avoir deux, jamais les trois. Quand une brochure promet les trois, cherche la page où l'on perd quelque chose.
:::

:::recap refs=K22,P4 kp=FIN-205.C4:call-couvert titre="Sans regarder"
:::

## Additionner des pentes {#S5}

:::manipuler ref=K26 kp=FIN-205.C4:pentes modele=secante f="(x + 88 - abs(x - 88))/2 - 77.5" a=85 a_min=50 a_max=105 a_pas=1 h=5 h_crans=1,5 x_min=45 x_max=115 sans=derivee,formule nom_x="cours final" nom_y="gain net" unite_x=€ unite_y=€ titre="Un euro de plus, et alors ?"
Voici le call couvert, en bleu. Règle l'écart $h$ sur $1$ €. Place le point $a$ à $75$ €, puis à $95$ €, et lis le taux d'accroissement : c'est la **pente**, ce que rapporte un euro de hausse.
--- apres ---
Un, puis zéro. Deux nombres, et tu as toute la forme : il monte, puis il s'arrête. Et si l'on pouvait reconnaître n'importe quel montage à ces deux nombres seulement ?
:::

:::carte ref=K27 kp=FIN-205.C4:pentes lire=def-pentes figure=pentes titre="La signature d'un montage"
**Signature** : la pente du gain net tout à gauche, puis tout à droite. Pour un montage, on additionne les signatures des contrats, une par contrat. La prime n'y entre pas : elle monte ou descend le trait, sans l'incliner.
:::

:::classer ref=K28 kp=FIN-205.C4:pentes titre="Qui se cache derrière ?"
Quatre montages déguisés. Additionne, puis démasque-les.
--- apres ---
Relis la deuxième ligne. Le call couvert, si rassurant, a la forme du **put vendu** : la promesse à trois euros du début, avec son pire cas immense. Même forme, même genre de risque.
:::

:::python kp=FIN-205.C4:pentes titre="Un montage, une somme"
```python
# put 75 et call 88 achetés, 5,50 € en tout
def call(s, k):
    return max(s - k, 0)

def put(s, k):
    return max(k - s, 0)

for s in [60, 80, 100]:
    print(s, put(s, 75) + call(s, 88) - 5.5)
```
```sortie
60 9.5
80 -5.5
100 6.5
```
:::

:::piege ref=K29 kp=FIN-205.C4:pentes confiance=oui titre="Le même dessin, à un cheveu près"
Deux pages de carnet, côte à côte. Les dessins se superposent presque. Mais l'un des deux passe au-dessus de l'autre, partout.
--- apres ---
Pourquoi vingt centimes ? La page 1 immobilise $83$ € pendant un mois, la page 2 seulement $8{,}20$ €. L'argent qui attend a un prix. Au prochain chapitre, tu calculeras ce que cet écart **doit** valoir, au centime.
:::

:::travail duree=15 titre="Ta page de carnet"
Prends une feuille. Sans regarder les figures, dessine six gains nets à l'échéance : call acheté, call vendu, put acheté, put vendu, put de protection, call couvert. Utilise les prix de l'éolienne : action $80$, put $75$ à $3$, call $88$ à $2{,}50$.
--- grille ---
- Chaque dessin porte son coude au bon prix d'exercice : $75$ pour les puts, $88$ pour les calls.
- Chaque morceau plat porte sa hauteur en euros, avec le signe.
- Chaque dessin porte le cours où le gain net est nul.
- Sous chaque dessin, tu as écrit la signature : pente à gauche, pente à droite.
:::

:::recap refs=K12,K27,P5 titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K30 kp=FIN-205.C4:call-couvert titre="À toi : ai-je bien fait de vendre ?"
« Votre client a vendu son call. Jusqu'à quel cours a-t-il eu raison ? » On te demande un intervalle, puis une phrase.
:::

:::carte ref=K31 kp=FIN-205.C4:pentes titre="À toi : fabrique une montagne"
« Dessinez-moi un gain qui monte, puis redescend, puis plus rien. Vous n'avez que des calls. » Prends une feuille.
:::

:::piege ref=K32 kp=FIN-205.C4:quatre-positions confiance=oui titre="À toi : dix-neuf fois sur vingt"
« Ma stratégie gagne dans quatre-vingt-quinze pour cent des cas. » L'examinateur attend ta question suivante, pas ton admiration.
:::

:::carte ref=K33 kp=FIN-205.C4:pentes titre="À toi : une protection presque offerte"
« Le put coûte trois euros. Elle n'en a sorti que cinquante centimes. Où est l'astuce ? »
:::

:::carte ref=K34 kp=FIN-205.C4:quatre-positions titre="À toi : la même idée, dix fois moins chère"
« Vous croyez à la hausse. Pourquoi payer quatre-vingts euros, quand huit suffisent ? » Deux cours finaux, deux réponses.
:::
