## Ce qu'elle vend, à qui et comment elle est payée {#S1}

:::presentation
Avant de juger la rentabilité d'une entreprise ou de prêter de l'argent à son dirigeant, on commence par une description simple : qu'est-ce qu'elle vend, à qui, et comment est-elle payée ? Cette description s'appelle son modèle économique. Puis on regarde comment ses coûts se comportent quand les ventes bougent. Tu vas apprendre à rédiger ce portrait en phrases vérifiables, à calculer les marges et le seuil de rentabilité, et à prévoir l'effet d'une baisse du chiffre d'affaires sur le résultat.
:::

:::objectifs
- Décrire en quelques phrases vérifiables ce qu'une entreprise vend, à qui et comment elle est payée.
- Séparer coûts fixes et variables, et calculer la marge sur coûts variables et le seuil de rentabilité.
- Calculer le levier opérationnel et en déduire l'effet d'une variation du chiffre d'affaires sur le résultat d'exploitation.
:::

Toutes les entreprises de ce chapitre sont fictives. Les montants sont exprimés en euros ou en milliers d'euros, notés k€ : $180$ k€ représentent $180\,000$ €. Sauf mention contraire, les prix sont hors taxes et on raisonne sur une période et une plage d'activité données.

:::definition id=def-modele titre="Modèle économique"
Le **modèle économique** d'une entreprise décrit, de façon factuelle et vérifiable :

- **ce qu'elle vend** : un bien ou un service précis, pour un usage précis ;
- **à qui** : quel client l'achète, en distinguant souvent l'utilisateur de la personne ou de l'organisation qui paie ;
- **comment elle est payée** : à quel prix, à quel moment (à la commande, à la livraison, par abonnement ou à crédit) et sous quelle forme contractuelle.
:::

Dans la chaîne qui va de la fabrication au client final, plusieurs rôles coexistent. Un grossiste achète à un fabricant et revend aux détaillants ; le fabricant vend au grossiste, même si l'utilisateur final est un particulier. Une entreprise de logiciels peut faire utiliser son outil par des salariés tout en faisant payer leur employeur. Confondre l'utilisateur et le payeur conduit à raconter une histoire commerciale au lieu de décrire le modèle économique.

:::propriete id=prop-ca titre="Le chiffre d'affaires se construit par ligne de vente"
Sur une période donnée, le **chiffre d'affaires** hors taxes est la somme, pour chaque ligne de produits ou services, du prix unitaire hors taxes multiplié par la quantité vendue :
$$\text{CA} = \sum_i p_i \times q_i$$
où $p_i$ est le prix unitaire de la ligne $i$ et $q_i$ la quantité vendue de cette ligne pendant la période.
:::

:::demonstration de=prop-ca
**Idée.** Chaque ligne de facture relie une quantité à un prix unitaire ; le total des ventes additionne ces lignes.

1. Pour une ligne donnée, le montant vendu vaut $\text{prix unitaire} \times \text{quantité vendue}$ : un prix unique s'applique à chaque unité de cette ligne.
2. Les lignes distinctes peuvent avoir des prix différents : on additionne donc les montants obtenus pour chaque ligne, et non les quantités brutes multipliées par un seul prix.
3. Pour parler de la période réelle et non d'une intention, on retient les ventes réalisées sur cette période, mesurées à la date de livraison du bien ou du service.
:::

:::exemple titre="Deux gammes de meubles"
Un menuisier (exemple fictif) vend $25$ tables à $120$ € pièce et $40$ chaises à $45$ € pièce pendant un trimestre. Quel est son chiffre d'affaires trimestriel hors taxes ?

--- solution ---

1. Montant des ventes de tables : $25 \times 120 = 3\,000$ €.
2. Montant des ventes de chaises : $40 \times 45 = 1\,800$ €.
3. Chiffre d'affaires trimestriel : $3\,000 + 1\,800 = 4\,800$ €.
:::

:::attention
Un chiffre d'affaires en hausse ne signifie pas que l'argent est déjà sur le compte. Une livraison facturée à soixante jours entre dans le chiffre d'affaires dès la livraison et crée une créance client ; la trésorerie ne montera que le jour du règlement.
:::

:::finance sans_donnees="exemple fictif : livraison payée à soixante jours"
Quand un prêteur lit le modèle économique d'un emprunteur, il regarde la place du paiement dans le cycle d'activité. Une société payée comptant par des particuliers et une société qui livre des collectivités à soixante jours peuvent déclarer les mêmes ventes avec des besoins de trésorerie très différents. Décrire comment on est payé, c'est déjà commencer à comprendre la trésorerie future.
:::

