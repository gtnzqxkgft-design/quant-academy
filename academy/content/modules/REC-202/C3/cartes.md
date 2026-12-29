## La première question {#S1}

:::mission ref=K01 kp=REC-202.C3:paiement retour=S8 titre="Avant de répondre"
Une question d'entretien très courante. Le piège : elle n'a pas de réponse, telle quelle.
--- apres ---
Une fusion se juge à ce qu'on donne et à ce qu'on reçoit. Deux nombres suffisent souvent pour répondre de tête.
:::

:::predire ref=K02 kp=REC-202.C3:paiement titre="Dix ans de bénéfice"
Un prix, un bénéfice. Quel nombre les relie ?
--- apres ---
Le **PER** dit combien d'années de bénéfice on paie. PER élevé : chaque euro payé rapporte peu.
:::

## Payer en actions {#S2}

:::carte ref=K03/1 kp=REC-202.C3:paiement lire=def-rendement titre="Retourner le PER"
$$\text{rendement} = \frac{1}{\text{PER}}$$
Avec ce rendement, tu peux comparer une action, une dette et un placement.
:::

:::estompe ref=K04 kp=REC-202.C3:actions montrer=0 titre="Des actions contre une société"
**L'idée** : créer des actions, ajouter le bénéfice de la cible, refaire la division.
--- etape but="Les actions nouvelles" ---
$400 / 40 = 10$ millions.
--- etape but="Le bénéfice par action" ---
$\frac{180 + 40}{90 + 10} = 2{,}2$ €.
--- etape but="La hausse" ---
De $2$ à $2{,}2$ € : $+10$ %.
:::

:::piege ref=K05 kp=REC-202.C3:paiement confiance=oui titre="Une cible rentable"
La cible gagne de l'argent, et l'acheteur n'emprunte pas un euro.
--- apres ---
En actions, compare deux PER. Le bénéfice par action monte si l'acheteur se paie **plus** de fois son bénéfice que la cible.
:::

:::carte ref=K06/1 kp=REC-202.C3:actions lire=prop-actions titre="Vérifier par le calcul"
Annonce d'abord le sens, avec les deux PER. Calcule ensuite.
:::

:::recap refs=P1,P2,K03/2 kp=REC-202.C3:actions titre="Sans regarder"
:::

## Payer en dette {#S3}

:::carte ref=K07/1 kp=REC-202.C3:dette titre="Ce que coûte une dette"
Les intérêts réduisent le bénéfice, donc l'impôt. La dette coûte moins que son taux affiché.
:::

:::predire ref=K08 kp=REC-202.C3:dette titre="Seize fois, à crédit"
Deux nombres, une comparaison.
--- apres ---
À crédit : compare le rendement de la cible, $\frac{1}{\text{PER}}$, et le coût de la dette **après impôt**.
:::

:::estompe ref=K10 kp=REC-202.C3:dette montrer=0 titre="Huit cents millions empruntés"
**L'idée** : aucune action nouvelle, mais des intérêts chaque année.
--- etape but="Les intérêts après impôt" ---
$800 \times 5\,\% \times 0{,}75 = 30$ M€.
--- etape but="Le bénéfice par action" ---
$\frac{250 + 60 - 30}{100} = 2{,}8$ €.
--- etape but="La hausse" ---
De $2{,}5$ à $2{,}8$ € : $+12$ %.
:::

:::exemple ref=K12/1 kp=REC-202.C3:dette pourquoi_apres=2 titre="Un peu des deux"
Exemple : $75$ % en actions (PER de $15$), $25$ % en dette à $4$ % après impôt. À toi ensuite.
--- etape but="Le coût de chaque source" ---
Actions : $\frac{1}{15} \approx 6{,}7$ %. Dette : $4$ %.
--- etape but="La moyenne, avec les poids" ---
$6{,}7 \times 0{,}75 + 4 \times 0{,}25 \approx 6$ %.
--- etape but="Conclure" ---
Il faut une cible qui rapporte plus de $6$ %, donc payée moins de $16{,}7$ fois son bénéfice.
:::

:::classer ref=K30 kp=REC-202.C3:paiement titre="Rafale"
Trois opérations, une seule comparaison à chaque fois.
:::

:::recap refs=P3,K07/2,K12/2 titre="La dette, de tête"
:::

## Et la valeur ? {#S4}

:::piege ref=K13 kp=REC-202.C3:valeur confiance=oui titre="Huit pour cent de plus"
Le chiffre est juste. La conclusion, elle, mérite une seconde.
--- apres ---
Le bénéfice par action dit **comment** on a payé. Il ne dit pas si on a **trop** payé.
:::

:::carte ref=K14/1 kp=REC-202.C3:valeur lire=met-synergies titre="Combien faut-il trouver ?"
Le bénéfice par action baisse ? Le recruteur demandera quelles économies le ramèneraient au départ.
:::

:::carte ref=K15/1 kp=REC-202.C3:valeur titre="Avant ou après impôt"
Une économie augmente le bénéfice, donc l'impôt. Annonce toujours de quel côté tu te places.
:::

