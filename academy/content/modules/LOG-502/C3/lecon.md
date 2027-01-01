## Avant de répondre {#S1}

:::presentation
Certains recruteurs te donnent un problème d'entreprise, et trente minutes. On appelle cela une étude de cas. Un grand cabinet de conseil écrit sur son site qu'il n'y a pas toujours une seule bonne réponse, et que la façon de raisonner compte le plus. Ce chapitre t'entraîne à quatre gestes : questionner, découper, calculer, conclure. Il ne promet aucun poste. Les entreprises et leurs nombres sont fictifs.
:::

:::objectifs
- Poser deux ou trois questions qui changent la suite.
- Découper un problème en branches sans doublon.
- Calculer de tête, à voix haute, et vérifier les zéros.
- Conclure en une minute, réponse d'abord.
:::

## Écouter, puis questionner {#S2}

:::definition id=def-utile titre="Question utile"
Une question dont la réponse **change ce que tu feras ensuite**. Trois suffisent souvent : que veut-on améliorer, comparé à quoi, et sous quelle contrainte ?
:::

:::exemple titre="Le coût d'un succès"
« Nos coûts de transport ont pris 20 %. » Tu as droit à deux questions. Lesquelles ?

--- solution ---

La première : « Et le nombre de colis ? » S'il a pris 50 %, chaque colis coûte moins. La seconde : « Cherchez-vous à dépenser moins, ou à livrer mieux ? » Avec ces deux réponses, tu sais s'il y a un problème, et lequel. Les conseils du même cabinet vont dans ce sens : poser quelques questions précises **avant** de construire son plan. Ensuite, reformule en une phrase : « Donc, on cherche à baisser le coût par colis, sans rallonger le délai. » Attends le signe de tête.
:::

:::attention
Ne pose pas une question pour montrer que tu en as. On te demandera ce que tu fais de la réponse.
:::

:::point id=P1 type=nombre unite="€" reponse="2.7"
L'an dernier, 900 000 € pour 300 000 colis. Cette année, 1 080 000 € pour 400 000 colis. Combien coûte un colis, cette année ?
:::

## Quatre branches {#S3}

:::definition id=def-branches titre="Découpage en branches"
Une façon de séparer un problème en trois ou quatre morceaux, **sans rien compter deux fois** et **sans rien oublier d'important**. Chaque branche porte un nom que les gens du lieu emploient.
:::

:::propriete id=prop-poids titre="L'effet d'une branche"
Une branche pèse la part $p$ d'un total. Si elle baisse de la part $t$, le total baisse de la part $p \times t$.
:::

:::demonstration de=prop-poids
Appelons $C$ le total. La branche vaut $pC$. Après la baisse, elle vaut $pC(1 - t) = pC - ptC$. Les autres branches n'ont pas bougé. Le total a donc perdu $ptC$, c'est-à-dire la part $pt$ de $C$. Une conséquence utile : même si la branche disparaissait entièrement, avec $t = 1$, le total ne baisserait que de $p$. Une branche de 8 % ne sauvera jamais une entreprise à elle seule.
:::

:::exemple titre="L'hôpital et les seringues"
Un hôpital manque de seringues. Les armoires sont pourtant pleines. Quel plan dessines-tu ?

--- solution ---

Suis la seringue : on la commande, on la reçoit, on la range, on l'utilise. Quatre branches, aucune en double. Demande ensuite dans laquelle elle s'arrête. Ici, on découvre qu'elles sont rangées au troisième étage, dans une armoire dont deux personnes ont la clé. Le fournisseur n'y est pour rien. Un plan tout fait sur « les clients et les concurrents » n'aurait jamais trouvé cette clé.
:::

:::attention
Annonce la branche par laquelle tu commences, et pourquoi. Sinon, l'autre croit que tu as pris la première venue. Parfois, il a raison.
:::

:::point id=P2 type=nombre unite="%" reponse="5.5"
Le transport pèse 55 % du coût. On le réduit de 10 %. De combien baisse le coût total ?
:::

## Calculer à voix haute {#S4}

:::definition id=def-ordre titre="Ordre de grandeur"
La taille d'un nombre, à une dizaine près de multiplication : cent, mille, un million. On l'obtient en arrondissant, puis en multipliant. On appelle « problèmes de Fermi » ces estimations faites de tête, du nom d'un physicien qui aimait les poser.
:::

