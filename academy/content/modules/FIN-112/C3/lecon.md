## L'argent des autres {#S1}

:::presentation
Une entreprise vend, encaisse, et regarde son compte avec plaisir. Une partie de cet argent ne lui appartient pas. Ce chapitre suit un seul compte en banque et lui fait subir deux retraits : la TVA, puis l'impôt sur les sociétés. À la fin, tu sais dire ce qui reste vraiment, et pourquoi l'impôt payé fait rarement un quart exact du bénéfice affiché.
:::

:::objectifs
- Calculer une TVA à payer, ou celle que l'État doit.
- Montrer que la TVA ne change pas le résultat, et trouver les cas où elle devient un coût.
- Passer du résultat des comptes à la base de l'impôt.
- Calculer un taux effectif, et l'expliquer en une phrase.
- Se servir des pertes passées sans se tromper de ligne.
:::

Sillonair fait voler des drones au-dessus des champs (exemple fictif). Elle est née en octobre 2025. Au 31 décembre, son compte, parti de zéro, affiche $109\,000$ €. Tous ses clients ont payé, tous ses fournisseurs aussi ; l'État n'a encore rien reçu. Elle a vendu pour $240\,000$ € hors taxe (HT) et acheté pour $95\,000$ € HT, location des drones comprise. Sur chaque facture, il y avait en plus la **TVA**, la taxe sur la valeur ajoutée (*VAT* en anglais).

:::definition id=def-trois-poches titre="TVA collectée, déductible, à payer"
- **TVA collectée** : celle que les clients versent à l'entreprise, avec ses ventes.
- **TVA déductible** : celle que l'entreprise verse à ses fournisseurs, avec ses achats.
- **TVA à payer** : la TVA collectée moins la TVA déductible.

Si la différence est négative, l'État doit de l'argent à l'entreprise : c'est un **crédit de TVA**. L'entreprise le retire de la TVA à payer la fois suivante ou, à partir d'un certain montant, en demande le remboursement.
:::

Selon son régime, une entreprise fait ce calcul chaque mois ou chaque trimestre. Ici, on rassemble les trois mois pour voir le retrait d'un seul coup. Un salaire, des cotisations, une amende ne portent pas de TVA : ils n'entrent dans aucune des poches.

:::exemple titre="Le premier retrait"
Quelle TVA Sillonair doit-elle, au taux de $20$ % ?

--- solution ---

1. Collectée : $240\,000 \times 20$ % $= 48\,000$ €.
2. Déductible : $95\,000 \times 20$ % $= 19\,000$ €.
3. À payer : $48\,000 - 19\,000 = 29\,000$ €. Le compte descend à $80\,000$ €.
:::

:::attention
L'argent encaissé n'est pas le chiffre d'affaires. Le chiffre d'affaires se compte hors taxe : pour $120$ k€ encaissés avec une TVA de $20$ %, il est de $100$ k€.
:::

:::finance faits="tva_taux_normal_pct"
En France métropolitaine, le taux normal de la TVA est de $20$ %. D'autres taux, plus bas, s'appliquent à certains produits et services. (Relu le 23 décembre 2026.)
:::

:::point id=P1 type=nombre reponse="8.8" unite="k€"
Exemple fictif. Un fabricant de tentes, TVA $20$ % partout, montants HT. Premier trimestre : ventes $64$ k€, achats $80$ k€. Deuxième trimestre : ventes $110$ k€, achats $50$ k€. Il garde son crédit pour la fois suivante. Combien verse-t-il à l'État au deuxième trimestre, en k€ ?
:::

## La TVA ne fait que passer {#S2}

Fermons l'écran de la banque et calculons le résultat de Sillonair avec les montants hors taxe : $240\,000 - 95\,000 - 60\,000 - 5\,000 = 80\,000$ €. Exactement le solde après la TVA. Ce n'est pas un hasard : tout est réglé, et Sillonair n'a ni machine, ni stock, ni emprunt.

:::propriete id=prop-neutre titre="La TVA est neutre pour le résultat"
Une entreprise vend pour $V$ hors taxe et achète pour $A$ hors taxe, au taux $\tau$. Toutes ses ventes sont taxées, et toute la TVA de ses achats se récupère. Quand tout est réglé, il lui reste $V - A$ : le taux n'y figure plus.
:::

:::demonstration de=prop-neutre
**Idée.** Suivre l'argent dans l'ordre où il bouge, et chercher où le taux disparaît.

1. Les clients versent $V(1 + \tau)$.
2. Les fournisseurs reçoivent $A(1 + \tau)$. Le compte garde $(V - A)(1 + \tau)$.
3. L'entreprise verse à l'État $\tau V - \tau A = \tau(V - A)$.
4. Il reste $(V - A)(1 + \tau) - \tau(V - A) = V - A$.

