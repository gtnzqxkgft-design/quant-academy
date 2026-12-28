## Quatre-vingt-dix millions en caisse {#S1}

:::presentation
Une banque peut avoir de quoi verser un crédit cet après-midi et ne pas avoir le droit de l'accorder. Ce chapitre explique pourquoi. Il suit un contrôle sur place, du vendredi soir au vendredi suivant : trois fractions que regarde un surveillant, ce qui les fait bouger, et la façon de retrouver la règle dans son texte au lieu de la citer de mémoire.
:::

:::objectifs
- Peser les actifs d'une banque et calculer son ratio de fonds propres.
- Dire combien elle peut encore prêter, à des entreprises ou pour des logements.
- Contrôler ce résultat avec le ratio de levier.
- Calculer un ratio de liquidité à trente jours, et dire ce qu'il ne protège pas.
- Prévoir l'effet d'un remède sur les trois ratios.
- Citer une règle avec son texte, son article et sa date.
:::

Exemple fictif, qui sert dans tout le chapitre. La banque Tournesol possède, en M€, $90$ de réserves, $110$ de titres d'État, $400$ de crédits au logement et $500$ de crédits aux entreprises : $1\,100$ en tout. Elle doit $580$ à des particuliers, $400$ à des sociétés et $50$ aux marchés, c'est-à-dire à ceux qui ont acheté ses obligations. Ses fonds propres : $70$.

:::definition id=def-fonds-propres titre="Fonds propres"
L'argent apporté par les propriétaires, ou gagné et laissé dans la banque. Au bilan, ils sont du même côté que les dettes : ils disent d'où vient l'argent, pas où il est. En anglais : *own funds*. La vraie règle ne les compte pas tout à fait comme le bilan : elle en retire certaines sommes. Dans ce chapitre, on prend le même nombre.
:::

Un surveillant ne lit pas tous les dossiers. Il regarde d'abord trois fractions.

| Sa crainte | En haut | En bas |
|---|---|---|
| Les crédits risqués tournent mal | fonds propres | actifs pondérés |
| Ce qu'on croyait sûr perd de la valeur | fonds propres | tout l'actif |
| Des clients retirent leur argent ce mois-ci | actifs liquides | sorties nettes à trente jours |

:::attention
« Exiger $66$ M€ de fonds propres » ne veut pas dire bloquer $66$ M€ sur un compte. Cet argent a déjà servi à prêter. La règle demande que cette part-là de l'actif ait été payée par les propriétaires.
:::

## Tous les euros prêtés ne pèsent pas pareil {#S2}

Dans tout le chapitre, les poids et les minimums sont **inventés pour l'exercice** : poids $0$ % pour les réserves et les titres d'État, $40$ % pour le logement, $100$ % pour les entreprises.

:::definition id=def-ponderes titre="Actifs pondérés"
La somme de chaque actif multiplié par son **poids**. Un poids élevé signale un actif que la règle juge plus risqué. En anglais : *risk-weighted assets*, RWA.
:::

:::exemple titre="La banque Tournesol sur la balance"
Combien valent ses actifs pondérés ?

--- solution ---

1. Entreprises : $500 \times 100$ % $= 500$ M€.
2. Logement : $400 \times 40$ % $= 160$ M€.
3. Réserves et titres d'État : $200 \times 0$ % $= 0$.
4. En tout : $660$ M€, pour $1\,100$ M€ d'actif.
:::

:::definition id=def-ratio titre="Ratio de fonds propres"
Fonds propres divisés par actifs pondérés. En anglais : *capital ratio*. Minimum inventé pour ce chapitre : $10$ %.
:::

Pour Tournesol : $70 / 660$, soit $10{,}61$ %. Lu à l'envers, le minimum donne une **place** : $70$ M€ peuvent porter $70 / 10$ % $= 700$ M€ d'actifs pondérés. Il en reste $700 - 660 = 40$ M€. C'est $40$ de crédits aux entreprises, ou $40 / 0{,}4 = 100$ de crédits au logement.

