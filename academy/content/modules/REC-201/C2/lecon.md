## Le milieu du tableau {#S1}

:::presentation
Un cas court ressemble à ceci : une page de chiffres, trente minutes, et quelqu'un qui attend une décision. Ce chapitre en joue deux. Bouquet final, qui tire des feux d'artifice, va manquer d'argent en plein été : quand, combien, et que faire ? Verrelune, une petite verrerie, veut emprunter pour un four neuf : accepte-t-on, et à quelle condition ? Les deux sociétés sont fictives. Tu apprendras à choisir trois chiffres, à tester une mauvaise année de tête, et à finir par une phrase que l'on peut signer.
:::

:::objectifs
- Trouver la semaine et le montant du point bas d'un compte.
- Chiffrer deux façons de le passer et dire qui doit les accepter.
- Choisir trois chiffres pour une demande de prêt, puis tester une année dure.
- Conclure en moins d'une minute : décision, condition, information qui manque.
:::

Hypothèses du chapitre : montants en milliers d'euros (k€), taxes comprises pour les comptes en banque ; $52$ semaines par an ; prêts remboursés par parts égales ; intérêts calculés sur ce qui reste dû en début d'année ; seule la première année est étudiée.

:::definition id=def-point-bas titre="Point bas"
Le **point bas** est le solde le plus faible de la période, avec sa semaine. S'il est négatif, il dit combien il faut trouver, et pour quand. Un tableau par semaine donne le point bas des **fins de semaine** : à l'intérieur d'une semaine, le compte peut descendre plus bas.
:::

:::exemple titre="Finir plus haut, et passer sous zéro"
Un marchand de glaces a $10$ k€. En trois semaines, il entre $5$, $4$ puis $30$, et il sort $8$, $16$ puis $9$. Passe-t-il l'été sans aide ?

--- solution ---

1. Semaine 1 : $10 + 5 - 8 = 7$.
2. Semaine 2 : $7 + 4 - 16 = -5$.
3. Semaine 3 : $-5 + 30 - 9 = 16$.
4. Il finit plus haut qu'il n'a commencé. Il lui manque pourtant $5$ k€ à la fin de la semaine 2.
:::

:::point id=P1 type=nombre reponse="21" unite="k€"
Exemple fictif. Soldes prévus en fin de semaine, en k€ : $12$ ; $3$ ; $-14$ ; $-21$ ; $6$. Une seule somme peut être trouvée, dès la deuxième semaine. De combien doit-elle être, au moins, pour qu'aucune semaine ne finisse sous zéro ?
:::

## Quatre façons de passer le creux {#S2}

Il y a quatre familles de solutions, et chacune dépend de quelqu'un.

- **Encaisser plus tôt** : un acompte, une facture envoyée le jour même. Le client doit accepter.
- **Payer plus tard** : un délai. Le fournisseur doit accepter.
- **Emprunter** : un découvert autorisé. La banque doit accepter.
- **Dépenser moins** : reporter un achat. La société décide seule, tant que rien n'est commandé.

Un acompte ou un délai **déplace** l'argent ; il n'en crée pas. Refais les soldes après chaque idée.

:::exemple titre="Le prix de quelques semaines"
Une société sera à découvert de $20$ k€ pendant trois semaines. La banque prend $10{,}4$ % par an, sans commission. Combien paie-t-elle ?

--- solution ---

1. Taux d'une semaine : $10{,}4 / 52 = 0{,}2$ %.
2. Une semaine : $20\,000 \times 0{,}2\ \% = 40$ €.
3. Trois semaines : $120$ €.
4. Une remise de $2$ % accordée à un client qui paie $20$ k€ trois semaines plus tôt coûterait $400$ €. Le « petit » taux est le plus cher, parce qu'il se paie en entier.
:::

:::finance faits="delai_paiement_defaut_jours,delai_paiement_max_jours"
**Payer plus tard, mais pas quand on veut.** En France, entre professionnels, quand le contrat ne dit rien, une facture se paie dans les $30$ jours après la réception de la marchandise. Le contrat peut aller plus loin, en général jusqu'à $60$ jours après la date de la facture. Au-delà, demander un délai revient à demander au fournisseur d'accepter un retard. Certains secteurs ont leurs propres règles.
:::

:::point id=P2 type=nombre reponse="126" unite="€"
Exemple fictif. Un compte reste à découvert de $18$ k€ pendant quatre semaines. La banque prend $9{,}1$ % par an, sans commission. Combien d'intérêts, en euros ? Compte $52$ semaines.
:::

## Trois chiffres, pas douze {#S3}

Une banque à qui l'on demande un prêt se pose d'abord trois questions. La société peut-elle payer cette année ? Et si l'année est mauvaise ? Doit-elle déjà beaucoup ? Pour un cas de trente minutes, un chiffre par question suffit.

:::definition id=def-disponible titre="Argent disponible pour la dette"
L'**argent disponible pour la dette** est ce qui reste de l'excédent brut d'exploitation (EBE) quand l'impôt, la hausse du BFR et les investissements sont payés :

**disponible = EBE − impôt − hausse du BFR − investissements**

Le BFR est l'argent immobilisé dans les stocks et les factures des clients, moins ce que l'on doit encore aux fournisseurs.

Les intérêts servent à calculer l'impôt. Ils ne sont pas retirés ici : ils font partie de ce qu'il faudra payer.
:::

