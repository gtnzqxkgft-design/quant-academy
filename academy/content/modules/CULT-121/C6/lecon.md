## Entre le savon et les oignons {#S1}

:::presentation
On peut envoyer de l'argent avec un téléphone à touches, payer sans banque, ou ne presque plus voir un billet de l'année. Ce chapitre compare ces façons de payer avec quatre questions simples : qui tient le registre, que faut-il pour payer, qui voit l'achat, et que se passe-t-il le jour d'une panne. Les boutiques et les villes des exercices sont fictives.
:::

:::objectifs
- Expliquer comment un téléphone simple peut servir de banque.
- Dire à quoi sert un registre, et qui peut le tenir.
- Comparer ce que coûte et ce que demande chaque moyen de payer.
- Prévoir ce qui s'arrête quand le réseau tombe.
:::

## Un téléphone pour banque {#S2}

:::definition id=def-mobile titre="Argent mobile"
Un compte **lié à un numéro de téléphone**. On dépose et on retire des billets chez des commerçants partenaires, on paie et on envoie par message. Un téléphone simple suffit, sans internet.
:::

:::exemple titre="Ce que dit l'étude, ce que disent ses critiques"
En 2016, deux chercheurs, Tavneet Suri et William Jack, estiment que l'argent mobile a sorti 194 000 ménages kényans de l'extrême pauvreté, environ 2 % du pays. Faut-il le croire ?

--- solution ---

Il faut le lire avec sa réponse. Milford Bateman et ses collègues objectent que l'étude n'a pas de vrai groupe témoin, et qu'elle choisit ce qu'elle mesure. Le service est utile à des millions de gens, c'est difficile à nier : ils s'en servent. L'ampleur de son effet sur la pauvreté, elle, reste discutée. Ce sont deux phrases différentes, et l'on vend souvent la seconde avec la première.
:::

:::attention
Deux nombres qui s'accordent ne prouvent pas une cause. Ils montrent seulement que personne ne s'est trompé de virgule.
:::

:::point id=P1 type=nombre unite="ménages" reponse="200000"
6 000 ménages font 3 % d'un pays fictif. Combien de ménages compte-t-il ?
:::

## Qui tient le cahier {#S3}

:::definition id=def-registre titre="Registre"
La liste qui dit **qui possède combien**, et qui a payé qui. Il empêche de dépenser deux fois la même somme. Il peut être tenu par une banque, par une entreprise, ou recopié par des milliers d'ordinateurs.
:::

:::propriete id=prop-total titre="Payer ne crée rien"
Dans un registre, un paiement entre deux comptes ne change pas le total.
:::

:::demonstration de=prop-total
Soit $T$ le total. Le payeur perd $m$, le receveur gagne $m$. Le nouveau total vaut $T - m + m = T$. Cela donne un contrôle très simple : si le total a bougé sans qu'on ait ajouté de l'argent, quelqu'un a mal écrit, ou trop bien. C'est ainsi que chacun peut surveiller un registre public sans connaître personne.
:::

:::exemple titre="Le document de 2008"
Le 31 octobre 2008, un inconnu, sous le nom de Satoshi Nakamoto, propose une monnaie sans banque. Quelle est son idée ?

--- solution ---

Donner le cahier à tout le monde. Chaque paiement est annoncé, rangé dans une page, et chaque page est attachée à la précédente. Pour tricher, il faudrait réécrire toutes les pages plus vite que tous les autres ensemble. Personne ne peut bloquer ton compte. Personne ne peut non plus te rendre une clé perdue, ni annuler un paiement fait au mauvais destinataire. Le cours de cette monnaie varie beaucoup : en parler ici n'est pas un conseil d'en acheter.
:::

:::python
```python
s = {"Ana": 50, "Bo": 20, "Chloé": 30}
for a, b, m in [("Ana", "Bo", 15),
                ("Bo", "Chloé", 25),
                ("Chloé", "Ana", 40)]:
    if s[a] >= m:
        s[a] = s[a] - m
        s[b] = s[b] + m
    print(s, sum(s.values()))
```
```sortie
{'Ana': 35, 'Bo': 35, 'Chloé': 30} 100
{'Ana': 35, 'Bo': 10, 'Chloé': 55} 100
{'Ana': 75, 'Bo': 10, 'Chloé': 15} 100
```
:::

:::attention
Un registre sans patron n'est pas un registre sans risque. On échange des risques contre d'autres.
:::

