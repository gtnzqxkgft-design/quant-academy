## 105 € dans un an {#S1}

:::presentation
Une tante retraitée, un luthier payé en dollars, un importateur de bandes dessinées : le dimanche, à table, tous parlent de taux et de change. Ce chapitre t'apprend à leur répondre en une minute, sans un mot de métier et sans rien dire de faux. Tu sauras pourquoi un vieux prêt se revend moins cher quand les taux montent, qui gagne quand l'euro bouge, et comment donner un avis qui tient debout.
:::

:::objectifs
- Trouver le prix d'un versement fixe quand le taux que l'on trouve ailleurs change.
- Expliquer ce mouvement à voix haute, sans jargon, avec un seul exemple chiffré.
- Dire qui gagne, qui perd et combien quand une monnaie bouge.
- Séparer un fait, un avis et un risque dans une dépêche.
:::

Toutes les personnes, les sociétés et les dépêches de ce chapitre sont fictives. Les versements arrivent en fin d'année ; on ignore les impôts, les frais et l'inflation. Chaque paiement promis est supposé certain : on isole l'effet du taux.

:::definition id=def-taux-exige titre="Taux exigé"
Le **taux exigé** pour un prêt est celui que l'on trouve ailleurs, au même moment, pour la même durée et le même risque.

Personne ne le fixe seul : il résulte de ce que prêteurs et emprunteurs acceptent ce jour-là.
:::

Une obligation est un prêt que l'on peut revendre. Ses versements sont écrits d'avance. Son prix, lui, se négocie chaque jour, et l'acheteur se pose une seule question : avec la même somme, aurais-je mieux ailleurs ?

:::definition id=def-prix-taux titre="Prix d'un versement fixe"
Le **prix** d'un versement dans un an est la somme qui, placée ailleurs au taux exigé, donnerait autant :
$$\text{prix} = \frac{\text{versement}}{1 + \text{taux exigé}}.$$

Le versement est fixe. Donc, si le taux exigé monte, le prix baisse ; s'il baisse, le prix monte.
:::

:::exemple titre="Le papier d'Odile"
Le papier d'Odile (exemple fictif) verse $105$ € dans un an. Elle l'a payé $100$ € hier, quand on trouvait $5$ % ailleurs. Ce matin, on trouve $6$ %.

--- solution ---
1. Hier : $105 / 1{,}05 = 100$ €.
2. Ce matin : $105 / 1{,}06 \approx 99{,}06$ €.
3. Contrôle : $99{,}06 \times 1{,}06 \approx 105{,}00$ €. L'acheteur gagne bien $6$ %.
4. Odile, si elle garde, touche $105$ € pour $100$ € payés : elle gagne $5$ %, comme prévu le premier jour.
:::

:::attention
« Les taux montent, donc mon obligation rapporte plus » est faux pour celui qui a déjà prêté à taux fixe. C'est vrai pour celui qui prête après la hausse.
:::

Vendre n'efface pas la baisse. Si Odile vend $99{,}06$ € et place cette somme à $6$ %, elle arrive à $105$ € au centime près, comme si elle avait gardé son papier.

:::point id=P1 type=nombre reponse="101.87" unite="€"
Exemple fictif, paiement supposé certain. Un papier verse $109$ € dans un an. Ailleurs, pour la même durée et le même risque, on trouve $7$ %. Quel est son prix, en € ? Arrondis au centime.
:::

## L'expliquer à Odile {#S2}

:::definition id=def-duree titre="Plus c'est long, plus le prix bouge"
Un versement prévu dans $n$ années se divise $n$ fois par $1$ plus le taux exigé :
$$\text{prix} = \frac{\text{versement}}{(1 + \text{taux exigé})^n}.$$

Pour une même hausse du taux, plus le versement est loin, plus la part de prix perdue est grande.
:::

:::exemple titre="Un an, puis dix ans"
Deux papiers (exemple fictif) versent chacun $100$ €, l'un dans un an, l'autre dans dix ans. Le taux exigé passe de $5$ à $6$ % pour les deux durées.

--- solution ---
1. Un an : $100 / 1{,}05 \approx 95{,}24$ €, puis $100 / 1{,}06 \approx 94{,}34$ €. Baisse : environ $0{,}9$ %.
2. Dix ans : $\dfrac{100}{1{,}05^{10}} \approx 61{,}39$ €, puis $\dfrac{100}{1{,}06^{10}} \approx 55{,}84$ €. Baisse : environ $9$ %.
3. Même hausse, effet presque dix fois plus grand.
:::

La plupart des obligations versent aussi des intérêts avant la fin. On donne un prix à chaque versement, puis on additionne. Le calcul complet, avec de longues durées, est dans le module sur les actions et les obligations.

:::attention
« J'attends la fin, donc je ne perds rien » mélange deux choses. Si l'emprunteur paie, on touche bien la somme promise. Mais on reste à l'ancien taux, et il faut pouvoir attendre : qui vend avant la fin vend au prix du jour.
:::

