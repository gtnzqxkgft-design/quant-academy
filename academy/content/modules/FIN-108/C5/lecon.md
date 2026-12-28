## Neuf heures, de l'argent long {#S1}

:::presentation
Une journée dans une salle des marchés, dix appels, dix métiers. Aucun client ne dit « je voudrais une option ». Il dit : « Je veux connaître mon prix, et pouvoir partir. » Ce chapitre t'apprend à traduire. À la fin, tu auras une page de dix lignes : une phrase, un dessin, une perte possible. C'est la page à relire avant un entretien.
:::

:::objectifs
- Associer dix besoins à dix produits, à partir de la phrase d'un client.
- Dire pour chacun ce que l'on peut perdre, et qui le perd.
- Distinguer un droit d'une obligation, et un swap de taux d'un swap de change.
- Calculer le résultat d'une option, d'un swap ou d'une pension dans un cas simple.
:::

Tous les clients et tous les montants sont inventés. Les contrats sont simplifiés : les vrais ont des dizaines de clauses, qui varient d'une banque à l'autre. Sauf mention, il n'y a ni frais ni impôt.

Les dessins du chapitre utilisent un seul code. Une flèche vers le haut : le client reçoit. Vers le bas : il donne. Trait plein : fixé à la signature. Pointillé : dépend de la suite. Le swap de taux a son propre dessin, avec trois boîtes : chaque flèche va de celui qui paie à celui qui reçoit.

:::definition id=def-financer titre="Action, obligation, ETF"
- **Action** : une part d'une société. Elle donne une part des bénéfices, s'ils sont distribués, et une voix. Rien n'est promis, et aucune date de remboursement n'est prévue. Dans une société par actions, l'actionnaire ne risque que sa mise.
- **Obligation** : un morceau de prêt, revendable. L'emprunteur paie des intérêts et rembourse à des dates fixes.
- **ETF** (*exchange-traded fund*) : un fonds coté en bourse. Celui dont on parle ici copie tout un marché, moins ses frais.

Quand une société endettée ferme et que tout ce qu'elle possède est vendu, les prêteurs sont servis avant les actionnaires.
:::

:::propriete id=prop-coude titre="Le plafond et le coude"
Une société doit $D$ et rien d'autre. Tout ce qu'elle possède est vendu au prix $v$, sans frais. Les prêteurs reçoivent $\min(v\,;\,D)$, les actionnaires $\max(v - D\,;\,0)$.
:::

:::demonstration de=prop-coude
Si $v < D$, les prêteurs prennent tout, soit $v$, et il ne reste rien. Si $v \geq D$, ils prennent $D$ et il reste $v - D$. Les deux parts font toujours $v$. Un actionnaire ne descend pas sous zéro : c'est la société qui a emprunté, pas lui.
:::

:::exemple titre="La même société, deux prix"
Exemple fictif. Une société de remontées mécaniques doit $36$ M€. Que reçoit chacun si tout est vendu $52$ M€ ? Et $29$ M€ ?

--- solution ---

1. À $52$ : les prêteurs ont $36$, les actionnaires $52 - 36 = 16$ M€.
2. À $29$ : les prêteurs ont $29$ et perdent $7$. Les actionnaires ont zéro.
3. Si le prix passe de $52$ à $60$, seuls les actionnaires y gagnent. S'il passe de $29$ à $33$, seuls les prêteurs y gagnent.
:::

**Ce que l'on peut perdre.** Avec une action, toute sa mise. Avec une obligation, une partie ou tout si l'emprunteur ne paie plus ; et une partie si on la revend après une hausse des taux, car son prix a baissé. Avec un ETF, autant que le marché copié : il n'y a pas de plancher.

:::point id=P1 type=nombre reponse="9" unite="M€"
Exemple fictif. Une société doit $28$ M€ à ses prêteurs, et rien d'autre. Elle ferme, et tout ce qu'elle possède est vendu $19$ M€, sans frais. Combien ses prêteurs perdent-ils, en M€ ?
:::

## Fixer un prix {#S2}

:::definition id=def-fixer titre="Contrat à terme et future"
- **Contrat à terme** (*forward*) : la promesse, signée avec sa banque, de faire plus tard un échange à un prix fixé aujourd'hui. Montant et date sur mesure. Rien à verser le premier jour.
- ***Future*** : la même promesse, standard, négociée en bourse. Chaque soir, le gain ou la perte du jour est versé. À la fin, on paie le prix du jour : les versements ont déjà réglé l'écart avec le prix fixé.