:::point id=P2 type=nombre unite="€" reponse="35"
Un compte contient 50 €. Il reçoit 30 €, puis paie 45 €. Combien reste-t-il ?
:::

## Ce que chaque moyen demande {#S4}

:::definition id=def-dependance titre="Dépendance d'un moyen de paiement"
Tout ce qui doit marcher pour que le paiement passe : du courant, un réseau, un appareil, une entreprise, un code. Un billet ne demande presque rien. Plus un moyen va loin et vite, plus il demande de choses.
:::

:::methode titre="Quatre questions pour comparer"
1. Qui tient le registre ?
2. Que faut-il, pour que cela marche ?
3. Qui voit l'achat ?
4. Que se passe-t-il en cas de panne ou d'erreur ?
:::

:::exemple titre="Un minimum écrit au feutre"
« Carte à partir de 5 € ». Pourquoi ce petit carton, près de la caisse ?

--- solution ---

Parce que la carte coûte souvent une partie fixe, plus un pourcentage. Avec 5 centimes et 1 %, un achat de 4 € coûte 9 centimes au commerçant, soit 2,25 %. Un achat de 1 € lui en coûte 6, soit 6 %. Les billets ne sont pas gratuits non plus : il faut les compter, les garder, les porter. Cette facture-là se paie en heures. (Ces tarifs sont fictifs.)
:::

:::attention
« Je n'ai rien à cacher » parle de soi. Un moyen de paiement sert aussi à ceux qui ont une bonne raison de ne pas être vus.
:::

:::point id=P3 type=nombre unite="€" reponse="1"
Un client paie 40 € par carte. La commission est de 2,5 %. Combien d'euros prend-elle ?
:::

## Le jour de la panne {#S5}

:::definition id=def-horsligne titre="Paiement hors ligne"
Un paiement qui se fait **sans réseau**. Le billet le fait naturellement. Pour une carte ou un téléphone, les deux appareils s'accordent entre eux, et les comptes sont réglés plus tard.
:::

:::exemple titre="La Suède demande des billets"
En 2025, environ un achat en magasin sur dix se fait en espèces en Suède. Dans la zone euro, c'est environ un sur deux, avec 22 % aux Pays-Bas et 67 % à Malte. Le pays qui s'en sert le moins les trouve-t-il inutiles ?

--- solution ---

C'est le contraire. Sa banque centrale demande que l'on puisse continuer à payer en cas de crise, et elle s'inquiète d'une dépendance trop forte au réseau. Ceux qui ont presque fini le voyage sont les mieux placés pour dire ce qui manque à l'arrivée.
:::

:::attention
Un classement par part d'espèces n'est pas un classement du progrès. Il dit surtout ce qui s'arrêterait.
:::

:::point id=P4 type=nombre unite="habitants" reponse="60"
Un village compte 300 habitants. 20 % gardent des billets chez eux. Le réseau tombe. Combien peuvent encore payer ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le cahier de l'épicière"
Pendant trente ans, l'épicière de ma rue a noté les dettes dans un cahier bleu. « Tu paieras à la fin du mois. » Quand elle a vendu la boutique, on a retrouvé le cahier. Que disait-il ?

--- solution ---

Des noms, des sommes, des traits. Le nôtre revenait souvent, l'hiver où mon père n'avait plus de travail. Farine, lait, pommes de terre. Au mois de mars, plus de somme : seulement des croix. J'ai demandé à ma mère ce que voulaient dire les croix. Elle a mis longtemps. « Ce sont les fois où je n'ai pas osé entrer. » L'épicière avait noté quand même. Elle l'avait vue passer devant la vitrine, sans s'arrêter. Ces soirs-là, il y avait un sac sur notre paillasson. Nous pensions que c'était le voisin.
:::

## Récapitulatif {#S7}

:::resume
Un téléphone simple peut servir de banque, si quelqu'un tient le registre. Ce registre empêche de payer deux fois. Une entreprise peut le tenir, ou des milliers d'ordinateurs : on échange alors des risques. Chaque moyen a un coût et des dépendances. Garde-en toujours deux, dont un qui marche quand plus rien ne répond.
:::

:::references
- [suri-jack-2016] couvre : l'argent mobile au Kenya.
- [bateman-2019] couvre : la critique de cette étude.
- [nakamoto-2008] couvre : le registre public du bitcoin.
- [riksbank-paiements-2025] couvre : les parts d'espèces et le besoin de payer en cas de crise.
:::
