## Un bateau de blé {#S1}

:::presentation
Un négociant achète une matière première, la déplace, la garde ou la mélange, puis la revend. Son gain par tonne est petit, et le moindre coût oublié l'efface. Dans ce chapitre, tu apprends à compter comme lui, du champ jusqu'au client.
:::

:::objectifs
- Additionner les coûts jusqu'au prix rendu.
- Dire si un gain vient du lieu, du temps ou de la qualité.
- Trouver le prix d'achat maximum, et le fret de trop.
:::

Tous les prix de ce chapitre sont inventés. Ils servent à calculer, pas à prévoir un marché.

## De la ferme au client {#S2}

:::definition id=def-rendu titre="Prix de revient rendu"
C'est tout ce que coûte une tonne, une fois arrivée à l'endroit convenu : la marchandise, le camion, le bateau, l'assurance, et parfois le déchargement et la taxe. Le prix du transport par mer s'appelle le **fret**.
:::

:::attention
Deux prix ne se comparent qu'au **même endroit**. Les règles qui disent qui paie quoi, et jusqu'où, portent un nom : les incoterms.
:::

:::point id=P1 type=nombre reponse="243" unite="€"
Blé : 200 €. Camion : 12 €. Bateau : 28 €. Assurance : 3 €. Quel est le prix de revient rendu ? (exemple fictif)
:::

## Quelques euros par tonne {#S3}

:::definition id=def-rotation titre="Marge et rotation"
La **marge** est ce qui reste quand tous les coûts sont payés. La **rotation** est le nombre de fois où le même argent sert dans l'année. Le gain annuel dépend des deux.
:::

:::point id=P2 type=nombre reponse="180000" unite="€"
Tu gagnes 6 € par tonne, sur 30 000 tonnes. Combien en tout ? (exemple fictif)
:::

## Changer de lieu {#S4}

:::propriete id=prop-lieu titre="Le gain de lieu"
Gain par tonne = prix là-bas − prix ici − coût du voyage. S'il est positif, des bateaux partent, et l'écart se réduit. Il tend vers le coût du voyage.
:::

:::demonstration de=prop-lieu
Tant que l'écart dépasse le coût du voyage, un négociant gagne à envoyer une tonne de plus. Cette tonne fait monter le prix ici, où elle manque, et baisser le prix là-bas, où elle s'ajoute. L'écart diminue donc, jusqu'à ce que plus personne n'ait intérêt à partir.
:::

Dans la réalité, il reste toujours des écarts : un contrat déjà signé, un port fermé, une règle sanitaire, une guerre.

:::point id=P3 type=nombre reponse="5" unite="€"
Ici : 212 €. Là-bas : 251 €. Voyage : 34 €. Quel gain par tonne ? (exemple fictif)
:::

## Attendre {#S5}

:::methode titre="Faut-il stocker ?"
1. Trouve le prix de vente **déjà signé**, pour plus tard.
2. Retire le prix d'aujourd'hui.
3. Retire le silo : coût par mois, multiplié par le nombre de mois.
4. Retire le coût de l'argent immobilisé.
5. S'il reste quelque chose, tu stockes.
:::

:::point id=P4 type=nombre reponse="6" unite="€"
Achat : 207 €. Vente signée dans trois mois : 219 €. Silo : 2 € par mois. Quel gain par tonne ? (exemple fictif)
:::

## Mélanger {#S6}

:::propriete id=prop-melange titre="Le mélange"
Pour passer d'une teneur $a$ à une teneur $c$ avec un produit de teneur $b$, la part du produit de teneur $b$ est $\frac{c - a}{b - a}$.
:::

:::demonstration de=prop-melange
Notons $x$ la part du produit $b$, et $1 - x$ celle du produit $a$. La teneur du mélange est $a(1 - x) + bx = a + x(b - a)$. Elle vaut $c$ quand $x(b - a) = c - a$.
:::

:::point id=P5 type=nombre reponse="200" unite="€"
Tu mélanges à parts égales du blé à 188 € et du blé à 212 €. Combien coûte une tonne du mélange ? (exemple fictif)
:::

## Jusqu'où payer ? {#S7}

:::propriete id=met-envers titre="Le calcul à l'envers"
Prix d'achat maximum = prix du client − tous les coûts − marge voulue. Au-dessus, on refuse, même si le vendeur est pressé.
:::

:::point id=P6 type=nombre reponse="196" unite="€"
Le client paie 240 €. Bateau : 30 €. Autres frais : 10 €. Marge voulue : 4 €. Quel prix d'achat maximum ? (exemple fictif)
:::

## Comme en entretien {#S8}

:::exemple titre="Deux minutes pour convaincre"
« Le blé vaut 30 € de plus en face. Pourquoi ne pas en envoyer un bateau ? » (exemple fictif)

--- solution ---

1. **Même endroit ?** Les deux prix sont-ils au port, ou rendus chez le client ?
2. **Tous les coûts.** Fret, assurance, déchargement, taxe, argent immobilisé.
3. **Même marchandise ?** Protéines, eau, règles sanitaires du pays.
4. **Le temps.** Le voyage dure trois semaines : le prix d'arrivée est-il déjà signé ?
5. **La décision.** Je pars si tout est fixé le même jour, et s'il reste une marge.
:::

**Ton tour.** Choisis une marchandise que tu connais, même un paquet de café. Écris la liste de tous les coûts, du producteur jusqu'à ta cuisine. Lequel avais-tu oublié ?

## Récapitulatif {#S9}

:::resume
- On compare des prix au même endroit.
- Petite marge, gros volume, argent qui tourne.
- Lieu : l'écart moins le voyage.
- Temps : prix signé, moins silo et argent.
- Qualité : on fabrique ce que le client demande.
- Prix maximum : on calcule à l'envers.
:::

:::references
- [trafigura-demystified] couvre : le métier du négociant, et ses trois façons de gagner ; en anglais.
- [douane-incoterms] couvre : qui paie le transport, et jusqu'où.
:::