La condition à retenir est la seconde. Si une TVA d'achat ne se récupère pas, la troisième ligne change et la taxe reste dans le résultat. La première rend seulement l'écriture plus simple : une société qui exporte vend sans TVA, mais récupère en principe celle de ses achats, et la taxe reste neutre pour elle aussi.
:::

Alors qui paie ? Suis un lot de drones de loisir. Un fabricant de composants vend $10$ k€ HT à un atelier, qui vend $25$ à une boutique, qui vend $60$ à des particuliers. Ils versent $2$, puis $3$, puis $7$ k€. Total : $12$ k€, soit $20$ % de $60$. Les trois entreprises ont transmis l'argent. Les particuliers, au bout de la chaîne, l'ont sorti de leur poche.

:::attention
Neutre pour le résultat ne veut pas dire neutre pour le compte en banque. Pour un bien, la TVA est due dès la livraison, même si le client paie deux mois plus tard. Pour un service, elle est due en principe à l'encaissement ; un acompte compte dès qu'il est encaissé. (Code général des impôts, article 269, vu en décembre 2026 ; à vérifier dans le texte en vigueur.)
:::

:::point id=P2 type=nombre reponse="30000" unite="€"
Exemple fictif. Un luthier a encaissé $144\,000$ € TTC de ses clients, payé $60\,000$ € TTC à ses fournisseurs et $40\,000$ € de salaires. TVA : $20$ % sur ses ventes et sur ses achats. Il n'a ni stock, ni autre charge. Quel est son résultat avant impôt, en € ?
:::

## Quand elle reste collée {#S3}

:::definition id=def-tva-cout titre="Une TVA qui devient un coût"
Une TVA d'achat que l'on ne peut pas récupérer s'ajoute au **coût** de l'achat. Deux cas fréquents :

- la loi exclut l'achat : une voiture de tourisme, le plus souvent ;
- l'activité de l'acheteur est exonérée de TVA, comme les soins d'un cabinet dentaire : il n'en facture pas à ses clients, et n'a rien dont retirer celle de ses achats.

(Doctrine fiscale publiée, vue en décembre 2026 ; à vérifier dans le texte en vigueur.)
:::

:::exemple titre="Un fauteuil à vingt, qui en coûte vingt-quatre"
Exemple fictif. Un cabinet dentaire achète un fauteuil $20$ k€ HT, TVA $20$ %, et l'utilise cinq ans. Quelle charge par an ?

--- solution ---

1. Le cabinet ne récupère pas la TVA : le fauteuil coûte $20 \times 1{,}2 = 24$ k€.
2. Par an : $24 / 5 = 4{,}8$ k€, contre $4$ k€ pour une société qui récupère la taxe.
3. En cinq ans, l'écart fait $4$ k€ : la TVA perdue, passée petit à petit dans le résultat.
:::

Un particulier est dans ce cas : il paie le prix TTC, et rien ne revient.

:::point id=P3 type=ensemble forme=numeros reponse="{2 ; 3 ; 5}"
Exemple fictif. Quelles TVA sont perdues pour celui qui paie ?

1. Sillonair achète un logiciel pour préparer ses vols.
2. Un cabinet dentaire achète une lampe de soins.
3. Sillonair achète une voiture de tourisme pour Inès.
4. Sillonair fait réparer un drone par un atelier.
5. Un particulier achète un drone pour filmer ses vacances.

Écris les numéros.
:::

## Deux résultats pour une même année {#S4}

La TVA est partie. Le second retrait est l'impôt sur les sociétés. Il ne se calcule pas sur le résultat des comptes, mais sur une version corrigée. La société fait elle-même la correction, déclare et paie ; l'État contrôle ensuite. Pour une année close en décembre, le solde de l'impôt se paie au printemps : en janvier, l'argent est encore sur le compte, mais il est déjà dû.

:::definition id=def-resultat-fiscal titre="Résultat comptable et résultat fiscal"
- **Résultat comptable** $R$ : les ventes moins les charges, avant impôt.
- **Résultat fiscal** $F$ : la base de l'impôt.

On passe de l'un à l'autre par $F = R + N - D$, où :

- $N$ réunit les **charges refusées** (on dit *réintégrations*) : elles avaient réduit le résultat, on annule cette baisse ;
- $D$ réunit les **déductions** : des produits que l'État ne taxe pas, ou pas entièrement.
:::

Une amende de l'État est refusée. Une pénalité de retard versée à un client, prévue par un contrat, est acceptée : c'est un coût de l'activité, pas une punition publique. (Code général des impôts, article 39, 2, vu en décembre 2026 ; à vérifier dans le texte en vigueur.)

