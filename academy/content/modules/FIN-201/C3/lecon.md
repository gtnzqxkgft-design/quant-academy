## Cinq mains levées {#S1}

:::presentation
« La banque prête à $4\ \%$, le projet rapporte $9\ \%$ : on y va. » Cette phrase a fait construire beaucoup de choses inutiles. Pour lui répondre, il faut un taux qui parle du projet, et non du prêteur. Ce chapitre fabrique ce taux : on mesure un risque, on lui donne un prix, on met la dette à sa place, puis on refuse d'appliquer le même chiffre à deux métiers différents.
:::

:::objectifs
- Dire d'où vient le taux exigé d'un projet, et pourquoi ce n'est pas celui de la banque.
- Calculer le coût des fonds propres par le MEDAF, en annonçant ses hypothèses.
- Enlever la dette d'un bêta, puis en remettre une autre.
- Calculer un CMPC aux valeurs de marché, et montrer pourquoi celles du bilan trompent.
- Donner à chaque projet le taux de son métier.
:::

Dans tout le chapitre, les sociétés sont fictives. Le taux sans risque est de $3\ \%$ et la prime de risque du marché de $5$ points : ce sont des hypothèses d'exercice, pas des chiffres du jour. Les flux tombent en fin d'année.

Ondarive gère des piscines pour des villes, sous contrat long, et possède quelques parcs d'attractions. On lui propose un parc à $100$ M€, qui rapporterait $9$ M€ par an, sans fin, après impôt. La banque prête tout, à $4\ \%$.

:::definition id=def-rendement-exige titre="Le rendement exigé"
Le **rendement exigé** d'un projet est celui que l'on attend d'un autre placement **de même risque**. Choisir le projet, c'est renoncer à cet autre placement : on parle donc du **coût du capital** (*cost of capital*).

Un projet crée de la valeur s'il rapporte plus que ce taux, c'est-à-dire si sa VAN, calculée à ce taux, est positive.
:::

Pourquoi la banque se contente-t-elle de $4\ \%$ ? Parce qu'elle est payée la première, par tout le groupe. Si le parc a une mauvaise année, les piscines paient à sa place. Le risque n'a pas disparu : il est passé aux actionnaires.

:::exemple titre="La pluie, vue des deux côtés"
Exemple fictif, sans impôt. Une année sur deux, le parc rapporte $1$ M€ ; l'autre, $17$ M€. L'emprunt de $100$ M€ coûte $4$ M€ d'intérêts. Que reçoit chacun ?

--- solution ---

1. La banque : $4$ M€ chaque année.
2. Les actionnaires : $1 - 4 = -3$ M€, ou $17 - 4 = 13$ M€. En moyenne, $5$ M€.
3. L'écart entre bonne et mauvaise année est de $16$ M€, avec ou sans la banque. Les actionnaires le portent en entier.
:::

:::attention
Payer comptant ne change rien au taux exigé. L'argent en caisse appartient aux actionnaires. Rendu, il rapporterait ailleurs, à risque égal, le même rendement exigé. Il n'envoie pas de facture ; il a quand même un coût.
:::

:::point id=P1 type=nombre reponse="-5" unite="M€"
Exemple fictif, impôt ignoré. Une usine de glaces coûte $55$ M€ et rapporterait $5{,}5$ M€ par an, sans fin. La banque prête à $5\ \%$. En bourse, un placement de même risque rapporte $11\ \%$. Quelle est la VAN de l'usine, en M€ ? Écris le signe moins si elle est négative.
:::

## Combien de points de plus ? {#S2}

« Plus risqué » ne suffit pas : il faut un nombre. On regarde comment le placement réagit quand toute la bourse bouge.

:::definition id=def-beta titre="Le bêta"
Le **bêta** $\beta$ d'une action dit de combien elle bouge, en moyenne, quand la bourse bouge de $1\ \%$.

- Bêta $1$ : comme la bourse. Bêta $1{,}4$ : $1{,}4$ fois plus. Bêta $0$ : aucun lien avec elle.
- C'est une moyenne sur beaucoup de périodes. Un jour donné, l'action peut faire tout autre chose.
:::

L'estimer à partir de vrais cours demande des outils que tu verras plus tard. Ici, il est donné.

:::definition id=def-medaf titre="Le MEDAF"
Le **MEDAF**, modèle d'évaluation des actifs financiers (*CAPM*), donne le rendement exigé par les actionnaires, ou **coût des fonds propres** :

$k_e = r_f + \beta \times \text{prime}$