:::definition id=def-sans-jargon titre="Une explication sans jargon"
Une explication est **sans jargon** quand elle réunit trois qualités : des mots que l'autre emploie déjà, un seul exemple chiffré, et rien de faux.

Le **jargon** n'est pas un mot difficile : c'est un mot que l'autre ne peut pas utiliser. « Sensibilité » en est un, bien qu'il soit courant, car il a ici un sens technique.
:::

Quatre traductions utiles. *Rendement actuariel* : ce que le papier rapporte par an si on le garde jusqu'au bout. *Sensibilité* : de combien de pour cent son prix bouge quand le taux bouge d'un point. *Spread*, ou écart de taux : ce qu'un emprunteur moins sûr doit payer en plus. *Actualiser* : chercher la somme d'aujourd'hui qui vaut un versement futur.

:::exemple titre="Quatre phrases pour Odile"
Odile demande pourquoi personne ne lui paie son papier $100$ €.

--- solution ---
1. Ce qui est fixe : « Ton papier versera $105$ € dans un an, pas un euro de plus. »
2. Ce qui a bougé : « Ailleurs, depuis ce matin, on trouve mieux que ça. »
3. La réaction : « Alors un acheteur refuse de te le payer $100$ €. »
4. Le nouveau prix : « Il dira oui un peu moins cher, quand il gagnera autant qu'ailleurs. »
:::

Quand un chiffre ne parle pas, traduis-le en euros sur un cas proche. Un demi-point de plus sur une dette de $300\,000$ € dont le taux suit le marché, c'est $1\,500$ € d'intérêts en plus par an, si l'on doit cette somme toute l'année.

:::point id=P2 type=ensemble forme=numeros reponse="{2 ; 5}"
Un candidat (exemple fictif) explique à Odile pourquoi son obligation a baissé.

1. « Ton papier versera toujours la même chose. »
2. « Le rendement actuariel du marché a progressé. »
3. « Un papier neuf rapporte maintenant davantage. »
4. « Pour vendre le tien, il faut baisser un peu le prix. »
5. « La baisse dépend de sa sensibilité. »

Quelles phrases contiennent du jargon ? Écris les numéros.
:::

## Qui paie en dollars ? {#S3}

Un cours s'écrit ici en dollars pour un euro. « $1$ € vaut $1{,}05$ dollar » : pour passer des euros aux dollars, on multiplie ; pour revenir aux euros, on divise.

:::definition id=def-trois-questions titre="Les trois questions du change"
Avant de dire qui gagne et qui perd, réponds dans cet ordre :

1. Dans quelle **monnaie** est la facture ?
2. **Qui** la paie, et qui la reçoit ?
3. **Combien** d'euros avant, combien après ?

Celui qui paie dans une monnaie qui baisse y gagne ; celui qui la reçoit y perd. « Gagner » et « perdre » se jugent par rapport au cours d'avant, à prix inchangés et sans protection contre le change.
:::

:::exemple titre="Sacha paie, Marius reçoit"
$1$ € passe de $1{,}05$ à $1{,}12$ dollar (exemple fictif). Sacha doit $58\,800$ dollars à un éditeur. Un orchestre doit $11\,760$ dollars à Marius.

--- solution ---
1. Sacha payait $58\,800 / 1{,}05 = 56\,000$ € ; il paie $58\,800 / 1{,}12 = 52\,500$ €. Il économise $3\,500$ €.
2. Marius recevait $11\,760 / 1{,}05 = 11\,200$ € ; il reçoit $11\,760 / 1{,}12 = 10\,500$ €. Il perd $700$ €.
3. La même nouvelle, deux effets contraires : l'un paie en dollars, l'autre est payé en dollars.
:::

:::attention
La nationalité ne décide de rien. Un fournisseur américain qui facture en euros laisse son client français tranquille : c'est lui qui porte le risque de change.
:::

:::definition id=def-exposition titre="Exposition au dollar"
L'**exposition** au dollar est la différence entre les dollars reçus et les dollars payés sur la même période.

Quand le cours bouge, seule cette différence gagne ou perd. Si elle est positive, une hausse de l'euro coûte ; si elle est négative, une hausse de l'euro rapporte.
:::

:::exemple titre="Marius vend et achète en dollars"
Dans l'année (exemple fictif), Marius reçoit $105\,000$ dollars et paie $63\,000$ dollars de bois. Avant tous ces paiements, $1$ € passe de $1{,}05$ à $1{,}12$ dollar.

--- solution ---
1. Exposition : $105\,000 - 63\,000 = 42\,000$ dollars.
2. Avant : $42\,000 / 1{,}05 = 40\,000$ €. Après : $42\,000 / 1{,}12 = 37\,500$ €.
3. La hausse de l'euro lui coûte $2\,500$ €, et non les $6\,250$ € que perdent ses seules ventes.
:::