:::attention
Un poids est une règle, pas une mesure. Si une entreprise solide rembourse et que la banque prête la somme à une entreprise fragile, le ratio ne bouge pas. La banque, elle, est devenue plus fragile.
:::

:::point id=P1 type=nombre reponse="13" unite="%"
Exemple fictif, en M€. Une banque a $52$ de fonds propres. Elle possède $90$ de titres d'État, $350$ de crédits au logement et $260$ de crédits aux entreprises. Poids inventés : État $0$ %, logement $40$ %, entreprises $100$ %. Quel est son ratio de fonds propres sur actifs pondérés, en % ?
:::

## Le cadran qui ne croit pas aux poids {#S3}

:::definition id=def-levier titre="Ratio de levier"
Fonds propres divisés par le **total** de l'actif, sans aucun poids. En anglais : *leverage ratio*. Minimum inventé pour ce chapitre : $5$ %.
:::

:::exemple titre="La banque à 40 %"
$950$ M€ de titres d'État, $50$ M€ de crédits aux entreprises, $20$ M€ de fonds propres. Est-elle solide ?

--- solution ---

1. Actifs pondérés : $50$. Ratio de fonds propres : $20 / 50 = 40$ %.
2. Total de l'actif : $1\,000$. Ratio de levier : $20 / 1\,000 = 2$ %.
3. Si les titres perdent $3$ % et qu'elle doit les vendre, la perte est de $28{,}5$ M€. Fonds propres : $20 - 28{,}5 = -8{,}5$ M€.
:::

Un poids nul dit ce que la règle demande. Il ne dit rien du prix de demain.

Ce chapitre divise par le total du bilan. La vraie règle y ajoute certains engagements qui n'y figurent pas encore, comme un crédit promis.

:::attention
Le mot est trompeur. Pour une entreprise, on parle souvent de levier en comptant les **dettes** : plus il est haut, plus il inquiète. Le ratio de levier d'une banque compte les **fonds propres** : plus il est bas, plus il inquiète.
:::

:::point id=P2 type=nombre reponse="4.5" unite="%"
Exemple fictif. Une banque a $36$ M€ de fonds propres et $300$ M€ d'actifs pondérés. Elle possède $800$ M€ en tout. Quel est son ratio de levier, en % ?
:::

## Tenir trente jours {#S4}

:::definition id=def-lcr titre="Ratio de liquidité à trente jours"
Actifs liquides divisés par sorties nettes. Les **actifs liquides** sont ceux que la banque peut utiliser ou vendre tout de suite. Les **sorties nettes** : ce qui part en trente jours dans un scénario difficile, moins ce qui rentre. En anglais : *liquidity coverage ratio*, LCR. Minimum choisi pour ce chapitre : $100$ %.
:::

:::exemple titre="Le mauvais mois de Tournesol"
Scénario inventé : $5$ % des dépôts de particuliers et $15$ % de ceux des sociétés s'en vont, une dette de marché de $16$ M€ se rembourse, $25$ M€ rentrent.

--- solution ---

1. Particuliers : $580 \times 5$ % $= 29$. Sociétés : $400 \times 15$ % $= 60$.
2. Sorties : $29 + 60 + 16 = 105$ M€. Nettes : $105 - 25 = 80$ M€.
3. Actifs liquides : $90 + 110 = 200$ M€. Ratio : $200 / 80 = 250$ %.
:::

La vraie règle est plus prudente : elle ne retient qu'une partie de la valeur de certains actifs liquides, et limite les rentrées que l'on peut compter.

Tout repose sur le scénario. Si $45$ % des dépôts de sociétés partaient au lieu de $15$ %, les sorties nettes monteraient à $200$ M€, et le ratio tomberait à $100$ %.

:::attention
Ce ratio prépare un mois difficile, pas une panique. Si $40$ % des $980$ M€ de dépôts sont réclamés en deux jours, il faut $392$ M€. La banque en trouve $200$.
:::