:::point id=P1 type=nombre reponse="180" unite="k€"
Un assembleur de vélos (exemple fictif) vend $40$ vélos à $3$ k€ pièce et $60$ cadres seuls à $1$ k€ pièce, tous payés dans les mêmes conditions. Quel est son chiffre d'affaires total sur cette période, en k€ ?
:::

## Des coûts qui changent, des coûts qui restent {#S2}

Quand le volume d'activité varie, toutes les charges ne réagissent pas de la même façon. Un loyer signé pour l'année reste le même que l'on fabrique peu ou beaucoup. Les matières premières consommées augmentent avec les pièces produites. Pour comparer, on classe toujours les coûts **en montant total sur la période**.

:::definition id=def-couts titre="Coûts fixes et coûts variables"
Sur une période donnée et dans une plage de volume donnée (la capacité installée) :

- un **coût fixe** reste constant **en total** quel que soit le volume d'activité dans cette plage : loyer du local, salaire fixe d'un cadre, assurance annuelle du bâtiment ;
- un **coût variable** varie **en total** avec le volume produit ou vendu : matières premières consommées, emballages unitaires, commission proportionnelle aux ventes.

Ces termes ne qualifient pas la date du paiement : une facture d'énergie réglée avec deux mois de retard reste un coût variable, et un loyer payé comptant reste un coût fixe.
:::

:::propriete id=prop-charges titre="Charges totales et coût moyen"
Pour un volume $q$ d'activité, des coûts fixes totaux $F$ et un coût variable unitaire constant $u$,
$$\text{charges totales} = F + u \times q,$$
et le **coût moyen** (coût complet unitaire) vaut
$$\text{coût moyen} = \frac{F}{q} + u,$$
pour tout $q > 0$.
:::

:::demonstration de=prop-charges
**Idée.** Le total des charges additionne une part qui ne dépend pas du volume et une part proportionnelle au volume.

1. Les coûts variables totaux valent $u \times q$, car chaque unité ajoute le même coût unitaire $u$.
2. Les coûts fixes totaux ajoutent $F$, indépendant de $q$ dans la plage étudiée ; d'où $\text{charges totales} = F + u \times q$.
3. Pour obtenir le coût par unité, on divise le total par $q$ : $\dfrac{F + u \times q}{q} = \dfrac{F}{q} + u$. La part fixe unitaire $\dfrac{F}{q}$ diminue quand $q$ augmente, même si $F$ ne change pas.
:::

:::exemple titre="Répartir les coûts fixes sur les tasses"
Une poterie (exemple fictif) a $20$ k€ de coûts fixes mensuels et $15$ € de coût variable par tasse. Elle produit $2\,000$ tasses dans le mois. Quels sont le coût variable total, les charges totales et le coût moyen d'une tasse ?

--- solution ---

1. Coûts variables totaux : $2\,000 \times 15 = 30\,000$ €, soit $30$ k€.
2. Charges totales : $30 + 20 = 50$ k€, soit $50\,000$ €.
3. Coût moyen d'une tasse : $50\,000 / 2\,000 = 25$ €, dont $15$ € de variable et $10$ € de fixe ($20\,000 / 2\,000$).
:::

Un coût fixe n'est fixe que jusqu'à ce que la capacité soit dépassée. Si la boulangerie doit louer un second four pour cuire deux fois plus de pain, son loyer total change d'un coup. Au-delà de la plage de pertinence, la droite horizontale des coûts fixes monte à un nouvel échelon.

:::attention
Une baisse du coût fixe **par unité** ne prouve jamais que les coûts fixes **totaux** ont baissé. Il suffit que la quantité produite ait augmenté pour que la même somme fixe soit partagée entre plus d'unités.
:::

:::finance sans_donnees="exemple fictif : lecture d'un compte de résultat non ventilé"
Dans un compte de résultat publié, les charges sont souvent présentées par nature (achats, personnel, loyers, amortissements) et non par comportement face au volume. La main-d'œuvre d'atelier peut être fixe à court terme si l'entreprise conserve ses équipes, ou partiellement variable si elle recourt à de l'intérim. L'analyste doit donc poser une hypothèse explicite avant de calculer l'effet d'une baisse des ventes.
:::