Dans les deux cas, on est **obligé** de faire l'échange.
:::

:::propriete id=prop-marge titre="Les versements d'un future"
On a acheté $q$ tonnes au prix $p_0$. Le soir numéro $k$, le cours est $p_k$. Le versement du soir est $q\,(p_k - p_{k-1})$ : positif si l'on reçoit. Après $n$ soirs, le total vaut $q\,(p_n - p_0)$.
:::

:::demonstration de=prop-marge
On additionne : $(p_1 - p_0) + (p_2 - p_1) + \dots + (p_n - p_{n-1})$. Chaque cours intermédiaire apparaît une fois avec $+$ et une fois avec $-$. Il reste $p_n - p_0$. On parle d'une somme en cascade.
:::

:::exemple titre="Deux soirs, puis la fin"
Exemple fictif. On a acheté des *futures* sur $80$ tonnes à $8\,600$ dollars. Les deux soirs suivants, le cours est de $8\,540$, puis $8\,580$. À la fin, on achète le métal au prix du jour, $8\,580$. Combien coûte la tonne ?

--- solution ---

1. Premier soir : $80 \times (8\,540 - 8\,600) = -4\,800$ dollars.
2. Deuxième soir : $80 \times (8\,580 - 8\,540) = 3\,200$ dollars.
3. Total : $-1\,600$ dollars, soit $20$ dollars par tonne à payer.
4. La tonne revient à $8\,580 + 20 = 8\,600$ dollars : le prix fixé.
:::

:::attention
Les versements et l'économie sur le métal se compensent, mais pas le même jour. Les versements sortent chaque soir, l'économie arrive à la fin. Une société bien couverte peut donc manquer d'argent. La bourse demande aussi un dépôt de départ, laissé de côté ici.
:::

**Ce que l'on peut perdre.** Avec les deux : un meilleur prix, si le cours tourne du bon côté après la signature. Avec le terme, en plus, son prix fixé si la banque fait défaut. Avec le *future* : de l'argent disponible, chaque soir de baisse, et un peu de précision, car les quantités et les dates standard ne collent pas exactement au besoin.

:::point id=P2 type=nombre reponse="-3500" unite="$"
Exemple fictif. Une fonderie a acheté des *futures* sur $50$ tonnes à $8\,700$ dollars la tonne. Le premier soir, le cours est de $8\,760$, le deuxième de $8\,690$. Quel versement passe sur son compte le **deuxième** soir, en dollars ? Écris un $-$ si elle paie.
:::

## Le droit de dire non {#S3}

:::definition id=def-option titre="L'option"
Une **option** donne le **droit**, sans l'obligation, de faire un échange à un prix fixé, à une date donnée. L'acheteur paie ce droit tout de suite : c'est la **prime**, que le vendeur garde dans tous les cas. À la date, l'acheteur choisit. Le vendeur, lui, doit suivre.
:::

:::propriete id=prop-option titre="Le gain de l'acheteur"
Le droit d'acheter à $k$, payé $p$, rapporte à la date $\max(x - k\,;\,0) - p$, où $x$ est le cours du jour. L'acheteur perd au plus $p$, gagne au-dessus de $k + p$, et fait mieux que l'obligation d'acheter à $k$ dès que $x < k - p$. On néglige ici les intérêts que la prime aurait rapportés.
:::

:::demonstration de=prop-option
Si $x \leq k$, il n'utilise pas son droit et perd $p$. Si $x > k$, il gagne $x - k - p$, positif quand $x > k + p$. L'obligation rapporte $x - k$, positif ou négatif. À droite de $k$, elle fait mieux de $p$. À gauche, l'option fait mieux quand $-p > x - k$, donc quand $x < k - p$.
:::

:::exemple titre="Un droit, trois fins possibles"
Exemple fictif. Un aquarium achètera peut-être des bassins américains, pour $540\,000$ dollars. Il paie $8\,000$ € le droit d'acheter ces dollars à $1{,}08$ dollar pour un euro. Que dépense-t-il si l'achat a lieu avec l'euro à $1{,}00$ ? Avec l'euro à $1{,}20$ ? Et si l'achat est annulé, l'euro valant $1{,}20$ ?

--- solution ---

