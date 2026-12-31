## « C'est votre note » {#S1}

:::presentation
Une donnée part de toi, change de mains, change parfois de sens, puis revient sous la forme d'une réponse : un prêt, un prix, un refus. Ce chapitre suit ce chemin. Il montre comment un fichier sans nom peut désigner quelqu'un, ce que la justice européenne a dit d'une note de crédit, et trois principes du droit européen à appliquer avant de collecter.
:::

:::objectifs
- Suivre une donnée, de la personne à celui qui décide.
- Estimer combien de personnes restent possibles dans un fichier sans nom.
- Dire quand une note pèse comme une décision.
- Appliquer trois principes : limitation des finalités, minimisation, encadrement des décisions automatisées.
:::

## Le trajet d'une donnée {#S2}

:::definition id=def-sortes titre="Donnée, observée, déduite"
Une information est **donnée** quand la personne l'écrit, **observée** quand une machine la relève, **déduite** quand un calcul la fabrique à partir des autres. Une information déduite peut être fausse, même si tout ce qui a servi au calcul est vrai.
:::

:::methode titre="Suivre une donnée"
1. Nommer la personne et l'information de départ.
2. Noter chaque main par laquelle elle passe.
3. Repérer l'étape où un calcul ajoute une interprétation.
4. Finir par la réponse que la personne reçoit.
:::

:::exemple titre="Deux vagues de partenaires"
Une application inventée envoie une donnée à 7 partenaires. Chacun la transmet à 2 autres, tous différents. Combien de partenaires l'ont ? Que deviennent ces copies si l'on supprime son compte ?

--- solution ---

$7 + 7 \times 2 = 21$. Supprimer son compte ne dit rien, à soi seul, des 21 copies. Demander l'effacement de ses données est une autre démarche. Si l'application les efface à la suite de cette demande, elle doit en principe en avertir ceux à qui elle les a transmises, ici les 7 premiers. Elle en est dispensée si c'est impossible ou si l'effort est disproportionné. C'est l'article 19 du RGPD, le règlement européen sur les données personnelles.
:::

:::point id=P1 type=nombre reponse="15" unite="entreprises"
Une application envoie ta position à 3 entreprises. Chacune la transmet à 4 autres, toutes différentes. Combien d'entreprises l'ont reçue, sans compter l'application ?
:::

## Croiser, c'est reconnaître {#S3}

:::definition id=def-croiser titre="Croiser des données"
Mettre ensemble plusieurs informations, ou plusieurs fichiers, pour réduire le nombre de personnes possibles. Quand il n'en reste qu'une, la ligne parle d'elle, avec ou sans nom.
:::

:::propriete id=prop-filtres titre="Des filtres qui se suivent"
Si une personne sur $a$ a un premier trait, une sur $b$ un second, et si les deux traits sont sans lien, il reste environ $n \div (a \times b)$ personnes sur $n$.
:::

:::attention
« Sans lien » compte. Dans une ville étudiante, avoir vingt ans et être étudiant vont souvent ensemble : le second filtre retire alors moins de monde que prévu.
:::

:::point id=P2 type=nombre reponse="30" unite="habitants"
Une ville inventée a 6 000 habitants. Une personne sur 10 a ton métier, une sur 20 a ton âge, sans lien entre les deux. Combien ont les deux ?
:::

## La note et la décision {#S4}

:::definition id=def-rgpd titre="Décision automatisée, selon l'article 22 du RGPD"
Le RGPD, règlement général sur la protection des données, est le texte européen sur les données personnelles. Son article 22 vise une décision qui remplit deux conditions :

- elle est fondée **exclusivement** sur un traitement automatisé ;
- elle produit des effets juridiques pour la personne, ou l'affecte de façon significative et similaire.
:::

:::propriete id=prop-effets titre="Ce que l'article 22 change"
La personne a le droit de ne pas être soumise à une telle décision. Il y a trois exceptions : la décision est nécessaire à un contrat avec elle, une loi l'autorise, ou elle a donné son consentement explicite.

Dans les cas du contrat et du consentement, elle garde au moins le droit d'obtenir une intervention humaine, de donner son point de vue et de contester la décision (§3). Dans le cas de la loi, c'est cette loi qui doit prévoir des mesures de protection.
:::