:::definition id=def-couverture titre="Couverture"
La **couverture** compare l'argent disponible aux échéances de l'année, capital **et** intérêts :

$$\text{couverture} = \frac{\text{disponible}}{\text{capital de l'année} + \text{intérêts}}$$

À $1$ fois, tout l'argent disponible part à la banque. Sous $1$, il manque quelque chose cette année-là. Ce qu'une banque exige au-dessus de $1$ dépend de la banque, du secteur et du dossier.
:::

:::exemple titre="Verrelune : l'année normale, puis l'année dure"
En k€ : EBE $480$, amortissements $180$, ancien prêt $400$ (remboursé $100$ par an), intérêts déjà en cours $40$, nouveau prêt $600$ sur cinq ans à $4{,}5$ %, hausse du BFR $50$, autres investissements $60$, caisse $150$. L'amortissement du nouveau four est ignoré. Que devient l'argent disponible si l'EBE perd $100$ ?

--- solution ---

1. Intérêts : $40 + 27 = 67$. Impôt : $(480 - 180 - 67) \times 25\ \% = 58{,}25$.
2. Disponible : $480 - 58{,}25 - 50 - 60 = 311{,}75$. À payer : $100 + 120 + 67 = 287$. Couverture : $1{,}09$ fois.
3. L'EBE perd $100$, l'impôt baisse de $25$ : le disponible perd $75$ et tombe à $236{,}75$.
4. Il manque $287 - 236{,}75 = 50{,}25$. Au même rythme, la caisse de $150$ paie deux années dures, pas trois.
:::

:::attention
« Trois quarts de la perte » n'est vrai que si la société reste bénéficiaire. Si elle payait $15$ d'impôt et passe en perte, elle n'économise que $15$ cette année-là.
:::

:::finance faits="is_taux_normal_pct"
**D'où viennent les $25$ %.** Le taux normal de l'impôt sur les sociétés est de $25$ % en France. Dans ce chapitre, on suppose que l'impôt est payé l'année même et que toutes les charges le réduisent.
:::

:::point id=P3 type=nombre reponse="1.2" unite="fois"
Exemple fictif, en k€. Une société dispose de $198$ pour sa dette. Elle doit rembourser $140$ de capital et payer $25$ d'intérêts dans l'année. Quelle est sa couverture, en fois ?
:::

## La page de la minute 24 {#S4}

Un partage possible de trente minutes : lire $4$, choisir $3$, calculer $12$, tester $5$, écrire $6$. C'est un avis d'auteurs. En retard, on abandonne un calcul, pas la décision.

:::definition id=def-condition titre="Condition"
Une **condition** est une phrase qui engage la société, et que l'on peut vérifier par **oui ou non**, à une date connue, avec un document. « Une bonne activité » n'en est pas une. « La caisse finit chaque mois à $50$ k€ ou plus » en est une.
:::

:::exemple titre="La conclusion de Verrelune, en cinq phrases"
Sur sept ans au lieu de cinq, la couverture passe à $1{,}23$ fois et il ne manque plus que $16$ k€ dans une année dure. Comment conclure ?

--- solution ---

1. Décision : « D'accord pour 600, sur sept ans et non sur cinq. »
2. Preuve : « À cette durée, l'activité paie 1,23 fois les échéances. »
3. Année dure : « Il manque 16, et la caisse en a 150. »
4. Condition : « La caisse doit finir chaque mois à 50 ou plus. »
5. Ce qui manque : « Je n'ai pas ses soldes de l'été. 150, c'est un seul jour. »
:::

:::point id=P4 type=ensemble forme=numeros reponse="{1 ; 3}"
Lesquelles de ces phrases sont des conditions que l'on peut vérifier ?

1. « Aucun dividende n'est versé cette année. »
2. « La direction reste prudente dans ses dépenses. »
3. « Le premier client confirme sa commande par écrit avant le 15 mars. »
4. « L'activité garde un bon niveau. »

Écris les numéros.
:::

## Comme en entretien {#S5}

Trois relances possibles, et le geste qui y répond.

- « Le client paiera plus tard. » Retire la somme des semaines concernées, puis regarde la **durée** du trou autant que sa profondeur.
- « Et si tout part avant d'entrer ? » Solde du lundi, moins toutes les sorties de la semaine.
- « La couverture passe sous 1 : vous refusez ? » Dis combien il manque, qui peut le payer, et ce que l'on peut changer dans le prêt.

:::resume
- Le début et la fin d'un compte ne disent rien du milieu : on cherche le point bas et sa semaine.
- Un taux se compare avec sa durée. Une remise se paie en entier, un découvert à la semaine.
- Une solution compte quand la personne qui doit l'accepter a dit oui.
- Trois chiffres : couverture, couverture après un choc, dette sur EBE.
- EBE en baisse : le disponible perd les trois quarts, tant qu'il reste un bénéfice à taxer.
- Décision, preuve, année dure, condition, information qui manque : moins d'une minute.
:::

:::references
- [mi-corporate-banking] couvre : les familles de questions posées pour des postes de banque d'entreprise ; site en anglais qui vend des formations et parle surtout des États-Unis.
- [vernimmen-quiz] couvre : des séries de questions de finance corrigées, en français, pour s'entraîner à répondre vite.
:::
