## « Vous avez 540 millions » {#S1}

:::presentation
Un maire veut $30$ millions pour refaire un quai. Il a vu sur internet que ta banque avait $540$ millions de dépôts. « Prenez-les dedans. » Sa phrase paraît évidente, et elle est fausse. Pour lui répondre, il faut lire un bilan de l'autre côté du guichet : là où l'argent des clients est une dette, et où leurs dettes sont une richesse.
:::

:::objectifs
- Ranger une ligne du bilan d'une banque, et retrouver ses fonds propres.
- Suivre un crédit, de la signature au paiement, et dire ce qui empêche une banque de prêter sans fin.
- Calculer une marge d'intérêt, puis un résultat avant impôt, et l'effet d'une hausse des taux.
- Dire qui perd en premier quand l'actif d'une banque baisse, et combien.
:::

Tu connais déjà le bilan d'une entreprise : à gauche ce qu'elle possède, à droite d'où vient l'argent. La règle ne change pas. Ce sont les lignes qui surprennent.

:::definition id=def-bilan-banque titre="Le bilan d'une banque"
- **Crédits** (*loans*) : ce que les clients rendront à la banque. C'est un actif.
- **Titres** (*securities*) : les obligations que la banque a achetées. C'est un actif.
- **Réserves** (*reserves*) : l'argent de la banque, sur son compte à la banque centrale, avec les billets qu'elle détient. C'est un actif.
- **Dépôts** (*deposits*) : ce que la banque rendra à ses clients. C'est une **dette**.
- **Fonds propres** (*equity*) : ce que les propriétaires ont apporté ou laissé. C'est le nom que les banquiers donnent aux capitaux propres.
:::

La Banque des Quais (exemple fictif) a, en M€, $480$ de crédits, $75$ de titres et $45$ de réserves. Elle doit $540$ à ses déposants. Il reste $600 - 540 = 60$ pour les propriétaires. Pour simplifier, on néglige ses billets : ses réserves sont toutes sur son compte.

:::attention
Les fonds propres ne sont pas dans une caisse. La colonne de droite dit qui a apporté l'argent ; celle de gauche dit ce qu'il est devenu. Autre piège, un faux ami : dans le bilan d'une société, on appelle aussi « réserves » des bénéfices laissés par les propriétaires. Dans ce module, les réserves sont de l'argent, à la banque centrale.
:::

:::exemple titre="Pour qui est-ce un actif ?"
Une banque achète une obligation de l'État, émet la sienne, et laisse une cliente passer à découvert. Où vont ces trois lignes ?

--- solution ---

1. L'obligation achetée : l'État paiera la banque. Actif.
2. L'obligation émise : la banque paiera ceux qui l'ont achetée. Dette.
3. Le découvert : la banque a avancé l'argent, la cliente le rendra. Actif.
:::

Une banque doit donc presque tout ce qu'elle possède : ici, $540 / 600 = 90$ %. Une usine aussi endettée ferait peur. Pour une banque, c'est ordinaire, et c'est aussi ce qui la rend fragile.

:::point id=P1 type=nombre reponse="18" unite="M€"
Exemple fictif, en M€. Une banque possède $130$ de crédits, $34$ d'obligations et $16$ de réserves. Elle doit $148$ à ses déposants et $14$ à un assureur, qui a acheté ses obligations. Combien valent ses fonds propres, en M€ ?
:::

## La péniche payée avec un dépôt qui n'existait pas {#S2}

Quand la banque accorde $0{,}6$ M€ à une batelière, elle ne prend rien à personne. Elle écrit deux lignes : un crédit de plus à l'actif, un dépôt de plus au nom de la batelière.

:::propriete id=prop-credit-depot titre="Un crédit inscrit un dépôt, un paiement emporte des réserves"
- À la **signature** : crédits et dépôts montent du même montant. Aucun autre compte ne bouge.
- Au **paiement vers une autre banque** : dépôts et réserves baissent du même montant.
- Au paiement **dans la même banque** : le dépôt change de nom, rien d'autre.
:::

:::exemple titre="La journée de la batelière"
La Banque des Quais part de $600$ M€, dont $45$ de réserves. Que valent son total et ses réserves après la signature, puis le soir ?

--- solution ---

1. Signature : crédits $480{,}6$, dépôts $540{,}6$. Total : $600{,}6$ M€.
2. Paiement à une vendeuse d'une autre banque : dépôts $540$, réserves $44{,}4$. Total : $600$ M€.
3. Au bout du compte, $0{,}6$ M€ de réserves ont été remplacés par $0{,}6$ M€ de crédit.
:::