:::exemple titre="Le cas Schufa"
Schufa, une agence allemande, note la capacité à rembourser. Elle plaide qu'elle prépare seulement le travail, et que la banque décide. Que répond la Cour de justice de l'Union européenne, le 7 décembre 2023 ?

--- solution ---

Si la banque s'appuie fortement sur la note, la calculer est déjà une décision automatisée au sens de l'article 22. La Cour écarte l'argument de l'agence, car il laisserait un trou dans la protection des personnes. Des avocats d'affaires critiquent cette lecture large : selon eux, le RGPD devient un droit de la consommation, loin de la vie privée.
:::

:::propriete id=prop-poids titre="Le poids plutôt que l'étiquette"
Appeler une note « avis » ou « conseil » ne suffit pas à la mettre hors du droit. La question est l'appui que prend sur elle celui qui répond à la personne.
:::

:::attention
La part des cas où la réponse va dans le sens de la note est un indice, pas une preuve, ni un seuil fixé par la Cour. Un employé qui lit chaque dossier peut souvent arriver au même avis que la note. Il faut donc regarder comment la décision est prise.
:::

:::point id=P3 type=nombre reponse="95" unite="%"
Une banque inventée reçoit 80 dossiers mal notés et en refuse 76. Dans quelle part des cas va-t-elle dans le sens de la note ?
:::

## Trois principes, trois questions {#S5}

:::definition id=def-principes titre="Deux principes de l'article 5 du RGPD"
**Limitation des finalités** (article 5, §1, b) : on collecte une donnée pour un but précis, annoncé et légitime, et on ne la réutilise pas d'une façon incompatible avec ce but.

**Minimisation des données** (article 5, §1, c) : on s'en tient aux données adaptées et nécessaires à ce but.
:::

:::methode titre="Trois principes à appliquer"
1. **Limitation des finalités** : à quoi sert cette donnée, et la personne le sait-elle ?
2. **Minimisation** : peut-on atteindre ce but avec moins ?
3. **Encadrement des décisions automatisées** (article 22) : un calcul tranche-t-il seul, avec un effet important ? Si oui, qui peut intervenir et corriger ?
:::

:::attention
L'arrêt Schufa éclaire une partie de la troisième question : à quel moment la décision est prise. Le droit d'obtenir une intervention humaine vient du texte de l'article 22, §3. Ce chapitre résume ces articles : pour un cas réel, on lit le règlement, ou l'on demande à un juriste.
:::

:::exemple titre="Une salle de sport"
Une salle inventée veut limiter le nombre de personnes présentes. Elle propose de relever les empreintes à l'entrée. Applique les trois principes.

--- solution ---

Finalité : compter des présents. Minimisation : un compteur à la porte suffit, l'empreinte est de trop. Décision automatisée : une porte qui se bloque quelques minutes n'a sans doute pas l'effet important que demande l'article 22 ; prévoir un employé qui puisse l'ouvrir reste une bonne idée. La salle peut répondre que l'empreinte évite le prêt de cartes : c'est un autre but, qu'il faut alors annoncer et discuter.
:::

:::point id=P4 type=nombre reponse="25" unite="%"
Un formulaire demande 12 informations. Le service en utilise 9. Quelle part du formulaire est de trop ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Faut-il laisser un algorithme trier les demandes de prêt ? »"
On donne la meilleure raison de chaque côté, puis une condition que l'on peut vérifier.

--- solution ---

« Pour : un calcul va vite et applique la même règle à chaque dossier. Contre : une erreur se répète, et la personne ne sait plus à qui parler. Je dirais oui, à condition qu'un employé lise le dossier et puisse changer la réponse. Je compterais aussi combien de fois il le fait : s'il ne le fait presque jamais, je veux savoir pourquoi. »
:::

## Récapitulatif {#S7}

:::resume
- Une information est donnée, observée ou déduite.
- Un fichier sans nom peut désigner quelqu'un par croisement.
- L'article 22 vise une décision entièrement automatisée, à effet important.
- Arrêt Schufa : une note sur laquelle on s'appuie fortement peut être cette décision.
- Avant de collecter : quel but, le moins de données possible, qui corrige.
:::

:::references
- [ao-shearman-schufa-2023] couvre : l'arrêt du 7 décembre 2023 et la critique de sa lecture large. En anglais.
- [matheson-schufa] couvre : l'argument de Schufa et la raison de son rejet. En anglais.
:::
