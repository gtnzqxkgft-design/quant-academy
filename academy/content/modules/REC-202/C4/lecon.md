## « Parlez-moi d'une opération » {#S1}

:::presentation
Tu sais remplir une fiche d'opération. Ici, tu la défends : trois minutes de récit, un prix sous trois angles, deux arguments contre ce prix, et les relances qui suivent. Tu finiras avec ta propre opération, prête pour un entretien.
:::

:::objectifs
- Choisir une opération dont tu peux recalculer le prix.
- Séparer faits, estimations et avis.
- Présenter qui, pourquoi, prix, risque et avis en trois minutes.
- Donner deux arguments chiffrés contre le prix payé.
- Lire dans un cours de bourse les chances qu'une opération se fasse.
:::

Veltane et Cardinor sont des sociétés fictives.

## Choisir et vérifier {#S2}

:::methode titre="Choisir son opération"
1. Annoncée depuis un à neuf mois : les documents sont publiés, le sujet est encore frais.
2. Cible cotée, ou prix publié : le calcul doit être possible.
3. Un secteur que tu peux expliquer en deux phrases.
4. Un vrai débat sur le prix : sans désaccord, pas d'avis à défendre.
:::

:::definition id=def-perimetre titre="Prix des actions, prix avec la dette"
Le **prix des actions** est ce que reçoivent les actionnaires. Le **prix dette comprise** y ajoute la dette nette de la cible. Deux sources peuvent donner deux montants justes : elles n'ont pas le même périmètre.
:::

Un **fait** se vérifie aujourd'hui dans un document. Une **estimation** porte sur l'avenir, même quand la société l'écrit. Un **avis** se défend avec un nombre.

:::point id=P1 type=nombre reponse="150" unite="M€"
Le communiqué : $25$ millions d'actions à $40$ €. Un article parle de $1\,150$ M€. Quelle dette nette a-t-il incluse, en M€ ?
:::

## Trois minutes {#S3}

:::methode titre="Cinq blocs"
1. **Qui** : l'acheteur, la cible et le prix, en une phrase.
2. **Pourquoi** : un fait que l'on peut vérifier.
3. **Prix** : valeur, multiple, prime. C'est le bloc le plus long.
4. **Risque** : ce qui peut faire échouer l'opération, ou décevoir.
5. **Avis** : une position, une raison, un prix.
:::

:::point id=P2 type=nombre reponse="210"
Tu parles à $140$ mots par minute, pendant $90$ secondes. Combien de mots dis-tu ?
:::

## Le prix, sous trois angles {#S4}

:::definition id=def-cours-non-affecte titre="Cours non affecté"
Le cours non affecté est le dernier cours de la cible avant que des rumeurs ou l'annonce ne le fassent bouger. La prime se calcule à partir de lui. Quand la date des rumeurs est discutée, on cite aussi un cours moyen sur plusieurs mois.
:::

:::exemple titre="Veltane achète Cardinor"
$20$ millions d'actions à $50$ €, dette nette $200$ M€, EBITDA $100$ M€, économies $20$ M€ par an. Cours non affecté : $40$ €.

--- solution ---

1. Prix dette comprise : $1\,200$ M€.
2. Multiple : $12$ fois. Économies comprises : $10$ fois.
3. Prime : $\frac{50 - 40}{40} = 25$ %.
:::

Si l'acheteur paie avec ses actions, la valeur de l'offre suit son cours chaque jour.

:::point id=P3 type=nombre reponse="12"
Prix dette comprise : $600$ M€. EBITDA : $40$ M€. Économies : $10$ M€ par an. Quel est le multiple, économies comprises ?
:::

## Deux arguments contre {#S5}

:::methode titre="Premier argument : la prime dépasse les économies"
1. Prime totale : prime par action, fois le nombre d'actions.
2. Économies après impôt, évaluées à $10$ fois leur montant annuel. C'est une simplification : un vrai calcul actualise chaque année.
3. Écart. S'il est négatif, l'acheteur donne plus qu'il ne crée.
:::