:::exemple titre="Le second retrait"
Sillonair a un résultat avant impôt de $80\,000$ €, dont une amende de $5\,000$ €. Combien d'impôt, au taux de $25$ % ?

--- solution ---

1. L'amende est refusée : base $80\,000 + 5\,000 = 85\,000$ €.
2. Impôt : $85\,000 \times 25$ % $= 21\,250$ €.
3. Le compte descend de $80\,000$ à $58\,750$ €. Tout étant réglé, sans machine ni stock, c'est aussi le résultat net.
:::

:::attention
N'enlève pas l'amende une deuxième fois. Elle est déjà dans les charges : la refuser, c'est l'**ajouter**.
:::

:::finance faits="is_taux_normal_pct,is_taux_reduit_pct,is_plafond_taux_reduit_eur"
Le taux normal de l'impôt sur les sociétés est de $25$ %. Certaines petites sociétés paient $15$ % jusqu'à $42\,500$ € de bénéfice, sous trois conditions : un chiffre d'affaires limité, un capital entièrement versé, et détenu en grande partie par des personnes physiques. Sillonair appartient à un groupe : elle paie $25$ % dès le premier euro. (Relu le 23 décembre 2026.)
:::

:::point id=P4 type=nombre reponse="119" unite="k€"
Exemple fictif. Un éditeur de jeux de société a un résultat avant impôt de $130$ k€. Dans ses charges : une amende de l'État de $8$ k€, et $5$ k€ de pénalités de retard versées à un client. Dans ses produits : un dividende de filiale de $20$ k€, dont $19$ sont exonérés. Quel est son résultat fiscal, en k€ ?
:::

## Le taux que l'on paie vraiment {#S5}

:::definition id=def-taux-effectif titre="Taux légal, taux effectif"
- **Taux légal** : le taux fixé par la loi, appliqué au résultat fiscal.
- **Taux effectif** (*effective tax rate*) : l'impôt divisé par le résultat comptable avant impôt, quand ce résultat est positif.
:::

Pour Sillonair : $21\,250 / 80\,000 \approx 26{,}6$ %. Le taux voté n'a pas changé ; la base, si. (Les grands groupes comptent aussi des impôts futurs, dits « différés », dans leur charge d'impôt. On les laisse de côté.)

:::propriete id=prop-taux titre="Le taux effectif, en une ligne"
Soit $R > 0$ le résultat avant impôt, $N$ les charges refusées et $\tau$ le taux légal. Sans déduction, sans déficit reporté et avec un seul taux, le taux effectif vaut $\tau\left(1 + \dfrac{N}{R}\right)$.
:::

:::demonstration de=prop-taux
**Idée.** Calculer l'impôt sur la base fiscale, puis le rapporter au résultat des comptes.

1. Le résultat fiscal vaut $R + N$, donc l'impôt vaut $\tau(R + N)$.
2. Comme $R > 0$, on peut diviser : $\dfrac{\tau(R + N)}{R} = \tau\left(1 + \dfrac{N}{R}\right)$.
:::

La formule dit deux choses. Le supplément grandit au même rythme que $N$. Et il dépend de $N/R$ : la même amende pèse deux fois plus sur une société qui gagne deux fois moins.

:::exemple titre="Une société qui perd et qui paie"
Exemple fictif. Une patinoire a un résultat avant impôt de $-20$ k€. Ses charges comptent $32$ k€ d'amendes. Paie-t-elle un impôt ?

--- solution ---

1. Résultat fiscal : $-20 + 32 = 12$ k€. Il est positif.
2. Impôt : $12 \times 25$ % $= 3$ k€.
3. Le taux effectif n'a pas de sens ici, puisque $R$ est négatif.
:::

Un taux effectif plus bas que le taux légal s'explique dans l'autre sens : des produits exonérés, ou des pertes anciennes que la société utilise.

:::point id=P5 type=nombre reponse="28" unite="%"
Exemple fictif. Une société de montgolfières, filiale d'un groupe, a un résultat avant impôt de $50$ k€. L'État refuse $6$ k€ de ses charges. Rien à déduire, aucune perte ancienne, taux légal de $25$ %. Quel est son taux effectif, en % ?
:::

## Les pertes d'hier, les taux de demain {#S6}

:::definition id=def-deficit titre="Déficit, déficit reporté"
Un **déficit** est un résultat fiscal négatif : l'impôt de l'année est nul. Il peut se garder pour les années suivantes : c'est un **déficit reporté**. Il se retire des bénéfices fiscaux suivants, sans limite de durée.
:::

:::exemple titre="Trois années de cors de chasse"
Exemple fictif. Résultats fiscaux : $-90$, puis $+30$, puis $+130$ k€. Taux : $25$ %. Quel impôt chaque année ?