:::attention
Cela ne permet pas de prêter sans fin. Quatre limites jouent en même temps : les **réserves**, qui partent avec les paiements ; les **fonds propres**, qui doivent pouvoir absorber les pertes ; la **solidité des clients** ; et la **demande**, car il faut quelqu'un qui veuille emprunter. Un surveillant ajoute ses règles : c'est le sujet du dernier chapitre du module.
:::

Avec $45$ M€ de réserves, si rien d'autre ne bouge, la Banque des Quais financerait $75$ péniches payées ailleurs, et pas une de plus sans trouver de nouvelles réserves : vendre des titres, attirer des dépôts, emprunter. Tout cela a un prix. Voilà pourquoi une banque tient tant à ses déposants, même si elle ne « prête » pas leur argent au sens où le maire l'imagine.

:::point id=P2 type=nombre reponse="322" unite="M€"
Exemple fictif, en M€. Le total du bilan d'une banque est de $320$ le matin. Elle accorde deux crédits, $2$ et $5$. Le premier est dépensé chez un vendeur client de la même banque, le second chez un vendeur d'une autre banque. Quel est le total du bilan le soir, en M€ ?
:::

## Réclamable demain, prêté pour vingt ans {#S3}

Les déposants veulent pouvoir partir demain, ont de petites sommes et ne veulent pas de risque. Le maire veut une grosse somme, pour vingt ans, avec un risque. Ils ne s'accorderaient pas.

:::definition id=def-transformation titre="Ce que la banque transforme"
- La **durée** : des dépôts que l'on peut reprendre deviennent des crédits longs.
- Le **montant** : beaucoup de petits comptes, un gros crédit.
- Le **risque** : l'impayé tombe d'abord sur la banque, pas sur les déposants.

Sur un **marché**, l'épargnant achète lui-même l'action ou l'obligation : il prête, ou devient propriétaire, sans que la banque prenne le risque à sa place.
:::

:::exemple titre="Combien de déposants pour un quai ?"
La Banque des Quais a $21\,600$ déposants, avec $25\,000$ € chacun en moyenne. Combien devraient bloquer tout leur argent vingt ans pour réunir $30$ M€ ?

--- solution ---

1. $30$ M€ font $30\,000\,000$ €.
2. $30\,000\,000 / 25\,000 = 1\,200$ déposants, vingt ans sans rien retirer.
3. La banque n'en a pas besoin : pendant que certains retirent, d'autres déposent, et le total bouge peu, d'ordinaire.
:::

:::attention
« D'ordinaire » porte tout le poids de la phrase. Si beaucoup de clients veulent leur argent le même jour, une banque en bonne santé peut se retrouver sans réserves. Un prochain chapitre raconte ce jour-là.
:::

:::finance sans_donnees=oui
Une grande société peut choisir : emprunter à une banque, ou émettre une obligation que des épargnants achèteront. Une batelière n'a pas ce choix. Son besoin est trop petit, et personne sur un marché ne connaît son affaire. La banque, elle, peut la recevoir, lire ses comptes et la suivre pendant des années.
:::

## Où la banque gagne sa vie {#S4}

:::definition id=def-marge titre="La marge d'intérêt"
La somme des intérêts reçus, moins la somme des intérêts versés, sur un an (*net interest income*). C'est un montant, en euros. On la calcule ligne par ligne : chaque ligne du bilan a son montant et son taux.
:::

:::exemple titre="La Banque des Quais, sur un an"
En M€ : crédits $480$ à $4{,}5$ %, titres $75$ à $2$ %, réserves $45$ à $2$ %, dépôts $540$ à $1$ %.

--- solution ---

1. Reçus : $21{,}6 + 1{,}5 + 0{,}9 = 24$.
2. Versés : $540 \times 1\,\% = 5{,}4$.
3. Marge d'intérêt : $24 - 5{,}4 = 18{,}6$ M€.
:::

:::attention
L'écart $4{,}5 - 1 = 3{,}5$ %, appliqué aux $600$ de l'actif, donnerait $21$ : trop. Une partie de l'actif rapporte $2$ %, et les fonds propres ne coûtent pas d'intérêt.
:::

:::definition id=def-pnb titre="Du produit net bancaire au résultat"
- **Commissions** (*fees*) : ce que les clients paient pour un service, comme une carte, un virement ou une assurance.
- **Produit net bancaire**, ou PNB (*net banking income*) : marge d'intérêt $+$ commissions. Rien à voir avec le produit national brut d'un pays. Une vraie banque y ajoute ses gains et ses pertes sur les titres ; on les laisse de côté ici.
- **Coût du risque** (*cost of risk*) : ce que la banque compte cette année comme perdu, ou sans doute perdu, sur ses crédits.
- **Résultat avant impôt** : PNB $-$ frais $-$ coût du risque.
- **Coefficient d'exploitation** (*cost-to-income ratio*) : frais $/$ PNB.
:::