:::point id=P2 type=nombre reponse="54" unite="k€"
Une pâtisserie (exemple fictif) fabrique $12\,000$ parts de tarte dans le mois. Le coût variable est de $3$ € par part et les coûts fixes du mois s'élèvent à $18$ k€. Quel est le montant des charges totales du mois, en k€ ?
:::

## De la marge au seuil de rentabilité {#S3}

Entre le chiffre d'affaires et le bénéfice, il faut traverser deux étages de charges : celles qui dépendent du volume, puis celles qui restent dues de toute façon. La marge sur coûts variables se mesure entre les deux : le premier étage est payé, les coûts fixes ne le sont pas encore.

:::definition id=def-marge titre="Marge sur coûts variables et taux de marge"
La **marge sur coûts variables** (MCV) est ce qui reste du chiffre d'affaires une fois tous les coûts variables déduits :
$$\text{MCV} = \text{CA} - \text{coûts variables}.$$
Le **taux de marge sur coûts variables** est le rapport de la MCV au chiffre d'affaires :
$$t = \frac{\text{MCV}}{\text{CA}}.$$
Elle ne se confond pas avec la marge brute commerciale, qui ne retranche que le coût d'achat des marchandises revendues.
:::

:::propriete id=prop-seuil titre="Seuil de rentabilité, point mort et résultat au-delà"
Supposons un prix de vente et un coût variable unitaire constants, donc un taux de marge sur coûts variables $t$ constant, et des coûts fixes $F$ constants.