- $r_f$ : le **taux sans risque**, ici $3\ \%$.
- $\text{prime}$ : la **prime de risque du marché**, ce que l'on attend de la bourse entière **en plus** de $r_f$, ici $5$ points.
:::

La formule est démontrée dans un prochain module. On peut déjà voir d'où elle vient, avec deux placements.

:::exemple titre="Fabriquer un bêta de 1,4"
Exemple fictif. Un compte sans risque rapporte $3\ \%$ ; un fonds qui copie la bourse, $8\ \%$ en moyenne. Tu as $100$ €. Que rapporte un mélange de bêta $1{,}4$ ?

--- solution ---

1. Emprunte $40$ € à $3\ \%$ et place $140$ € dans le fonds. Quand la bourse perd $10\ \%$, tu perds $14$ € sur tes $100$ : ton bêta est de $1{,}4$.
2. Gain attendu : $140 \times 8\ \% - 40 \times 3\ \% = 10$ €, soit $10\ \%$.
3. La formule dit la même chose : $3 + 1{,}4 \times 5 = 10\ \%$. Une action de même bêta doit promettre au moins autant, sinon ce mélange fait mieux.
:::

Ce calcul suppose que l'on peut emprunter au taux sans risque, et que seul le bêta compte dans le risque. La seconde hypothèse est la plus discutée ; elle attendra.

:::finance faits="spy_cagr_2015_2025_pct"
SPY, un fonds qui copie la bourse américaine, a gagné 14,72 % par an du 31 décembre 2015 au 31 décembre 2025, en dollars, dividendes réinvestis. Ce n'est pas la prime de risque : c'est ce qui est arrivé, pas ce que l'on attend. Prendre ce passé pour règle ferait exiger près de $20\ \%$ d'une société de bêta $1{,}4$. Mesuré juste après un krach, le même calcul donnerait presque rien, au moment où les acheteurs exigent le plus.
:::

:::point id=P2 type=nombre reponse="7.5" unite="%"
Exemple fictif. Taux sans risque : $3\ \%$. Prime de risque du marché : $5$ points. Quand la bourse monte de $5\ \%$, une action monte en moyenne de $4{,}5\ \%$. Quel rendement ses actionnaires exigent-ils, en % ?
:::

## Enlever la dette, la remettre {#S3}

Nautelle ne gère que des piscines : bêta $1{,}6$. Vertigel n'a que des parcs : bêta $1{,}4$. Les piscines seraient plus risquées que les parcs ? Non : Nautelle a autant de dette que d'actions, et Vertigel aucune.

Notations : $D$ est la dette financière nette, $E$ la valeur des actions **en bourse**, $\beta_E$ le bêta de l'action, $\beta_A$ le **bêta d'actif**, celui du métier seul. Quand une société n'a que des actions et une dette, $E + D$ est sa valeur d'entreprise (VE).

:::propriete id=prop-beta titre="Passer du métier à l'action"
S'il n'y a pas d'impôt, et si la dette est sans risque (son bêta est nul) :

$\beta_E = \beta_A \left(1 + \dfrac{D}{E}\right)$ et $\beta_A = \dfrac{\beta_E}{1 + D/E}$

**Désendetter** un bêta, c'est passer de $\beta_E$ à $\beta_A$. **Réendetter**, c'est l'inverse, avec la dette d'une autre société.
:::

:::demonstration de=prop-beta
**Idée.** On compte des euros. Tout ce que gagne l'activité va à la dette ou aux actions, et la dette ne bouge pas.

1. L'activité vaut $E + D$. Quand la bourse gagne $1\ \%$, elle gagne $\beta_A\ \%$, soit $\dfrac{\beta_A}{100} (E + D)$ euros.
2. Les actions gagnent $\beta_E\ \%$, soit $\dfrac{\beta_E}{100} E$ euros. La dette, sans risque, gagne $0$.
3. Les deux comptes sont égaux : $\beta_E E = \beta_A (E + D)$.
4. On divise par $E$ : $\beta_E = \beta_A \left(1 + \dfrac{D}{E}\right)$.
:::

:::exemple titre="Comparer Nautelle et Vertigel"
Lequel des deux métiers secoue le plus ?

--- solution ---

1. Nautelle : $\dfrac{D}{E} = 1$, donc $\beta_A = \dfrac{1{,}6}{2} = 0{,}8$.
2. Vertigel n'a pas de dette : $\beta_A = 1{,}4$.
3. Sans dette, les piscines exigent $3 + 0{,}8 \times 5 = 7\ \%$, et les parcs $3 + 1{,}4 \times 5 = 10\ \%$.
:::