:::exemple titre="La suite de l'année, et une mauvaise année"
Commissions $6{,}4$, frais $14{,}5$, coût du risque $2{,}4$ (en M€). Puis le coût du risque est multiplié par cinq.

--- solution ---

1. PNB : $18{,}6 + 6{,}4 = 25$.
2. Résultat avant impôt : $25 - 14{,}5 - 2{,}4 = 8{,}1$ M€. Coefficient d'exploitation : $14{,}5 / 25 = 58$ %.
3. Mauvaise année : le coût du risque passe à $12$. Résultat : $25 - 14{,}5 - 12 = -1{,}5$ M€, une perte.
:::

Les frais prennent la plus grosse part, mais ils bougent peu, en général. Le coût du risque est petit les bonnes années, et peut effacer le bénéfice une mauvaise.

:::finance faits="is_taux_normal_pct"
Reste l'impôt. En France, le taux normal de l'impôt sur les sociétés est de $25$ %. Si la Banque des Quais, qui est inventée, le payait sur tout son résultat, il lui resterait $8{,}1 \times 0{,}75 = 6{,}075$ M€. Rapporté aux $60$ M€ de ses propriétaires, cela fait environ $10{,}1$ % : c'est le **rendement des fonds propres** (*return on equity*, ROE), un nombre que les actionnaires regardent de près. Ailleurs dans ce chapitre, on s'arrête avant impôt.
:::

:::point id=P3 type=nombre reponse="4.36" unite="M€"
Exemple fictif, en M€, sur un an. Une banque possède $110$ de crédits à $4$ % et $40$ d'obligations à $2{,}5$ %. Elle doit $130$ de dépôts à $0{,}8$ %. Quelle est sa marge d'intérêt, en M€ ? Donne la valeur exacte.
:::

## Un point de plus aux déposants {#S5}

Payer $2$ % au lieu de $1$ % aux déposants paraît modeste. Sur $540$ M€, cela coûte $5{,}4$ M€ : deux tiers du résultat. À $1{,}5$ point de plus, il ne reste rien.

:::definition id=def-taux-qui-suit titre="Ce qui suit, ce qui attend"
Quand les taux du marché montent, une ligne à taux **fixe** attend la fin de son contrat. Une ligne à taux **variable** suit. Les réserves suivent le taux de la banque centrale. Pour beaucoup de comptes d'épargne, c'est la banque qui choisit le taux, en regardant ses concurrentes.
:::

:::propriete id=prop-hausse titre="L'effet d'une hausse, la première année"
Si tout ce qui suit prend toute la hausse dès le début de l'année : effet sur la marge d'intérêt $=$ (actif qui suit $-$ dépôts qui suivent) $\times$ hausse des taux.
:::

:::demonstration de=prop-hausse
**Idée.** Ne compter que ce qui change.

1. L'actif qui suit rapporte en plus : son montant $\times$ la hausse.
2. Les dépôts qui suivent coûtent en plus : leur montant $\times$ la hausse.
3. Le reste garde son taux : il ne change rien. On soustrait, et la hausse se met en facteur.
:::

:::exemple titre="Les taux montent partout"
À la Banque des Quais, tous les dépôts ($540$) et les deux tiers des crédits ($320$) suivent dès janvier une hausse d'un point. Les titres sont à taux fixe, et la banque centrale n'a pas encore bougé : titres et réserves gardent leur taux. Résultat de départ : $8{,}1$ M€.

--- solution ---

1. $(320 - 540) \times 1\,\% = -2{,}2$ M€.
2. Nouveau résultat : $8{,}1 - 2{,}2 = 5{,}9$ M€.
3. Une banque qui aurait plus d'actif que de dépôts qui suivent **gagnerait** à la même hausse.
:::

:::finance faits="livret_a_taux_aout_2026_pct"
En France, le Livret A verse $1{,}7$ % par an depuis le 1er août 2026 ; ce taux est fixé par l'État. Si la Banque des Quais, qui est inventée, payait ce taux sur tous ses dépôts, elle verserait $540 \times 0{,}7\,\% = 3{,}78$ M€ de plus, et son résultat avant impôt tomberait à $4{,}32$ M€. Un compte courant rapporte souvent bien moins : le mélange des dépôts compte autant que leur total.
:::

:::point id=P4 type=nombre reponse="-1.8" unite="M€"
Exemple fictif, en M€. Les taux montent de $1{,}2$ point. Dès janvier, $100$ d'actif et $250$ de dépôts prennent toute la hausse ; le reste garde ses taux. De combien la marge d'intérêt de l'année change-t-elle, en M€ ? Écris le signe moins si elle baisse.
:::

## Soixante millions qui prennent les coups {#S6}