Le **seuil de rentabilité** (ou **point mort** en chiffre d'affaires) est le chiffre d'affaires pour lequel le résultat d'exploitation est nul :
$$\text{CA}_{\text{seuil}} = \frac{F}{t}.$$
En quantité, si la marge unitaire vaut $m = p - u$ (prix moins coût variable unitaire), la quantité seuil vaut $q^* = \dfrac{F}{m}$.

Pour un chiffre d'affaires $\text{CA}$, le résultat d'exploitation s'écrit aussi
$$\text{REX} = t \times (\text{CA} - \text{CA}_{\text{seuil}}).$$
:::

:::demonstration de=prop-seuil
**Idée.** Partir de l'écriture du résultat comme fonction du chiffre d'affaires et chercher où il s'annule.

1. Les coûts variables valent $(1 - t) \times \text{CA}$, puisque le taux de marge est constant. La marge sur coûts variables vaut donc $\text{MCV} = \text{CA} - (1-t)\text{CA} = t \times \text{CA}$.
2. Le résultat d'exploitation est ce qui reste de cette marge après les coûts fixes : $\text{REX} = t \times \text{CA} - F$.
3. Au point mort, $\text{REX} = 0$, donc $t \times \text{CA}_{\text{seuil}} = F$. En divisant par $t$ (non nul puisque $F > 0$), on obtient $\text{CA}_{\text{seuil}} = F / t$.
4. Remplacer $F$ par $t \times \text{CA}_{\text{seuil}}$ dans l'expression du résultat donne $\text{REX} = t \times (\text{CA} - \text{CA}_{\text{seuil}})$. L'écart $\text{CA} - \text{CA}_{\text{seuil}}$ s'appelle la **marge de sécurité**.
:::

:::exemple titre="Trouver le point mort et vérifier au-delà"
Une société (exemple fictif) réalise $250$ k€ de chiffre d'affaires avec $150$ k€ de coûts variables et $80$ k€ de coûts fixes. Quel est son taux de marge sur coûts variables, son seuil de rentabilité en chiffre d'affaires et son résultat d'exploitation ?

--- solution ---

1. Marge sur coûts variables : $250 - 150 = 100$ k€. Taux de marge : $t = 100 / 250 = 40$ %.
2. Seuil de rentabilité : $\text{CA}_{\text{seuil}} = 80 / 0{,}4 = 200$ k€.
3. Résultat d'exploitation : $100 - 80 = 20$ k€. Vérification par la marge de sécurité : $0{,}4 \times (250 - 200) = 20$ k€.
:::

:::attention
Au point mort, le résultat d'exploitation est nul, mais la trésorerie n'est pas forcément à l'équilibre. Les amortissements comptent dans les coûts fixes, alors qu'aucun argent ne sort cette année-là. À l'inverse, les remboursements de capital d'emprunt sortent de la banque sans passer par le résultat d'exploitation. Atteindre le point mort et pouvoir payer ses factures sont deux questions distinctes.
:::

:::point id=P3 type=nombre reponse="360" unite="k€"
Un atelier de mobilier (exemple fictif) supporte $90$ k€ de coûts fixes par an. Son taux de marge sur coûts variables est de $25$ % du chiffre d'affaires. Quel chiffre d'affaires annuel atteint-il le seuil de rentabilité, en k€ ?
:::

## Le levier opérationnel et la sensibilité du résultat {#S4}

Quand le chiffre d'affaires baisse de $10$ %, pourquoi le résultat d'une usine peut-il chuter de $30$ % ou de $60$ % alors que celui d'une entreprise de services ne baisse que de $12$ % ? L'explication tient à la part des coûts fixes dans la structure de coûts, mesurée par le levier opérationnel.

:::definition id=def-levier titre="Levier opérationnel"
Le **levier opérationnel** $L$ est le rapport de la marge sur coûts variables au résultat d'exploitation :
$$L = \frac{\text{MCV}}{\text{REX}}.$$
Il se lit de façon pertinente lorsque le résultat d'exploitation de départ est strictement positif et loin de zéro.
:::

:::propriete id=prop-levier titre="Le levier multiplie la variation relative des ventes"
Sous trois hypothèses — taux de marge sur coûts variables constant (prix et coût variable unitaire constants), coûts fixes totaux constants et périmètre d'activité inchangé — pour un résultat d'exploitation initial $\text{REX} > 0$, une variation relative du chiffre d'affaires notée $x$ entraîne une variation relative du résultat d'exploitation égale à
$$\frac{\Delta \text{REX}}{\text{REX}} = L \times \frac{\Delta \text{CA}}{\text{CA}} = L \times x.$$
:::

:::demonstration de=prop-levier
**Idée.** Écrire le résultat avant et après la variation des ventes, puis calculer l'écart entre les deux.

1. Notons $t$ le taux de marge sur coûts variables et $F$ les coûts fixes. Au départ, $\text{REX} = t \times \text{CA} - F$ et la marge vaut $\text{MCV} = t \times \text{CA}$.
2. Le chiffre d'affaires devient $\text{CA}' = (1 + x)\,\text{CA}$. La nouvelle marge vaut $t \times \text{CA}' = (1 + x)\,t\,\text{CA}$, donc la marge a varié de $x \times \text{MCV}$.
3. Comme $F$ est inchangé, la variation du résultat est exactement celle de la marge : $\Delta \text{REX} = x \times \text{MCV}$.
4. Divisons par le résultat initial $\text{REX}$ : $\dfrac{\Delta \text{REX}}{\text{REX}} = x \times \dfrac{\text{MCV}}{\text{REX}} = x \times L$. L'égalité est exacte sous les hypothèses posées, non une simple approximation.
:::

:::exemple titre="Une usine à fort levier"
Une usine (exemple fictif) réalise $600$ k€ de chiffre d'affaires et supporte $420$ k€ de coûts variables et $135$ k€ de coûts fixes. Quel est l'effet sur son résultat d'exploitation d'une baisse de $10$ % de son chiffre d'affaires ?

--- solution ---

1. Au départ : marge sur coûts variables $= 600 - 420 = 180$ k€, soit un taux de $30$ %, et résultat d'exploitation $= 180 - 135 = 45$ k€.
2. Levier opérationnel : $L = 180 / 45 = 4$.
3. Après une baisse de $10$ % du chiffre d'affaires, celui-ci vaut $540$ k€, la nouvelle marge $0{,}3 \times 540 = 162$ k€ et le nouveau résultat $162 - 135 = 27$ k€.
4. Le résultat passe de $45$ à $27$ k€ : il baisse de $18$ k€, soit de $40$ %, exactement $4 \times (-10\,\%)$.
:::

Le levier joue symétriquement à la hausse : si les ventes de cette usine progressent de $10$ %, son résultat augmente de $40$ %. C'est l'avantage de coûts fixes élevés, quand les ventes montent.

:::attention
Deux pièges d'interprétation : un résultat de départ très proche de zéro fait exploser le ratio $L$ et le rend peu comparable ; et le levier opérationnel (lié aux coûts fixes d'exploitation) ne se confond pas avec l'effet de levier financier (lié à l'endettement), que tu retrouveras dans un chapitre ultérieur du module.
:::