:::propriete id=prop-rendement titre="Second argument : le rendement du capital investi"
Le rendement de la première année est le résultat d'exploitation après impôt de la cible, plus les économies après impôt, divisé par le prix dette comprise. On le compare au coût du capital.
:::

:::demonstration de=prop-rendement
L'acheteur place le prix dette comprise. Ce placement lui rapporte, avant tout paiement d'intérêts, le résultat d'exploitation après impôt et les économies. Leur rapport est un taux par an, comparable au taux exigé par ceux qui apportent l'argent.
:::

:::attention
Un rendement inférieur au coût du capital la première année ne condamne pas l'opération. Il dit combien de croissance le prix suppose déjà.
:::

:::point id=P4 type=nombre reponse="60" unite="M€"
La prime totale est de $240$ M€. Les économies valent $180$ M€. De combien la prime les dépasse-t-elle, en M€ ?
:::

## Va-t-elle se faire ? {#S6}

:::propriete id=prop-chances titre="Les chances lues dans le cours"
Si l'action vaut $o$ en cas de succès et $e$ en cas d'échec, et si l'on néglige la durée et le risque, son cours $c$ correspond à une probabilité de succès $\frac{c - e}{o - e}$.
:::

:::demonstration de=prop-chances
Avec une probabilité $q$ de succès, la valeur moyenne est $qo + (1 - q)e = e + q(o - e)$. On la pose égale au cours $c$, puis on isole $q$.
:::

Le prix d'échec n'est pas connu : on prend souvent le cours non affecté. Le résultat est donc un ordre de grandeur.

:::point id=P5 type=nombre reponse="70"
Offre : $20$ €. En cas d'échec : $10$ €. Cours : $17$ €. Combien de chances sur $100$ le marché donne-t-il ?
:::

## Les relances {#S7}

:::methode titre="Répondre à une relance"
1. Reconnaître ce qui est vrai dans la question.
2. Donner un nombre ou un fait.
3. Revenir au prix, ou à la condition qui changerait ton avis.
:::

Relances fréquentes : pourquoi ne pas racheter ses propres actions ? qui d'autre aurait pu acheter ? comment la dette évolue-t-elle ? pourquoi maintenant ? que dit la concurrence ?

:::point id=P6 type=nombre reponse="3"
Après l'opération, l'ensemble a $900$ M€ de dette nette. L'acheteur apporte $200$ M€ d'EBITDA et la cible $100$ M€. Combien d'années d'EBITDA doit-il ?
:::

## Comme en entretien {#S8}

:::finance sans_donnees="méthode de travail : l'opération est choisie par l'élève"
**Ton tour.** Choisis une vraie opération, télécharge le communiqué de l'acheteur, puis remplis une page : qui, pourquoi, prix, risque, avis. Écris la date et la source à côté de chaque nombre. Enregistre-toi trois minutes, sans notes, puis réponds à trois relances.
:::

:::methode titre="Te noter sur 20"
1. Faits sourcés et datés : $6$ points.
2. Logique de l'opération, en une phrase vérifiable : $6$ points.
3. Prix : valeur, multiple, prime, tous recalculés : $4$ points.
4. Critique : deux arguments chiffrés contre le prix : $4$ points.

En dessous de $14$, recommence avec la même opération avant d'en choisir une autre.
:::

## Récapitulatif {#S9}

:::resume
- Choisir : un prix que tu sais recalculer.
- Source : le communiqué, avec sa date.
- Prime : depuis le cours d'avant les rumeurs.
- Contre : prime et économies ; rendement et coût du capital.
- Chances : chemin fait sur chemin total.
- Avis : une position, une raison, un prix.
:::

:::references
- [mi-recent-deal] couvre : comment présenter une opération récente en entretien ; en anglais.
- [vernimmen-operations] couvre : des notes d'opérations réelles, pour choisir la tienne ; en français.
- [mi-ib-questions] couvre : les questions d'entretien les plus fréquentes ; en anglais.
:::
