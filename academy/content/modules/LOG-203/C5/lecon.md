## Vingt-cinq euros à la porte {#S1}

:::presentation
Quand une marchandise entre dans l'Union européenne, trois questions l'attendent : qu'est-ce que c'est, d'où vient-elle, combien vaut-elle ? Ce chapitre t'apprend à calculer la valeur en douane, le droit, puis la TVA. Il te montre aussi ce que coûte un papier manquant. Les taux et les envois sont des exemples fictifs. Les vrais taux changent : on les cherche le jour même, sur le site officiel. Rien ici n'est un conseil juridique ou fiscal.
:::

:::objectifs
- Calculer une valeur en douane à l'entrée de l'Union.
- Calculer le droit, puis la TVA, dans le bon ordre.
- Expliquer pourquoi le code et l'origine changent le taux.
- Chiffrer l'attente d'un conteneur bloqué.
:::

## Combien vaut-elle, à la frontière ? {#S2}

:::definition id=def-valeur titre="Valeur en douane"
Le prix **vraiment payé** pour la marchandise, plus le transport et l'assurance **jusqu'au premier point d'entrée** dans l'Union. Le transport qui suit n'en fait pas partie, à condition d'être séparé sur les papiers. D'autres éléments s'ajoutent parfois, comme un moule que l'acheteur a fourni.
:::

:::exemple titre="La même machine, trois prix"
EXW 100, à bord 105, livrée 118. La valeur en douane change-t-elle selon la facture ?

--- solution ---

Non. Elle s'arrête toujours à la porte de l'Union. Avec EXW, il faut ajouter tout le voyage jusque-là. Avec le prix livré, il faut retirer ce qui vient après. L'Incoterm te dit d'où tu pars, pas où tu arrives.
:::

:::point id=P1 type=nombre reponse="42200" unite="euros"
Marchandise : 40 000 euros. Navire : 2 000. Assurance : 200. Camion après l'entrée dans l'Union : 500. Valeur en douane ?
:::

## Le droit, puis la taxe {#S3}

:::propriete id=prop-tva titre="Droit et TVA à l'importation"
Avec une valeur en douane $V$ et un droit de taux $d$ : le droit vaut $V \times d$, et la TVA de taux $t$ vaut $V \times (1+d) \times t$. En tout : $V \times (d + t + d \times t)$. La base de la TVA comprend aussi certains frais jusqu'à la première destination.
:::

:::demonstration de=prop-tva
La TVA porte sur la valeur **et** le droit, soit $V + V \times d = V \times (1+d)$. On multiplie par $t$, puis on ajoute le droit : $V \times d + V \times (1+d) \times t = V \times (d + t + d \times t)$. Le petit terme $d \times t$ est ce que l'on oublie quand on additionne les taux. Avec 5 % et 20 %, il vaut 1 %.
:::

:::attention
Pour une entreprise qui récupère sa TVA, seul le **droit** est un coût définitif. La TVA est au pire une avance. En France, elle se déclare et se déduit le plus souvent en même temps. Dans d'autres pays, il faut la sortir : renseigne-toi avant de commander.
:::

:::point id=P2 type=nombre reponse="10500" unite="euros"
Valeur en douane : 50 000 euros. Droit : 5 %. TVA à 20 %, sans autres frais. Montant de la TVA ?
:::

## Qu'est-ce que c'est, et d'où vient-il ? {#S4}

:::definition id=def-origine titre="Code et origine"
Le **code** dit ce qu'est la marchandise : matière, fonction, façon d'être faite. Ses six premiers chiffres sont communs à presque tous les pays. L'**origine** est le pays où elle a été faite, selon une règle propre à chaque produit. Ni le pays du vendeur, ni celui du départ ne suffisent. Ensemble, code et origine donnent le taux.
:::

:::exemple titre="Des héros, des poupées et 12 %"
En 2003, un tribunal américain doit classer des figurines de héros mutants. Pourquoi, et que décide-t-il ?

--- solution ---

Les poupées payaient un droit de 12 %, et une poupée représentait un humain. L'importateur a soutenu que ces personnages n'en étaient pas. Le tribunal l'a suivi : ce sont des jouets. Retiens la méthode : on lit la définition, puis on regarde l'objet. Pas l'inverse.
:::

:::point id=P3 type=nombre reponse="4800" unite="euros"
Une marchandise vaut 80 000 euros. Selon le code, le droit est de 10 % ou de 4 %. Quel est l'écart, en euros ?
:::

## Les papiers, et le prix de l'attente {#S5}

:::methode titre="Avant le départ"
- Facture : description précise, prix, monnaie, Incoterm, lieu.
- Liste de colisage : carton par carton, avec les poids.
- Preuve d'origine, si tu veux un taux réduit.
- Certificats propres au produit : à chercher par code.
- Le même mot pour la même chose, partout.
:::

:::exemple titre="Une feuille à 1 350 euros"
Un certificat oublié, trois jours offerts, dix jours d'attente à 180 euros. Que coûte-t-il ?

--- solution ---

Sept jours payants : 1 260 euros. Plus 90 euros pour refaire le papier : 1 350. Et ce n'est que le port. L'arrêt de l'usine, s'il y en a un, coûte presque toujours davantage.
:::

:::point id=P4 type=nombre reponse="650" unite="euros"
Le port offre 4 jours, puis demande 130 euros par jour. Le conteneur reste 9 jours. Combien paies-tu ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Un conteneur est bloqué »"
C'est ton premier jour. Par où commences-tu ?

--- solution ---

« Quel papier manque ? Qui peut l'écrire ? Combien coûte chaque jour, au port et à l'usine ? » Puis tu appelles dans cet ordre : celui qui a le papier, le déclarant, l'usine. On cherche le coupable plus tard, au calme.
:::

## Récapitulatif {#S7}

:::resume
- La valeur s'arrête à la porte de l'Union.
- La TVA porte aussi sur le droit.
- Le taux dépend du code et de l'origine.
- Une origine se gagne, elle ne se promène pas.
- Les papiers partent avant la marchandise.
- Un taux se cherche le jour même.
:::

:::references
- [douane-valeur] couvre : le calcul de la valeur en douane.
- [bofip-tva-import] couvre : la base de la TVA à l'importation.
- [toybiz-2003] couvre : la décision sur les figurines, et le taux des poupées.
- [access2markets] couvre : les droits et formalités, produit par produit.
:::