1. À $1{,}00$ : le guichet coûterait $540\,000$ €, le droit $540\,000 / 1{,}08 = 500\,000$ €. Il l'utilise : $508\,000$ € en tout.
2. À $1{,}20$ : le guichet coûte $450\,000$ €. Il laisse le droit s'éteindre : $458\,000$ € en tout.
3. Achat annulé : acheter à $1{,}08$ des dollars qui se revendent $1{,}20$ n'a aucun intérêt. Il perd la prime, $8\,000$ €. Avec un contrat à terme, il aurait perdu $500\,000 - 450\,000 = 50\,000$ €.
:::

Voici les quatre fins possibles pour Grimpelune, qui attend $1\,120\,000$ dollars, avec un cours fixé à $1{,}12$ et une prime de $18\,000$ €. Si l'appel d'offres est perdu et que le droit rapporte, elle l'utilise quand même : elle achète des dollars au guichet et les livre.

```python
montant, k, prime = 1_120_000, 1.12, 18_000
for gagne in (True, False):
    for x in (1.05, 1.20):
        guichet = montant / x          # ce que valent les dollars ce jour-la
        fixe = montant / k             # ce que donne le cours fixe
        if gagne:
            terme, option = fixe, max(fixe, guichet) - prime
        else:
            terme, option = fixe - guichet, max(fixe - guichet, 0) - prime
        print("gagné" if gagne else "perdu", x, round(terme), round(option))
```

```sortie
gagné 1.05 1000000 1048667
gagné 1.2 1000000 982000
perdu 1.05 -66667 -18000
perdu 1.2 66667 48667
```

:::attention
« L'option limite la perte à la prime » n'est vrai que pour celui qui l'**achète**, et sur l'option seule. Le vendeur peut perdre bien davantage que la prime qu'il a touchée.
:::

**Le coude, encore.** $\max(x - k\,;\,0)$ et $\max(v - D\,;\,0)$ sont la même fonction. Quand toute la dette d'une société est à rembourser à une même date, ses actionnaires détiennent donc une sorte d'option sur elle : ils peuvent la « racheter » à ses prêteurs en payant $D$, ou la leur laisser.

:::point id=P3 type=nombre reponse="282000" unite="€" tolerance="1"
Exemple fictif. Un musée doit payer $330\,000$ dollars dans deux mois. Il a payé $7\,000$ € le droit de les acheter à $1{,}10$ dollar pour un euro. À la date, l'euro vaut $1{,}20$ dollar. Combien ses dollars lui coûtent-ils en tout, prime comprise, en euros ?
:::

## Échanger, puis rendre {#S4}

:::definition id=def-swap-taux titre="Le swap de taux"
Un **swap de taux** est un échange d'intérêts entre deux parties, calculés sur une même somme qui, elle, ne change pas de mains. L'une paie un taux fixe, l'autre un taux variable, par exemple l'**Euribor** : un taux de référence entre banques, qui bouge et auquel un prêteur ajoute sa marge. On ne verse souvent que la différence.

L'emprunteur garde son prêt : le swap est un second contrat, à côté.
:::

:::propriete id=prop-swap titre="Le taux payé en tout"
Un prêt coûte l'Euribor plus $m$, en %. Un swap fait payer $f$ et recevoir l'Euribor, sur la même somme, aux mêmes dates et avec le même Euribor. En tout, on paie $m + f$, quel que soit l'Euribor.
:::

:::demonstration de=prop-swap
Soit $e$ l'Euribor. On paie $e + m$ au prêteur, puis $f - e$ à la banque du swap. La somme vaut $e + m + f - e = m + f$.
:::

:::exemple titre="Une piscine et ses intérêts"
Exemple fictif. Un parc aquatique doit $9$ M€ à l'Euribor plus $1{,}3$ %. Il signe un swap à $2{,}7$ % fixe. Que paie-t-il l'année où l'Euribor vaut $3{,}2$ % ?

--- solution ---

1. Au prêteur : $9\,000\,000 \times 4{,}5\,\% = 405\,000$ €.
2. Swap : il reçoit $3{,}2$ % et paie $2{,}7$ %, donc $9\,000\,000 \times 0{,}5\,\% = 45\,000$ € à recevoir.
3. En tout : $360\,000$ €, soit $4{,}0$ % de $9$ M€. C'est bien $1{,}3 + 2{,}7$.
:::

:::attention
Un swap de taux ne fait pas baisser la facture, il la rend connue. Si l'Euribor tombe, on paiera plus que ses concurrents. Et si l'on rembourse le prêt en avance, le swap continue : il faut l'arrêter aussi, à un prix qui dépend du marché ce jour-là.
:::

