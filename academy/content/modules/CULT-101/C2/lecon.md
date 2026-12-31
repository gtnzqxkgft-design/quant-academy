## Le chat qui vole {#S1}

:::presentation
Une conclusion peut découler de ses raisons même quand tout est faux, et ne pas en découler même quand tout est vrai. Ce chapitre apprend à tester ce lien : dire « oui » aux raisons et « non » à la fin, retourner une règle dans le bon sens, vérifier là où elle peut casser, trouver le cas qui la casse.
:::

:::objectifs
- Dire si une conclusion est obligée, même quand elle déplaît.
- Retourner « si A, alors B » sans changer son sens.
- Choisir les deux cas qui testent une règle.
- Construire un contre-exemple, et savoir quand il ne prouve rien.
:::

## La conclusion suit-elle ? {#S2}

:::definition id=def-valide titre="Raisonnement valide"
Un raisonnement où l'on ne peut pas accepter les raisons et refuser la conclusion. Valide ne veut pas dire vrai : il faut encore que les raisons soient vraies.
:::

:::methode titre="Le test du « non »"
1. Accepter les raisons, même absurdes.
2. Essayer d'imaginer un monde où la conclusion est fausse.
3. Si ce monde existe, le lien est cassé. S'il est impossible, le lien tient.
:::

:::attention
Une conclusion vraie peut venir d'un mauvais raisonnement. Et si un raisonnement valide mène à une conclusion fausse, c'est qu'une de ses raisons est fausse.
:::

:::point id=P1 type=nombre reponse="1"
(1) « Mes chats sont tous noirs. Félix est mon chat. Donc Félix est noir. » (2) « Mes chats sont tous noirs. Félix est noir. Donc Félix est mon chat. » Dans combien de ces deux raisonnements la fin est-elle obligée ?
:::

## Le sens de la flèche {#S3}

:::propriete id=prop-contraposee titre="Quatre phrases, deux sens"
Règle de départ : si A, alors B.

- « Si pas B, alors pas A » dit **la même chose**.
- « Si B, alors A » dit **autre chose**.
- « Si pas A, alors pas B » dit **autre chose** aussi.
:::

:::definition id=def-necessaire titre="Nécessaire, suffisant"
A est suffisant pour B si « si A, alors B ». A est nécessaire à B si « si B, alors A ». Un billet est nécessaire pour entrer ; il ne suffit pas quand la salle est pleine.
:::

:::point id=P2 type=nombre reponse="55"
Dans un club, tous les membres sont majeurs. Ce soir, il y a 35 membres et 90 majeurs en tout. Combien de majeurs ne sont pas membres ?
:::

## Quelles cartes retourner ? {#S4}

:::exemple titre="Les quatre cartes de Wason"
On voit A, D, 4 et 7. Règle : s'il y a un A d'un côté, il y a un 4 de l'autre. Quelles cartes retourner ?

--- solution ---

Le A, qui doit cacher un 4. Et le 7, qui ne doit pas cacher un A. Le D et le 4 ne peuvent pas casser la règle. Peter Wason a inventé ce test en 1966 : dans la version abstraite, moins de 10 % des gens choisissent les bonnes cartes. Avec « si l'on boit de l'alcool, alors on a l'âge légal », la réussite est bien plus grande.
:::

:::methode titre="Tester une règle « si A, alors B »"
1. Vérifier les A : ont-ils bien B ?
2. Vérifier les « pas B » : cachent-ils un A ?
3. Laisser les autres. Ils peuvent confirmer, pas contredire.
:::

:::point id=P3 type=nombre reponse="2"
Règle : « si l'on conduit, alors on a un permis. » Quatre personnes : l'une conduit, l'une est passagère, l'une montre un permis, l'une n'en a pas. On ne voit que la moitié de chaque situation. Combien de personnes faut-il contrôler ?
:::

## Un seul cas suffit {#S5}

:::definition id=def-contre titre="Contre-exemple"
Un cas où le début de la règle est vrai et la fin fausse. Un seul suffit à casser « tous », « aucun » ou « à chaque fois ».
:::

:::attention
Un contre-exemple ne casse pas « souvent », « en moyenne » ou « plus de risque ». Un fumeur de 95 ans existe, et fumer raccourcit la vie de beaucoup d'autres.
:::

:::propriete id=prop-certains titre="« Tous » et « certains »"
Pour casser « tous les A sont B », il faut un A qui n'est pas B. Pour casser « certains A sont B », il faut examiner tous les A.
:::

:::point id=P4 type=nombre reponse="2"
« Tous les nombres premiers sont impairs. » Quel nombre casse cette phrase : 2, 7 ou 9 ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Cette méthode marche à chaque fois. Pourquoi hésiter ? »"
On cherche le mot qui peut casser, puis on demande le cas.

--- solution ---

« J'aimerais voir un cas où elle a été suivie et où cela n'a pas marché. S'il n'y en a aucun, je voudrais savoir combien de fois on a essayé : trois réussites sur trois et cinquante sur cinquante ne disent pas la même chose. Et j'aimerais savoir ce que sont devenus ceux qui ont arrêté en route. » On n'accuse personne. On demande la carte qui peut contredire.
:::

## Récapitulatif {#S7}

:::resume
- Valide : impossible de dire « oui » aux raisons et « non » à la fin.
- « Si A, alors B » dit la même chose que « si pas B, alors pas A ».
- Nécessaire n'est pas suffisant.
- On teste une règle avec un A et un « pas B ».
- Un cas casse « tous », pas « souvent ».
:::

:::references
- [stanovich-west-cartes] couvre : le test des quatre cartes et ses taux de réussite. En anglais.
- [mit-24-00] couvre : raisonnement et argument, en philosophie. En anglais.
:::