--- solution ---

1. Année 1 : perte, donc $0$. On garde $90$.
2. Année 2 : on utilise $30$, l'impôt est nul. Il reste $60$.
3. Année 3 : base $130 - 60 = 70$ k€, impôt $17{,}5$ k€.
:::

:::attention
Un déficit réduit la **base**, pas l'impôt. Avec $50$ k€ de bénéfice et $30$ de déficit, l'impôt vaut $20 \times 25$ % $= 5$ k€. Retirer $30$ de l'impôt donnerait zéro, et un rappel d'impôt au premier contrôle.
:::

Pour les grands bénéfices, la loi étale. En un an, une société utilise au plus $1$ million d'euros de déficits, plus la moitié du bénéfice qui dépasse $1$ million. Le reste attend. (Code général des impôts, article 209, vu en décembre 2026 ; à vérifier dans le texte en vigueur.)

:::attention
**Ces taux ont une date.** Les taux de ce chapitre ont été relevés en décembre 2026. Une loi de finances peut les changer chaque année. Avant un vrai calcul, ouvre la fiche « impôt sur les sociétés » de service-public.fr ou d'impots.gouv.fr et lis deux dates : celle de la page, et celle de l'exercice dont elle parle. C'est l'année des bénéfices qui compte, pas le jour du calcul.
:::

:::point id=P6 type=nombre reponse="6.25" unite="k€"
Exemple fictif. Un fabricant d'échasses, filiale d'un groupe, a pour résultats fiscaux : année 1, $-35$ k€ ; année 2, $-15$ k€ ; année 3, $+30$ k€ ; année 4, $+45$ k€. Taux : $25$ %. Combien d'impôt paie-t-il pour l'année 4, en k€ ?
:::

## Comme en entretien {#S7}

Devant une question d'impôt, écris toujours la même colonne : résultat avant impôt, plus les charges refusées, moins les produits exonérés, moins les pertes anciennes, égale la base. Le taux vient en dernier.

:::exemple titre="« La TVA est neutre, donc rien ne change ? »"
Exemple fictif et hypothèse : un drone est affiché $1\,500$ € TTC, la TVA passe de $20$ à $25$ %, le prix affiché ne bouge pas. L'entreprise en vend $400$ par mois à des particuliers.

--- solution ---

1. **Comment y penser.** Hors taxe, elle gardait $1\,500 / 1{,}2 = 1\,250$ € ; elle garde $1\,500 / 1{,}25 = 1\,200$ €. Perte : $50 \times 400 = 20\,000$ € par mois.
2. **À voix haute.** « Elle est neutre tant que le prix hors taxe ne bouge pas. Ici, c'est le prix affiché qui ne bouge pas : l'entreprise absorbe la hausse. »
:::

:::exemple titre="« Que dites-vous à Inès ? »"
Une fois mise de côté la part de l'État, il reste $58\,750$ € à Sillonair. Le hangar coûte $70\,000$ € par an, d'avance ou au mois. Les salaires : $20\,000$ € par mois. Aucun client ne paiera avant mars.

--- solution ---

1. **Comment y penser.** D'avance, il manque $11\,250$ €. Au mois, fin février : $58\,750 - 2 \times 20\,000 - 2 \times 5\,833{,}33 \approx 7\,083$ €. Cela passe, de peu.
2. **À voix haute.** « Prends le hangar, mais paie-le au mois. Sur ton compte, cinquante mille euros attendaient l'État : ils n'étaient déjà plus à toi. »
:::

:::resume
- TVA à payer : collectée moins déductible. Négative, c'est l'État qui doit.
- Quand toute la TVA d'achat revient, la TVA ne change pas le résultat, à prix hors taxe donnés.
- Une TVA qui ne revient pas entre dans le coût de l'achat.
- Résultat fiscal : résultat comptable, plus les charges refusées, moins les produits non taxés.
- Taux effectif : impôt divisé par le résultat avant impôt.
- Un déficit gardé réduit la base des années suivantes, pas l'impôt.
- Tu peux maintenant écrire la troisième pièce de ton dossier d'entreprise : la TVA et l'impôt de l'année, ligne par ligne.
:::

:::references
- [bpifrance-tva] couvre : la TVA collectée, la TVA déductible et les taux en France, page datée.
- [service-public-taux-is] couvre : le taux normal et le taux réduit de l'impôt sur les sociétés, avec leurs conditions, page datée. Les autres règles viennent du Code général des impôts, à relire dans sa version en vigueur.
- [vernimmen] couvre : l'impôt dans les comptes d'une société, le taux effectif et l'usage des déficits.
:::