Une société à plusieurs métiers a pour bêta d'actif la moyenne de ceux de ses métiers, pesée par leur valeur. Ondarive vaut $600$ M€ : $400$ de piscines et $200$ de parcs. Son bêta d'actif est $\dfrac{400 \times 0{,}8 + 200 \times 1{,}4}{600} = 1{,}0$. Avec $200$ M€ de dette et $400$ d'actions, le bêta de son action est $1{,}0 \times 1{,}5 = 1{,}5$, et $k_e = 10{,}5\ \%$.

:::attention
Il existe une autre version, qui tient compte de l'impôt : $\beta_E = \beta_A \left(1 + (1 - \tau) \dfrac{D}{E}\right)$. Chacune a ses hypothèses. Dis laquelle tu prends, et garde la même pour désendetter et pour réendetter.
:::

:::point id=P3 type=nombre reponse="2.1"
Exemple fictif, sans impôt, avec une dette sans risque. Une chaîne de patinoires a un bêta de $1{,}56$ et une dette de $0{,}3$ fois ses fonds propres, en valeur de marché. Une autre chaîne fait le même métier, avec une dette de $0{,}75$ fois ses fonds propres. Quel bêta attends-tu pour l'action de la seconde ? Arrondis au dixième.
:::

## L'addition de l'année {#S4}

Une entreprise sert deux sortes de financeurs. On sait ce qu'exigent les actionnaires. Reste la dette.

:::definition id=def-cout-dette titre="Le coût de la dette"
Le **coût de la dette** $k_d$ est le taux que les prêteurs demanderaient **aujourd'hui** à l'entreprise, pour une durée comparable. Ce n'est pas le taux des vieux contrats.

Les intérêts réduisent le bénéfice imposable. Si l'entreprise paie assez d'impôt, la dette lui coûte $k_d (1 - \tau)$, où $\tau$ est le taux de l'impôt.
:::

:::finance faits="is_taux_normal_pct"
En France, le taux normal de l'impôt sur les sociétés est de 25 %. Un emprunt à $4\ \%$ coûte donc $3\ \%$ après impôt à une société bénéficiaire. Une société en perte ne gagne rien cette année-là : on ne réduit pas un impôt que l'on ne paie pas.
:::

:::definition id=def-cmpc titre="Le coût moyen pondéré du capital"
Le **CMPC** (*WACC*) est le rendement moyen exigé par tous ceux qui financent l'entreprise :

$\text{CMPC} = \dfrac{E}{E + D} \times k_e + \dfrac{D}{E + D} \times k_d (1 - \tau)$

$E$ et $D$ sont des **valeurs de marché**.
:::

Pourquoi le marché, et pas le bilan ? Les capitaux propres du bilan disent ce que les actionnaires ont versé ou laissé dans l'entreprise, au fil des ans. Un nouvel actionnaire, lui, paie le cours de bourse. C'est sur cette somme qu'il attend $k_e$.

:::exemple titre="Ondarive, au marché puis au bilan"
Exemple fictif. Actions : $400$ M€ en bourse, $100$ M€ au bilan. Dette : $200$ M€. $k_e = 10{,}5\ \%$, $k_d = 4\ \%$, impôt $25\ \%$. Quel est le CMPC ?

--- solution ---

1. Poids : $\dfrac{400}{600} = \dfrac{2}{3}$ et $\dfrac{200}{600} = \dfrac{1}{3}$.
2. Dette après impôt : $4 \times 0{,}75 = 3\ \%$.
3. CMPC : $\dfrac{2}{3} \times 10{,}5 + \dfrac{1}{3} \times 3 = 7 + 1 = 8\ \%$.
4. Au bilan, les poids deviennent $\dfrac{1}{3}$ et $\dfrac{2}{3}$ : on trouverait $5{,}5\ \%$. Ce taux ne correspond à rien que quelqu'un exige.
:::

Le bilan ne trompe pas dans un sens fixe. Si les actions valent en bourse moins que leur valeur au bilan, il donne un CMPC trop haut.

:::attention
On laisse ici les provisions pour retraites hors des poids : c'est une simplification. Pour la dette, on prend souvent le montant du bilan : il reste proche du marché tant que les taux et la santé de l'entreprise ont peu changé.
:::