:::python
```python
magasins = 398
semaines = 51
vrai = magasins * semaines
tete = 400 * 50
ecart = vrai - tete
print(vrai, tete)
print(round(100*ecart/vrai, 1))
```
```sortie
20298 20000
1.5
```
:::

:::exemple titre="Le zéro de trop"
Tu trouves 60 millions d'euros de livraison pour 400 magasins. Est-ce possible ?

--- solution ---

Divise : 150 000 € par magasin et par an, soit environ 3 000 € par semaine. Pour cinq livraisons, 600 € chacune. Un camion entier, peut-être. Une caisse de pain, non. Tu viens de trouver ton zéro. Dis-le : « Je me suis trompé d'un facteur dix, c'est 6 millions. » Puis reprends ta phrase là où tu l'avais laissée. Personne ne demande que tu ne te trompes pas. On regarde ce que tu fais juste après.
:::

:::attention
Ne calcule pas en silence. De l'autre côté de la table, on ne sait pas si tu comptes ou si tu pries.
:::

:::point id=P3 type=nombre unite="millions €" reponse="12"
2 000 magasins reçoivent 3 livraisons par semaine, 50 semaines par an, à 40 € la livraison. Combien de millions d'euros par an ?
:::

## Conclure en une minute {#S5}

:::definition id=def-minute titre="Conclusion d'une minute"
La **réponse**, **deux raisons** avec un nombre chacune, le **risque** principal, et la **suite**. Dans cet ordre. Le chemin parcouru n'en fait pas partie.
:::

:::methode titre="Les trente minutes"
1. Trois minutes : reformuler, deux ou trois questions.
2. Quatre minutes : se taire, dessiner, annoncer.
3. Vingt minutes : la branche la plus prometteuse, puis la suivante.
4. Trois minutes : conclure, et répondre à une dernière question.
:::

:::exemple titre="La minute, en entier"
« Concluez. » Que dit-on ?

--- solution ---

« Je passerais de cinq livraisons par semaine à trois. Cela fait gagner environ deux millions par an, soit un tiers du coût. Neuf magasins sur dix ont la place de stocker. Le risque, ce sont les produits frais : je les laisserais à part. Lundi, je commencerais par un essai dans dix magasins, avec dix autres pour comparer. » Quarante secondes. Il reste vingt secondes de silence. Laisse-les-lui. C'est à lui, maintenant.
:::

:::attention
« Vous êtes sûr ? » est une question, et non un verdict. Redonne tes raisons. Change d'avis si un fait nouveau change le calcul.
:::

:::point id=P4 type=nombre unite="ans" reponse="3"
Un projet coûte 3 millions à l'achat. Il fait gagner 1,2 million par an, et coûte 0,2 million par an. En combien d'années est-il remboursé ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Une minute de silence"
Mon frère a téléphoné, tard. « Elle est partie. » Je cherchais quoi dire. J'avais des phrases, des livres, un métier où l'on parle bien. Qu'ai-je répondu ?

--- solution ---

Rien. J'ai dit : « Je suis là. » Puis je me suis tu. On entendait son frigo. On entendait ma rue. Il a respiré. J'ai respiré aussi, pour qu'il entende. Au bout d'un moment, il a dit : « Tu es toujours là ? » « Oui. » « D'accord. » Cela a duré quarante minutes. Je crois que nous avons prononcé onze mots. Des années plus tard, à table, il a raconté à ses enfants que ce soir-là, je lui avais « tellement bien parlé ».
:::

## Récapitulatif {#S7}

:::resume
On questionne avant de proposer. On découpe en trois ou quatre branches, sans doublon, avec les mots du lieu. On commence par celle qui peut rapporter le plus. On calcule à voix haute, on arrondit, on vérifie sur une seule unité. On conclut par la réponse, deux raisons, un risque et la suite.
:::

:::references
- [bcg-cas-preparation] couvre : le déroulement d'une étude de cas, et des exercices gratuits.
- [bcg-cas-conseils] couvre : les questions à poser avant le plan.
- [auburn-cas-logistique] couvre : l'étude de cas dans les métiers de la logistique.
- [probleme-fermi] couvre : les estimations de tête.
- [mit-scm-catalogue] couvre : les sujets que l'on peut rencontrer.
:::