:::definition id=def-swap-change titre="Le swap de change"
Un **swap de change** réunit deux échanges signés le même jour. Aujourd'hui, une monnaie contre une autre. Plus tard, l'échange inverse, à un cours déjà fixé. Ici, les sommes elles-mêmes changent de mains, à l'aller et au retour.
:::

:::exemple titre="Trois mois de dollars"
Exemple fictif. Un groupe donne $3$ M€ et reçoit $3\,240\,000$ dollars. Le retour, dans trois mois, est écrit à $1{,}0854$ dollar pour un euro. Combien de dollars rend-il ? Que se passe-t-il si l'euro vaut $1{,}15$ ce jour-là ?

--- solution ---

1. Il rend $3\,000\,000 \times 1{,}0854 = 3\,256\,200$ dollars et reprend ses $3$ M€.
2. Avec l'euro à $1{,}15$, il rend la même somme. Le cours du jour n'intervient pas.
3. Les $16\,200$ dollars d'écart viennent des taux d'intérêt, différents dans les deux monnaies.
:::

**Ce que l'on peut perdre.** Avec le swap de taux : la baisse des taux, dont on ne profite plus. Avec le swap de change : un cours du jour plus favorable au retour. Avec les deux : le contrat, si l'autre partie fait défaut.

:::point id=P4 type=nombre reponse="123000" unite="€" tolerance="1"
Exemple fictif. Un club de voile doit $3$ M€ à l'Euribor plus $1{,}6$ %. Un swap de taux sur $3$ M€, aux mêmes dates, lui fait payer $2{,}5$ % fixe et recevoir l'Euribor. L'Euribor vaut $3{,}1$ %. Combien paie-t-il en tout sur une année ronde, en euros ?
:::

## Contre une garantie {#S5}

:::definition id=def-pension titre="La pension livrée"
Dans une **pension livrée** (*repo*), une partie cède des titres contre de l'argent et s'engage à les reprendre à une date fixée, un peu plus cher. En droit, c'est une vente suivie d'un rachat. En pratique, c'est un prêt avec une garantie : l'écart de prix joue le rôle des intérêts.

La **décote** (*haircut*) est la part de la valeur des titres que le prêteur ne prête pas.

$$\text{somme prêtée} = \text{valeur des titres} \times (1 - \text{décote})$$
:::

:::exemple titre="Sept jours, puis un défaut"
Exemple fictif. Un assureur cède $5$ M€ de titres, décote $2$ %, pour $7$ jours à $2{,}4$ %, base $360$. Que reçoit-il ? Que rend-il ? Et s'il ne rend rien, alors que les titres ont perdu $1$ % ?

--- solution ---

1. Il reçoit $5 \times 0{,}98 = 4{,}9$ M€.
2. Intérêts : $4\,900\,000 \times 0{,}024 \times \dfrac{7}{360} \approx 2\,287$ €. Il rend $4\,902\,287$ €.
3. En cas de défaut, la banque vend les titres $4{,}95$ M€. Elle récupère tout. La décote a servi.
:::

:::attention
Garanti ne veut pas dire sans risque. Le prêteur perd si l'emprunteur fait défaut **et** si les titres ont baissé plus que la décote. La décote dépend du titre : petite pour des titres d'État, parfois nulle entre banques, plus grande pour des titres risqués. Pour limiter sa perte, le prêteur réclame une rallonge, en titres ou en argent, quand le prix de la garantie baisse. C'est alors l'emprunteur qui doit la trouver, vite.
:::

:::definition id=def-credoc titre="Le crédit documentaire"
Dans un **crédit documentaire** (*letter of credit*), la banque de l'acheteur s'engage à payer le vendeur s'il présente à temps des **documents conformes** : facture, preuve d'expédition, et ce que le contrat prévoit. Souvent, une seconde banque, dans le pays du vendeur, reçoit et transmet les documents.
:::

L'ordre compte. La vente est signée, la banque s'engage, le vendeur expédie, remet ses documents, la banque les contrôle, puis paie. L'engagement vient avant l'expédition : c'est ce qui permet au vendeur de laisser partir sa marchandise.

**Ce que l'on peut perdre.** Le vendeur, son paiement, si un document n'est pas conforme. L'acheteur, la qualité attendue, car la banque contrôle des papiers et non la marchandise. Les deux, des commissions. La fraude prouvée est un cas à part, qui dépend du droit applicable.