:::point id=P4 type=nombre reponse="9.75" unite="%"
Exemple fictif. Les actions d'une société valent $280$ M€ en bourse et $80$ M€ au bilan. Sa dette est de $120$ M€. Ses actionnaires exigent $12\ \%$, la banque prête aujourd'hui à $6\ \%$ avant impôt, et l'impôt est de $25\ \%$. Quel est le CMPC, en % ? Arrondis au centième.
:::

## Pause : le dossier Astrévane {#S5}

Astrévane (exemple fictif) fabrique des viseurs d'étoiles pour satellites. Ses $25$ millions d'actions cotent $30$ €, soit $750$ M€. Dette nette : $150$ M€. Capitaux propres au bilan : $300$ M€. Ses flux ont été calculés au chapitre précédent : $33{,}0$ ; $43{,}8$ ; $50{,}5$ M€. Il manque leur taux.

:::exemple titre="Des cousines cotées au CMPC"
Trois sociétés font le même métier, en M€. Calorbe : bêta $1{,}14$, dette $160$, actions $800$. Vexaline : $1{,}50$, $450$, $900$. Solmirane : $1{,}05$, $0$, $500$. Astrévane emprunte à $4\ \%$ ; impôt $25\ \%$.

--- solution ---

1. Bêtas d'actif : $\dfrac{1{,}14}{1{,}2} = 0{,}95$ ; $\dfrac{1{,}50}{1{,}5} = 1{,}00$ ; $1{,}05$. Médiane : $1{,}00$.
2. Dette d'Astrévane : $\dfrac{150}{750} = 0{,}2$. Donc $\beta_E = 1{,}00 \times 1{,}2 = 1{,}2$.
3. $k_e = 3 + 1{,}2 \times 5 = 9\ \%$.
4. CMPC : $\dfrac{750 \times 9 + 150 \times 3}{900} = 8{,}0\ \%$. Avec le bilan, on aurait trouvé $7{,}0\ \%$.
:::

Le même calcul, en quelques lignes. Il servira pour n'importe quel dossier.

:::python
```python
from statistics import median

cousines = {"Calorbe": (1.14, 160, 800),
            "Vexaline": (1.50, 450, 900),
            "Solmirane": (1.05, 0, 500)}
actifs = []
for nom, (beta, dette, actions) in cousines.items():
    beta_a = beta / (1 + dette / actions)
    actifs.append(beta_a)
    print(nom, round(beta_a, 2))

def cmpc(beta_a, dette, actions, kd=4, impot=0.25):
    ke = 3 + beta_a * (1 + dette / actions) * 5
    return (actions * ke + dette * kd * (1 - impot)) / (actions + dette)

print("Astrévane :", round(cmpc(median(actifs), 150, 750), 1))
print("actions à 600 :", round(cmpc(median(actifs), 150, 600), 1))
print("dette à 6 % :", round(cmpc(median(actifs), 150, 750, kd=6), 2))
```
```sortie
Calorbe 0.95
Vexaline 1.0
Solmirane 1.05
Astrévane : 8.0
actions à 600 : 8.0
dette à 6 % : 8.25
```
:::

La deuxième ligne répond à une bonne objection : on pèse avec un cours que l'on va contester ensuite. Ici, repeser les actions à $600$ M€ laisse le CMPC à $8{,}0\ \%$, parce que $k_e$ se recalcule en même temps.

:::attention
« La dette est moins chère que les actions, donc plus de dette fait baisser le CMPC. » Porte $\dfrac{D}{E}$ à $0{,}5$ : le bêta de l'action monte à $1{,}5$ et $k_e$ à $10{,}5\ \%$. Le CMPC reste à $\dfrac{10{,}5 + 0{,}5 \times 3}{1{,}5} = 8{,}0\ \%$. Il est exactement constant ici parce que la dette coûte $3\ \%$ après impôt, comme le taux sans risque. En vrai, l'impôt évité et les coûts de détresse le font bouger.
:::

Tu connais une autre façon de trouver $k_e$ : la seconde proposition de Modigliani et Miller, sans impôt. Elle donne $8 + (8 - 4) \times 0{,}2 = 8{,}8\ \%$, et non $9$. L'écart vient de la dette : la formule du bêta la suppose sans risque, alors qu'elle est prêtée à $4\ \%$ et non à $3$. C'est l'approximation habituelle ; mieux vaut la connaître que la cacher.

Dernière question du dossier : où est passé l'impôt évité par les intérêts ? Le flux disponible pour l'entreprise est taxé comme s'il n'y en avait pas.