:::point id=P3 type=nombre reponse="150" unite="%"
Exemple fictif. Sur trente jours, une banque voit sortir $160$ M€ et rentrer $40$ M€. Elle a $180$ M€ d'actifs liquides. Quel est son ratio de liquidité à trente jours, en % ?
:::

## Remonter une aiguille {#S5}

:::definition id=def-deux-gestes titre="Deux endroits où agir"
- **En haut** : ajouter des fonds propres (bénéfice gardé, nouveaux actionnaires).
- **En bas** : retirer des actifs pondérés (céder des crédits, en accorder moins).

Avec un minimum de $10$ %, un euro ajouté en haut vaut dix euros retirés en bas.
:::

| Remède (exemple fictif) | Fonds propres sur pondérés | Levier |
|---|---|---|
| Garder $2$ M€ de bénéfice | monte | monte |
| Céder des crédits aux entreprises, argent gardé en réserves | monte | inchangé |
| Vendre des titres d'État, argent gardé en réserves | inchangé | inchangé |
| Emprunter, argent gardé en réserves | inchangé | baisse |
| Verser un dividende | baisse | baisse |

Les ventes de ce tableau se font au prix du bilan. Une vente à perte mange aussi des fonds propres.

:::propriete id=prop-avance titre="Rendre une dette en avance"
Une banque a $L$ d'actifs liquides et $S$ de sorties nettes. Elle paie d'avance une dette $d$ qui tombait dans les trente jours, avec $0 < d < S$ et $d < L$. Son ratio $\frac{L}{S}$ devient $\frac{L-d}{S-d}$. Il monte s'il dépassait $1$, il baisse s'il était sous $1$.
:::

:::demonstration de=prop-avance
**Idée.** Regarder le signe de la différence.

1. On écrit $\frac{L-d}{S-d} - \frac{L}{S}$, et l'on met tout sur $S(S-d)$.
2. Le haut devient $S(L-d) - L(S-d) = SL - Sd - LS + Ld$.
3. Il reste $d(L-S)$. La différence vaut donc $\frac{d(L-S)}{S(S-d)}$.
4. $d$ et $S(S-d)$ sont positifs. Le signe est celui de $L-S$ : positif si le ratio dépassait $1$, négatif s'il était sous $1$.
:::

:::point id=P4 type=nombre reponse="6" unite="M€"
Exemple fictif. Une banque a $62$ M€ de fonds propres et $680$ M€ d'actifs pondérés. Minimum inventé : $10$ %. Combien de fonds propres lui manque-t-il, en M€ ?
:::

## Lire la règle à sa source {#S6}

:::definition id=def-qui-ecrit titre="Qui écrit, qui surveille"
- Le **Comité de Bâle** réunit des banques centrales et des surveillants de nombreux pays. Il propose des normes, sans force de loi par elles-mêmes.
- L'**Union européenne** les reprend dans un règlement, qui s'applique directement, et une directive, que chaque pays transpose dans son droit.
- La **Banque centrale européenne** surveille directement les plus grandes banques de la zone euro. Les autorités nationales suivent les autres : en France, l'Autorité de contrôle prudentiel et de résolution.
:::

Les vraies règles ont plusieurs étages : la qualité des fonds propres, des coussins en plus du minimum, une exigence propre à chaque banque. Une banque qui entame ses coussins n'est pas fermée le lendemain : selon le texte, elle doit limiter ses dividendes et présenter un plan.

Pour citer un minimum, cinq gestes, dans cet ordre :

1. nommer le texte officiel ;
2. ouvrir sa dernière version **consolidée**, c'est-à-dire avec toutes ses modifications intégrées (elle sert à lire ; ce qui fait foi reste le Journal officiel) ;
3. trouver l'article ;
4. lire depuis quand il s'applique ;
5. écrire le chiffre, avec l'article, la version et la date de ta lecture.