:::point id=P5 type=nombre reponse="2401800" unite="€" tolerance="1"
Exemple fictif. Une mutuelle cède pour $2{,}5$ M€ de titres en pension livrée, pour $10$ jours. La décote est de $4$ %, le taux de $2{,}7$ % par an, base $360$. Combien d'euros rend-elle au bout des $10$ jours ?
:::

## Dix-huit heures, la page de dix lignes {#S6}

Refais la page de mémoire avant de lire celle-ci. Ce qui manque te dit quoi revoir.

1. **Action** : « Je n'ai pas encore de recettes. » L'investisseur peut perdre toute sa mise. Les fondateurs cèdent une part des bénéfices et du pouvoir.
2. **Obligation** : « J'ai des recettes sûres et il me faut beaucoup d'argent, longtemps. » Le prêteur perd si l'emprunteur fait défaut, ou s'il revend après une hausse des taux.
3. **ETF** : « Je place pour longtemps, sans choisir. » On peut perdre autant que le marché.
4. **Contrat à terme** : « Je dois des dollars, c'est signé. » On peut manquer un meilleur cours, ou perdre sa protection si la banque fait défaut.
5. ***Future*** : « Je veux un prix fixé en bourse. » Même regret possible, et des versements chaque soir.
6. **Option** : « Je veux un prix, et pouvoir partir. » L'acheteur perd au plus la prime. Le vendeur, bien davantage.
7. **Swap de taux** : « Mon taux variable m'empêche de dormir. » On ne profite plus des baisses.
8. **Swap de change** : « Il me faut des dollars, pour un mois. » On rend au cours fixé, même si celui du jour est meilleur.
9. **Pension livrée** : « J'ai des titres, il me faut de l'argent une semaine. » Le prêteur perd si deux malheurs arrivent ensemble. L'emprunteur peut devoir une rallonge.
10. **Crédit documentaire** : « Je vends à un inconnu, très loin. » Un papier non conforme, et la banque peut refuser de payer.

:::finance sans_donnees="Repères de métier, sans montant : organisation habituelle d'une banque, variable d'un établissement à l'autre."
Dans une banque, ces produits ne sont pas vendus par une seule personne. Les crédits documentaires relèvent souvent d'une équipe de financement du commerce. Les nouvelles obligations passent par une équipe de marchés de capitaux de dette (*debt capital markets*). Les changes, les taux et les options se négocient en salle des marchés. En entretien, dire quelle équipe s'occupe de quoi montre que tu sais où tu postules.
:::

## Comme en entretien {#S7}

:::exemple titre="« Terme ou option ? »"
Un exportateur a envoyé une offre à un client américain : un prix en dollars, garanti pendant trois mois. Le client répondra oui ou non.

--- solution ---

**Comment y penser** : l'exportateur a déjà donné une option, sans le savoir. Le client peut dire oui ou non, lui non. Un terme le rendrait doublement engagé : envers le client et envers la banque.

**À voix haute** : « Tant que le client peut refuser, je préfère une option. La prime se compare à la marge de la vente, et elle peut entrer dans le prix. Dès que le client signe, le terme redevient le plus simple. »
:::

:::exemple titre="« À quoi sert une pension livrée ? »"
La question tombe souvent avec un seul mot : *repo*.

--- solution ---

**Comment y penser** : un besoin, un échange, une garantie, une perte possible. Quatre morceaux, une phrase chacun.

**À voix haute** : « C'est un prêt court, contre des titres. Celui qui a des obligations et pas d'argent les cède, puis les reprend un peu plus cher. Le prêteur prête moins que la valeur des titres, c'est la décote. Il perd si l'emprunteur fait défaut et que les titres ont baissé plus que cette décote. »
:::

:::resume
- Un client dit un besoin, pas un produit : traduis.
- Terme et *future* obligent. L'option donne un droit, et ce droit se paie d'avance.
- Le terme se règle à la fin. Le *future* se règle chaque soir : on peut être couvert et à court d'argent.
- Swap de taux : des intérêts seulement. Swap de change : les sommes elles-mêmes, aller et retour.
- Une garantie protège tant qu'elle vaut plus que le prêt.
- Une banque paie un crédit documentaire sur des papiers, pas sur la marchandise.
- La courbe d'un actionnaire et celle d'une option ont le même coude.
:::

:::references
- [hull-options] couvre : contrats à terme, *futures* et versements quotidiens, options, swaps.
- [openstax-finance] couvre : actions, obligations et fonds cotés.
- [trade-gov-paiement] couvre : crédit documentaire et autres moyens de paiement à l'export (en anglais).
:::