:::propriete id=prop-deux-chemins titre="Deux chemins, une seule valeur"
Sur une année, soit $F$ le flux disponible pour l'entreprise, revente comprise, calculé sans tenir compte des intérêts. L'entreprise paie assez d'impôt pour profiter de leur déduction. Alors ces deux calculs donnent la même valeur des actions $E$ :

- le flux **de l'entreprise**, au CMPC, moins la dette : $E = \dfrac{F}{1 + \text{CMPC}} - D$ ;
- le flux **des actionnaires**, au coût des fonds propres : $E = \dfrac{F + \tau k_d D - (1 + k_d) D}{1 + k_e}$.

Le CMPC doit être calculé avec les poids $E$ et $D$.
:::

:::demonstration de=prop-deux-chemins
**Idée.** Le même flux paie tout le monde. On écrit ce que chacun reçoit, puis on additionne.

1. Les actionnaires reçoivent $F + \tau k_d D - (1 + k_d) D$ : le flux, plus l'impôt évité, moins ce que reprend la banque. Leurs actions valent $E$ si cette somme est égale à $E(1 + k_e)$.
2. On isole $F$ : $F = E(1 + k_e) + D\left(1 + k_d(1 - \tau)\right)$.
3. On développe : $F = (E + D) + E k_e + D k_d (1 - \tau)$.
4. Or $E k_e + D k_d (1 - \tau) = (E + D) \times \text{CMPC}$ : c'est la définition du CMPC. Donc $F = (E + D)(1 + \text{CMPC})$.
5. On divise, puis on retire $D$ : c'est le premier chemin.
:::

:::exemple titre="Une société miniature"
Exemple fictif, en M€. $D = 100$, $k_d = 4\ \%$, $k_e = 9\ \%$, impôt $25\ \%$, CMPC $8\ \%$, et $F = 648$ dans un an.

--- solution ---

1. Premier chemin : $\dfrac{648}{1{,}08} - 100 = 600 - 100 = 500$.
2. Second chemin : $648 + 1 - 104 = 545$, puis $\dfrac{545}{1{,}09} = 500$.
3. L'impôt évité, $1$ M€, est dans le **taux** du premier chemin et dans le **flux** du second. Le mettre dans les deux donnerait $\dfrac{649}{1{,}08} - 100 = 500{,}9$ : près d'un million inventé.
:::

:::point id=P5 type=nombre reponse="467.5" unite="M€"
Exemple fictif, une seule année. Le flux disponible pour l'entreprise, revente comprise, sera de $675$ M€ dans un an ; il est taxé comme s'il n'y avait pas d'intérêts. La société doit $200$ M€ à $5\ \%$, et son bénéfice est imposé à $25\ \%$. Combien restera-t-il aux actionnaires dans un an, la banque remboursée, en M€ ?
:::

## Un taux par métier {#S6}

Le CMPC d'Ondarive est de $8\ \%$. Balthazar en conclut que le parc à $9\ \%$ passe. C'est la dernière erreur, et la plus répandue.

:::propriete id=prop-risque-projet titre="Le taux du projet"
Un projet s'actualise au taux qui correspond à **son** risque, quel que soit celui qui le réalise. Le CMPC d'une entreprise convient à un projet si celui-ci a le même métier et le même financement que l'entreprise.

Sinon : on prend le bêta d'actif de sociétés cotées du même métier, on y ajoute la dette prévue pour le projet, et on calcule son propre taux.
:::

:::exemple titre="Le parc et la piscine"
Exemple fictif. Ondarive étudie deux projets de $100$ M€, payés sans dette. Le parc rapporte $9$ M€ par an, sans fin ; une nouvelle piscine, $7{,}5$ M€. Que donnent le CMPC du groupe et le taux de chaque métier ?

--- solution ---

1. À $8\ \%$, le taux du groupe : le parc vaut $\dfrac{9}{0{,}08} = 112{,}5$ M€, la piscine $\dfrac{7{,}5}{0{,}08} = 93{,}75$ M€. On accepte le parc et on refuse la piscine.
2. Au taux des parcs, $10\ \%$ : $\dfrac{9}{0{,}10} = 90$ M€. Le parc détruit $10$ M€.
3. Au taux des piscines, $7\ \%$ : $\dfrac{7{,}5}{0{,}07} \approx 107{,}1$ M€. La piscine en crée environ $7$.
4. Les deux décisions s'inversent.
:::

Répétée dix ans, l'erreur change l'entreprise. Un taux unique laisse entrer les projets risqués et repousse les projets calmes. Le groupe devient plus risqué sans que personne ne l'ait voté, et son propre CMPC finit par monter.