:::recap refs=K14/2,K15/2,K06/2 kp=REC-202.C3:valeur titre="Les synergies"
:::

## Un LBO en cinq phrases {#S5}

:::carte ref=K16 kp=REC-202.C3:recit lire=met-lbo figure=lbo titre="Acheter, rembourser, revendre"
À gauche, le jour de l'achat. À droite, le jour de la vente. Suis la dette : c'est elle qui fond.
:::

:::carte ref=K17/1 kp=REC-202.C3:recit titre="Combien de fois la mise ?"
Prix de vente, moins dette restante, divisé par la mise de départ.
:::

:::predire ref=K18 kp=REC-202.C3:recit titre="Doubler en cinq ans"
Un multiple sans durée ne dit rien. Traduis-le en rendement annuel.
--- apres ---
Premier repère : $2$ fois en cinq ans, environ $15$ % par an. Tu trouveras les autres sur la carte suivante.
:::

:::manipuler modele=secante f="(1+x/100)^5" a=10 a_min=10 a_max=30 a_pas=1 h=5 h_crans=1,5 x_min=0 x_max=40 nom_x="rendement (%)" nom_y="multiple" sans=derivee,formule ref=K19 kp=REC-202.C3:recit titre="Du rendement au multiple"
Déplace le premier point et lis sa hauteur. Oublie la droite.
--- apres ---
À retenir pour cinq ans : $15$ % double, $20$ % donne $2{,}5$ fois, $25$ % triple.
:::

:::carte ref=K20/1 kp=REC-202.C3:recit titre="La règle de 72"
Et pour une autre durée ? Une division suffit, au moins pour doubler.
:::

:::recap refs=P4,K17/2,K20/2 titre="Multiples et années"
:::

## De tête, jusqu'au bout {#S6}

:::estompe ref=K21 kp=REC-202.C3:calcul montrer=0 titre="Un LBO en trois calculs"
**L'idée** : la mise, puis ce qu'elle devient, puis le rapport des deux.
--- etape but="La mise" ---
$100 \times 8 = 800$, moins $500$ de dette : $300$ M€.
--- etape but="À la fin" ---
$120 \times 8 = 960$, moins $210$ de dette : $750$ M€.
--- etape but="Le multiple" ---
$750 / 300 = 2{,}5$, soit environ $20$ % par an.
:::

:::carte ref=K23 kp=REC-202.C3:calcul lire=prop-sources titre="D'où vient le gain ?"
La relance qui suit toujours. Trois sources, dont la somme doit retomber sur le gain.
:::

:::carte ref=K22/1 kp=REC-202.C3:calcul titre="D'une seule traite"
Écris seulement trois nombres : le prix de vente, la dette, la mise.
:::

:::carte ref=K27/1 kp=REC-202.C3:calcul lire=met-prix titre="Remonter jusqu'au prix"
On connaît la fin et l'exigence du fonds. Cherche le prix d'aujourd'hui.
:::

:::recap refs=P5,K22/2,K27/2 titre="De tête, encore"
:::

## Penser comme un fonds {#S7}

:::carte ref=K24 kp=REC-202.C3:critique titre="La bonne cible"
Imagine que tu prêtes l'argent. Laquelle te laisse dormir ?
:::

:::predire ref=K25 kp=REC-202.C3:critique titre="Un peu plus de dette"
Le fonds met moins, la banque met plus.
--- apres ---
La dette agrandit le gain **et** la perte. C'est le levier, et il marche dans les deux sens.
:::

:::carte ref=K31/1 kp=REC-202.C3:critique titre="La mauvaise année"
Un fonds teste toujours ce cas avant d'acheter. La dette, elle, ne bouge pas.
:::

:::piege ref=K26 kp=REC-202.C3:critique confiance=oui titre="Huit, puis onze"
Ton rendement est superbe. D'où vient-il ?
--- apres ---
Un bon candidat annonce lui-même son hypothèse la plus fragile.
:::

:::recap refs=P6,K31/2,K27/3 kp=REC-202.C3:critique titre="Sans rêver"
:::

## Comme en entretien {#S8}

:::carte ref=K11 kp=REC-202.C3:paiement titre="Trois façons de payer"
Donne à chacune son coût, puis classe-les.
:::

:::carte ref=K09/1 kp=REC-202.C3:dette titre="Le PER de la dette"
Une astuce de banquier : traduire une dette en PER, pour tout comparer d'un coup.
:::

:::carte ref=K28 kp=REC-202.C3:critique titre="Qui paie le plus ?"
Deux acheteurs, une seule société à vendre.
:::

:::carte ref=K29 kp=REC-202.C3:critique titre="Les taux montent"
Cause, mécanisme, effet : construis la chaîne avant de choisir.
:::

:::recap refs=K03/3,K12/3,K17/3 kp=REC-202.C3:paiement titre="Trois calculs, sans papier"
:::