:::definition id=def-coussin titre="Le coussin"
Les **fonds propres** ne sont pas un tas d'argent : ils disent **qui perd en premier**. Quand l'actif perd de la valeur, les dettes ne changent pas. La perte est prise sur les fonds propres, jusqu'à zéro. Au-delà, il ne reste plus de quoi rembourser tous ceux à qui la banque doit de l'argent.
:::

:::exemple titre="Cinq pour cent, puis treize"
L'actif de la Banque des Quais ($600$ M€, dont $60$ de fonds propres) perd $5$ %. Puis imagine qu'il perde $13$ %.

--- solution ---

1. $5$ % de $600$ font $30$. On doit toujours $540$ ; il reste $30$ aux propriétaires, la moitié de leur mise.
2. $13$ % font $78$. Les propriétaires perdent leurs $60$.
3. Il manque $78 - 60 = 18$ M€ pour rendre tous les dépôts. Selon le pays, une garantie protège les déposants jusqu'à un plafond : un prochain chapitre en parle.
:::

:::propriete id=prop-coussin titre="La part de la mise perdue"
Une banque finance la part $k$ de son actif par des fonds propres. Son actif perd la part $x$ de sa valeur, avec $x \le k$. Les propriétaires perdent la part $\dfrac{x}{k}$ de leur mise.
:::

:::demonstration de=prop-coussin
**Idée.** Écrire la perte, puis la rapporter à la mise.

1. Actif $A$, fonds propres $kA$, dettes $(1 - k)A$.
2. Après la perte, l'actif vaut $(1 - x)A$ ; les dettes n'ont pas bougé. Il reste $(1 - x)A - (1 - k)A = (k - x)A$ aux propriétaires.
3. Ils ont perdu $kA - (k - x)A = xA$, soit la part $\dfrac{xA}{kA} = \dfrac{x}{k}$. La taille $A$ s'est simplifiée.
4. Si $x > k$, leur mise est perdue en entier, et la perte continue chez ceux à qui la banque doit de l'argent.
:::

:::attention
Quand seule une partie de l'actif perd de la valeur, calcule d'abord la perte en euros. Cinq pour cent des **crédits** de la Banque des Quais font $24$ M€, soit $40$ % de ses fonds propres, et non $50$ %.
:::

:::point id=P5 type=nombre reponse="75" unite="%"
Exemple fictif. Les fonds propres d'une banque valent $12$ % de son actif. Son actif perd $9$ % de sa valeur. Quelle part de ses fonds propres disparaît, en % ?
:::

## Comme en entretien {#S7}

Devant une question sur une banque, commence par dire de quel côté du guichet tu te places, puis annonce tes étages : marge d'intérêt, produit net bancaire, résultat.

:::exemple titre="« Une banque prête-t-elle l'argent de ses déposants ? »"
On te laisse une minute.

--- solution ---
1. « À moitié faux. » Accorder un crédit inscrit un dépôt neuf : aucun autre compte ne baisse.
2. « À moitié vrai. » Ce dépôt part dès que l'emprunteur paie une autre banque, et des réserves partent avec lui. Sans les dépôts des autres clients, la banque ne tiendrait pas.
3. À ajouter : « Ce qui la limite, ce sont ses réserves, ses fonds propres, la solidité de ses clients et la demande de crédit. »
:::

:::exemple titre="La réponse au maire"
Il demande $30$ M€, à envoyer ce soir dans une autre banque.

--- solution ---
1. Les $540$ M€ sont dus aux clients. Les $60$ disent qui perd en premier. Seuls les $45$ de réserves peuvent partir ce soir.
2. Après l'envoi, il resterait $15$ M€ face à $540$ réclamables.
3. À dire : « Votre projet est peut-être bon. Avant de signer, je dois trouver des réserves, vérifier que vous rembourserez, et m'assurer que mes fonds propres supporteraient un accident. »
:::

:::resume
- Vu de la banque, un dépôt est une dette et un crédit un actif. Les fonds propres ne sont pas de l'argent en caisse.
- Un crédit inscrit un dépôt ; un paiement vers une autre banque emporte des réserves. Quatre limites : réserves, fonds propres, solidité des clients, demande.
- La banque transforme la durée, le montant et le risque.
- Marge d'intérêt $=$ intérêts reçus $-$ intérêts versés, ligne par ligne. PNB $=$ marge d'intérêt $+$ commissions. Résultat avant impôt $=$ PNB $-$ frais $-$ coût du risque.
- Hausse des taux : (actif qui suit $-$ dépôts qui suivent) $\times$ hausse.
- Si l'actif perd la part $x$ et que les fonds propres en font la part $k$, les propriétaires perdent $\dfrac{x}{k}$ de leur mise, tant que $x \le k$.
:::

:::references
- [openstax-finance] couvre : le rôle des banques et du système financier, et la lecture d'un bilan ; manuel gratuit, en anglais.
:::