:::finance sans_donnees="méthode de lecture d'un texte officiel, sans aucun seuil cité"
Le règlement (UE) n° 575/2013 contient les exigences de fonds propres des banques de l'Union. Il a été modifié plusieurs fois depuis sa publication. C'est la raison de lire sa version consolidée, et de noter sa date.
:::

:::attention
Voté ne veut pas dire applicable. Un texte dit lui-même à partir de quand il s'applique, et cette date peut venir plusieurs mois ou plusieurs années après le vote.
:::

:::point id=P5 type=nombre reponse="8.5" unite="%"
Texte inventé : « Le ratio de fonds propres est d'au moins $8$ % jusqu'au 31 décembre 2026. À partir du 1er janvier 2027, il est d'au moins $8{,}5$ %. » Une banque arrête ses comptes le 31 mars 2027. Quel minimum s'applique à ces comptes, en % ?
:::

## Comme en entretien {#S7}

Devant une banque, pose trois questions dans cet ordre. Combien pèsent ses actifs ? Que dit le levier, qui ne croit pas aux poids ? Que se passe-t-il si un mauvais mois commence demain ?

:::exemple titre="« On a 90 en caisse. Signons. »"
Un exploitant demande $60$ M€ à Tournesol pour un parc solaire. Le directeur des crédits veut signer. Que lui réponds-tu ?

--- solution ---

1. **Comment y penser.** L'argent est là : $90$ de réserves pour $60$. Mais il reste $40$ M€ de place, pas $60$. Avec ce crédit, le ratio de fonds propres tomberait à $70 / 720$, soit $9{,}72$ %. Pour porter $720$, il faudrait $72$ M€ de fonds propres : il en manque $2$.
2. **À voix haute.** « Je peux payer soixante, je ne peux en porter que quarante. Signons quarante, et cherchons une autre banque pour partager le reste. »
:::

:::exemple titre="Céder des crédits avec un rabais"
Fonds propres $81$ M€, actifs pondérés $900$ M€, minimum inventé $10$ %. L'acheteur paie $95$ % de la valeur au bilan. Combien céder ?

--- solution ---

1. **Comment y penser.** Le réflexe dit $90$. Mais la perte de $4{,}5$ M€ mange le haut : $76{,}5 / 810$, soit $9{,}44$ %. Raté.
2. Note $s$ le montant cédé : $81 - 0{,}05s = 0{,}1(900 - s)$, donc $0{,}05s = 9$, et $s = 180$ M€.
3. **À voix haute.** « Vendre à perte soulage le bas et abîme le haut. Il faut vendre deux fois plus que prévu. »
:::

:::exemple titre="Combien, en Europe ?"
Le recruteur demande le minimum de fonds propres d'une banque européenne.

--- solution ---

1. **Comment y penser.** Tous les seuils de ce chapitre ont été choisis pour l'exercice. Réciter $10$ % serait une faute.
2. **À voix haute.** « Il se calcule sur les actifs pondérés, et il a plusieurs étages. Le minimum commun est écrit dans le règlement 575/2013. Je préfère vous donner le chiffre avec son article et sa date que de mémoire. »
:::

:::resume
- Les fonds propres disent d'où vient l'argent. Ils ne dorment dans aucune caisse.
- Ratio de fonds propres : fonds propres ÷ actifs pondérés. À l'envers, il donne la place qui reste pour prêter.
- Ratio de levier : fonds propres ÷ tout l'actif. Il marche encore quand les poids se trompent.
- Ratio de liquidité à trente jours : actifs liquides ÷ sorties nettes. Il vaut ce que vaut le scénario.
- Pour remonter un ratio de fonds propres : ajouter en haut, ou retirer en bas. Emprunter ne fait ni l'un ni l'autre.
- Un minimum se cite avec son texte, son article, sa version et sa date.
:::

:::references
- [openstax-finance] couvre : le rôle des banques et la lecture d'un bilan ; manuel gratuit, en anglais. Les poids, les minimums et toutes les banques de ce chapitre sont inventés.
:::