:::attention
Le taux ne dépend pas de l'acheteur. Une société de piscines dont le capital coûte $7\ \%$ ne peut pas payer un parc plus cher qu'une autre, sous prétexte que son argent est bon marché. Une fois acheté, le parc reste un parc.
:::

:::point id=P6 type=nombre reponse="-10" unite="M€"
Exemple fictif. Un groupe d'imprimeries a un CMPC de $8\ \%$. Il étudie un studio de jeux de société à $90$ M€, payé sans dette, qui rapporterait $8{,}8$ M€ par an, sans fin. Les studios cotés ont un bêta d'actif de $1{,}6$. Taux sans risque : $3\ \%$. Prime de risque du marché : $5$ points. Quelle est la VAN du studio, en M€ ? Écris le signe moins si elle est négative.
:::

## Comme en entretien {#S7}

Devant une question sur un taux, demande d'abord : le risque **de quoi** ? D'un métier, d'une action, d'un groupe, d'un projet ? La moitié des erreurs vient de là.

:::exemple titre="« Notre CMPC est de 8 %. Pourquoi refuser un projet à 9 % ? »"
Un groupe de piscines et de parcs (exemple fictif) étudie un parc.

--- solution ---

1. **Comment y penser.** Un CMPC est une moyenne. Le projet, lui, n'est pas moyen.
2. Bêta d'actif des parcs : $1{,}4$. Taux exigé : $10\ \%$. Le projet rapporte $9\ \%$.
3. **À voix haute.** « Les $8\ \%$ mélangent un métier calme et un métier agité. Celui-ci est le plus agité, et il exige $10\ \%$. À $9$, il détruit de la valeur, sauf si on l'achète dix pour cent moins cher. »
:::

:::exemple titre="« La dette est moins chère que les actions. Pourquoi ne pas s'endetter au maximum ? »"
Une société de bêta d'actif $1{,}0$ (exemple fictif) passe d'une dette de $0{,}25$ à $1$ fois ses fonds propres. Sa dette coûte $3\ \%$ après impôt.

--- solution ---

1. **Comment y penser.** La dette change, donc $k_e$ se recalcule.
2. Avant : $k_e = 3 + 1{,}25 \times 5 = 9{,}25\ \%$. En le gardant, on trouverait un CMPC de $6{,}1\ \%$.
3. Après : $k_e = 3 + 2 \times 5 = 13\ \%$. CMPC : $\dfrac{13 + 3}{2} = 8{,}0\ \%$, comme avant.
4. **À voix haute.** « Chaque euro de dette rend les actions plus risquées, donc plus chères. Dans ce modèle, les deux effets se compensent. Le vrai gain vient de l'impôt évité, et il faut le comparer aux coûts de détresse. »
:::

:::exemple titre="« D'où vient votre prime de risque ? »"
--- solution ---

1. **Comment y penser.** On ne te demande pas le bon chiffre : personne ne l'a. On teste ta franchise.
2. **À voix haute.** « C'est une hypothèse, et je l'annonce. Je peux la tirer d'une longue histoire ou des prix d'aujourd'hui, et les deux ne donnent pas la même chose. Je montre donc toujours le résultat avec un point de plus et un point de moins. »
:::

:::resume
- Le taux exigé vient du risque du projet, pas de celui qui prête.
- MEDAF : $k_e = r_f + \beta \times \text{prime}$. La prime est une hypothèse sur l'avenir, à annoncer.
- $\beta_E = \beta_A \left(1 + \dfrac{D}{E}\right)$, sans impôt et avec une dette sans risque. On enlève une dette avant d'en remettre une autre.
- Coût de la dette : le taux d'aujourd'hui, multiplié par $1 - \tau$ si l'entreprise paie assez d'impôt.
- CMPC : une moyenne pesée aux valeurs de marché. Quand la dette change, $k_e$ se recalcule.
- L'impôt évité est dans le taux (flux de l'entreprise) ou dans le flux (actionnaires), pas dans les deux.
- Un métier, un taux. Le CMPC du groupe ne sert qu'aux projets qui lui ressemblent.
:::

:::references
- [vernimmen] couvre : le coût du capital, le bêta et le CMPC, présentation française.
- [mit-15-401] couvre : le coût d'opportunité du capital, le MEDAF et le choix du taux d'un projet, en anglais.
- [bma-corporate-finance] couvre : le coût du capital d'un projet, les bêtas désendettés et le CMPC, en anglais.
:::