:::finance faits="eurusd_fin_2024,eurusd_fin_2025,eurusd_var_2025_pct"
Fin 2024, $1$ € valait $1{,}0406$ dollar ; fin 2025, $1{,}1747$ dollar. L'euro a gagné $12{,}89$ % sur le dollar en un an. Un livre à $20$ dollars est passé de $19{,}22$ à $17{,}03$ €, soit une baisse de $11{,}4$ %. Les deux pourcentages diffèrent : diviser un prix par $1{,}1289$ n'est pas lui retirer $12{,}89$ %.
:::

On peut aussi fixer son cours d'avance avec sa banque : tu le verras dans le module sur la trésorerie, les taux et le change.

:::point id=P3 type=nombre reponse="-2400" unite="€"
Exemple fictif. Une société française attend $72\,000$ dollars d'un client américain. Avant le paiement, $1$ € passe de $1{,}20$ à $1{,}25$ dollar. De combien d'euros sa recette varie-t-elle ? Écris le signe si c'est une baisse.
:::

## Un fait, un avis, un risque {#S4}

:::definition id=def-trois-parts titre="Fait, avis, risque"
- Un **fait** est daté, déjà arrivé, et l'on peut le vérifier.
- Un **avis** est ce que quelqu'un juge ou prévoit, même quand il prend un ton sûr.
- Un **risque** est un événement précis qui donnerait tort à cet avis.
:::

Une dépêche mêle souvent les trois. Certains mots trahissent un avis : « devrait », « sans doute », « paraît », « est désormais acquise ». D'autres annoncent un risque : « si », « sauf si ».

:::exemple titre="Une prévision contient un fait"
Dépêche fictive : « La banque centrale prévoit que les prix monteront moins vite l'an prochain. »

--- solution ---
1. Fait : la banque centrale a publié cette prévision. On peut aller la lire.
2. Avis : les prix monteront moins vite. Personne ne le sait encore.
3. Garde donc le nom de celui qui prévoit : sans lui, l'avis se fait passer pour un fait.
:::

Une banque centrale fixe le taux des prêts très courts entre elle et les banques. Les taux à dix ans, eux, dépendent aussi de ce que l'on attend pour les années suivantes : ils peuvent baisser le jour même où la banque centrale monte le sien.

:::exemple titre="Un avis en quatre phrases"
« Votre avis sur les taux ? » Dépêche fictive : jeudi, la banque centrale a porté son taux à $2{,}5$ %.

--- solution ---
1. Le fait : « Jeudi, la banque centrale a porté son taux à $2{,}5$ %. »
2. L'avis : « Je pense qu'elle s'arrêtera là cette année. »
3. La raison : « Car les prix ralentissent depuis le printemps. »
4. Le risque : « S'ils repartent, j'aurai tort. »
:::

:::attention
Un avis n'est pas un conseil. Tu dis ce que tu crois et ce qui te donnerait tort ; tu ne dis pas à quelqu'un ce qu'il doit acheter ou vendre.
:::

:::point id=P4 type=ensemble forme=numeros reponse="{1 ; 3}"
Dépêche fictive.

1. « Mercredi, le prix du cuivre a perdu $3$ %. »
2. « La demande restera faible tout l'hiver. »
3. « Un grand port a fermé lundi pour deux jours. »
4. « Le cuivre a sans doute touché son plus bas. »

Quelles phrases sont des faits ? Écris les numéros.
:::

## Comme en entretien {#S5}

Une question possible : « Expliquez-moi, comme à un proche, pourquoi une obligation baisse quand les taux montent. » On n'y cherche pas du vocabulaire. On cherche une personne qui comprend assez bien pour parler simplement, et qui ne ment pas pour simplifier.

:::exemple titre="Deux versements"
Une obligation (exemple fictif, paiement supposé certain) verse $4$ € dans un an et $104$ € dans deux ans. On trouve $5$ % ailleurs, sur un an comme sur deux.

--- solution ---
1. Premier versement : $4 / 1{,}05 \approx 3{,}81$ €.
2. Second versement : $\dfrac{104}{1{,}05^2} \approx 94{,}33$ €.
3. Prix : $98{,}14$ €. Il est sous $100$ €, car l'obligation verse $4$ € par an pour $100$ € prêtés, quand on trouve $5$ ailleurs.
:::

Entraîne-toi à voix haute, chronomètre en main. Enregistre-toi, réécoute une seule fois, et corrige une seule chose. Le mot à traquer est celui sur lequel un proche fronce les sourcils.

:::resume
- Le versement est fixe ; le prix bouge dans le sens contraire du taux exigé.
- Plus le versement est loin, plus une même hausse du taux mange une grande part du prix.
- Garder ne protège pas du manque à gagner ; vendre ne l'efface pas.
- Change : monnaie de la facture, qui paie, combien d'euros avant et après.
- Seule compte l'exposition : dollars reçus, moins dollars payés.
- Un avis complet : un fait daté, « je pense », une raison, ce qui donnerait tort.
:::

:::references
- [openstax-finance] couvre : le prix des obligations, le lien entre taux et prix, et les taux de change ; manuel gratuit, en anglais.
:::