:::finance sans_donnees="exemple fictif : comparer deux sociétés de même chiffre d'affaires"
Lors d'une analyse de crédit ou d'un entretien de finance, on croise souvent deux sociétés du même secteur qui affichent le même chiffre d'affaires. Celle qui a investi dans des machines plutôt que de faire appel à des sous-traitants supporte davantage de coûts fixes et d'amortissements. Dans une phase de croissance, ses bénéfices progressent plus vite ; en retournement de cycle, son résultat se contracte davantage. Dire laquelle est « la meilleure » sans préciser l'hypothèse sur les ventes serait une opinion non fondée.
:::

:::point id=P4 type=nombre reponse="60" unite="k€"
Une société (exemple fictif) réalise $500$ k€ de chiffre d'affaires. Son taux de marge sur coûts variables est de $40$ % et ses coûts fixes s'élèvent à $120$ k€. Si le chiffre d'affaires baisse de $10$ %, à coûts variables proportionnels et coûts fixes constants, quel sera le nouveau résultat d'exploitation, en k€ ?
:::

## Comme en entretien {#S5}

Une réponse solide suit trois temps : poser la structure de coûts et l'offre, faire le calcul proprement, puis conclure en une phrase qui précise les hypothèses. On te demande souvent de comparer deux modèles plutôt que de réciter une définition.

:::exemple titre="Deux ateliers qui gagnent pareil aujourd'hui"
Deux ateliers (exemple fictif, en k€) réalisent chacun $300$ de chiffre d'affaires et dégagent chacun $60$ de résultat d'exploitation. L'atelier A a une marge sur coûts variables de $180$ et des coûts fixes de $120$. L'atelier B a une marge sur coûts variables de $120$ et des coûts fixes de $60$. Que se passe-t-il pour chacun si le chiffre d'affaires baisse de $20$ %, taux de marge constant et coûts fixes inchangés ?

--- solution ---

1. Levier de A : $180 / 60 = 3$. Levier de B : $120 / 60 = 2$. A a davantage de coûts fixes à couvrir ($120$ contre $60$ k€).
2. Avec une baisse des ventes de $20$ %, le résultat de A varie de $3 \times (-20\,\%) = -60\,\%$ : il passe à $60 \times 0{,}4 = 24$ k€. Vérification directe : nouvelle marge de A $= 180 \times 0{,}8 = 144$ k€, moins $120$ de fixes, soit $24$ k€.
3. Le résultat de B varie de $2 \times (-20\,\%) = -40\,\%$ : il passe à $36$ k€. Vérification : nouvelle marge de B $= 120 \times 0{,}8 = 96$ k€, moins $60$ de fixes, soit $36$ k€.
4. **À voix haute.** « À chiffre d'affaires et résultat initial égaux, A supporte davantage de coûts fixes : son levier opérationnel vaut trois contre deux pour B. Pour vingt pour cent de ventes en moins, A perd $36$ k€ de résultat contre $24$ k€ pour B, même si B consomme plus de coûts variables à volume donné. »
:::

Dans une discussion professionnelle, sépare toujours ce qui est mesuré (chiffres d'affaires constatés, factures, loyers signés) de ce qui est supposé (les ventes vont se redresser, les coûts fixes ne bougeront pas). Cette séparation rend ton diagnostic crédible et vérifiable.

:::resume
- Un modèle économique décrit en faits vérifiables ce qui est vendu, à qui (utilisateur et payeur distingués) et comment le paiement intervient.
- Le chiffre d'affaires hors taxes additionne les produits des prix unitaires par les quantités de chaque ligne ; une vente livrée à crédit n'est pas un encaissement immédiat.
- Un coût fixe est constant en total sur une période et une plage d'activité données ; un coût variable suit le volume. Le coût fixe par unité baisse quand le volume monte, sans que le total baisse.
- La marge sur coûts variables vaut $\text{CA} - \text{coûts variables}$ ; au seuil de rentabilité, elle couvre exactement les coûts fixes ($\text{CA}_{\text{seuil}} = F/t$).
- Le levier opérationnel vaut $L = \text{MCV}/\text{REX}$. À taux de marge et coûts fixes constants, $\Delta\text{REX}/\text{REX} = L \times \Delta\text{CA}/\text{CA}$ : il amplifie les baisses comme les hausses.
:::

:::references
- [vernimmen] couvre : les notions de marge sur coûts variables, de point mort, de structure de coûts et de levier opérationnel dans l'analyse de l'exploitation d'une entreprise.
- [openstax-finance] couvre : l'analyse coût-volume-profit et le point mort d'une activité ; manuel gratuit, en anglais.
:::
