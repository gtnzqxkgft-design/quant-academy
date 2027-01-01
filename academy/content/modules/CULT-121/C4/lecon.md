## Trois lycéennes {#S1}

:::presentation
En décembre 1973, au Japon, une plaisanterie entre lycéennes a fait courir toute une ville vers une banque qui allait bien. En mars 2023, 42 milliards de dollars ont quitté une banque américaine en une journée. Ce chapitre explique pourquoi une banque solide peut tomber, comment une rumeur fausse devient vraie, et ce qui arrête la course. Les banques des exercices sont fictives.
:::

:::objectifs
- Expliquer pourquoi chacun a raison de courir, et pourquoi tous ont tort.
- Distinguer une banque solide d'une banque liquide.
- Calculer la vitesse à laquelle une rumeur se répand.
- Savoir ce que couvre la garantie des dépôts, et ce qu'elle peut causer.
:::

## Pourquoi une file {#S2}

:::definition id=def-panique titre="Panique bancaire"
Beaucoup de clients retirent leur argent **en même temps**, parce que chacun craint que les autres le fassent avant lui. Comme on sert dans l'ordre, les premiers ont tout, et les derniers risquent de ne rien avoir.
:::

:::exemple titre="Royaume-Uni, septembre 2007"
Du 14 au 17 septembre 2007, des files se forment devant une banque britannique, Northern Rock. Le pays n'avait pas vu cela depuis l'époque de la reine Victoria. Qui, dans cette file, se trompe ?

--- solution ---

Peut-être personne. Celui qui attend peut croire sa banque solide, et penser que son voisin ne le croit pas. Cela suffit pour se lever tôt. Le prix Nobel d'économie 2022 a récompensé un modèle de 1983 qui le montre : il y a deux situations stables. Personne ne court, et tout va bien. Tout le monde court, et la banque tombe. Rien ne dit d'avance dans laquelle on se réveillera.
:::

:::attention
Une banque ne garde qu'une petite partie de ce qu'elle doit sous forme de billets. Ce n'est pas un secret, ni une faute : c'est ce qui lui permet de prêter.
:::

:::point id=P1 type=nombre unite="clients" reponse="25000"
Une banque a 50 millions d'euros en caisse. Chaque client retire 2 000 €. Combien de clients peut-elle servir ?
:::

## Solide, et à court de billets {#S3}

:::definition id=def-liquide titre="Solide et liquide"
Une banque est **solide** si elle possède plus qu'elle ne doit. Elle est **liquide** si elle peut payer maintenant. Ses prêts sont longs, ses dépôts peuvent partir à midi : elle peut être l'un sans l'autre.
:::

:::propriete id=prop-urgence titre="Le prix de l'urgence"
Pour recevoir une somme $S$ en vendant avec une remise de $p$ %, il faut céder une valeur de $\frac{100\,S}{100 - p}$.
:::

:::demonstration de=prop-urgence
Soit $V$ la valeur cédée. La banque reçoit $V$ moins la remise, soit $V \times \frac{100 - p}{100}$. On veut que cela fasse $S$. Donc $V = \frac{100\,S}{100 - p}$. La perte est $V - S$. Elle grandit plus vite que la remise : avec 10 % de remise, trouver 90 coûte 10. Avec 50 %, trouver 90 coûte 90.
:::

:::exemple titre="Riche, le lundi"
Une banque fictive possède 1 000 millions et en doit 900. On lui réclame 250 millions aujourd'hui, elle en a 50. Elle brade ses prêts à 20 % de remise. Est-elle encore solide, le soir ?

--- solution ---

Oui, encore. Elle a cédé 250 pour recevoir 200 : elle a perdu 50, la moitié de ce qui lui restait. Un deuxième lundi comme celui-là, et elle ne l'est plus. Le manque de billets s'est changé en manque de valeur. C'est ainsi qu'une panique rend malade une banque qui ne l'était pas.
:::

:::attention
« Elle est tombée, donc elle était mauvaise » confond la fin et la cause. Regarde son état **avant** les retraits.
:::

:::point id=P2 type=nombre unite="millions" reponse="30"
Une banque vend en urgence des prêts qui valent 200 millions, avec une remise de 15 %. Combien perd-elle ?
:::

## La rumeur qui devient vraie {#S4}

:::definition id=def-realise titre="Une prédiction qui se réalise"
Une phrase fausse au départ, mais qui pousse les gens à agir de telle sorte qu'**elle devient vraie**. « La banque va fermer » en est un exemple : si assez de clients y croient, elle ferme.
:::

:::exemple titre="Toyokawa, 1973"
Une lycéenne va travailler dans une banque. On la taquine : « c'est risqué ». Environ cinq jours plus tard, c'est la ruée. Combien part en un seul endroit ?

--- solution ---

Dans une agence, environ 490 millions de yens, en 1 650 opérations : près de 297 000 yens à chaque fois. Au total, environ 2 milliards. La banque allait bien. Les récits divergent sur le lieu de la conversation, train ou voiture. Aucun ne dit que les lycéennes voulaient faire peur à qui que ce soit.
:::

:::python
```python
nouveaux = 1
total = 1
for h in range(1, 7):
    nouveaux = nouveaux * 3
    total = total + nouveaux
    print(h, nouveaux, total)
```
```sortie
1 3 4
2 9 13
3 27 40
4 81 121
5 243 364
6 729 1093
```
:::

:::attention
Parfois la peur a une cause. En mars 2023, la Silicon Valley Bank avait annoncé, la veille de la ruée, 1,8 milliard de dollars de pertes. Une panique peut frapper une banque saine ou achever une banque malade.
:::

:::point id=P3 type=nombre unite="personnes" reponse="81"
Une personne connaît une rumeur. Chaque heure, chacun de ceux qui viennent de l'apprendre la répète à 3 autres. Combien l'apprennent pendant la 4e heure ?
:::

## Ce qui vide le trottoir {#S5}

:::definition id=def-garantie titre="Garantie des dépôts"
Un fonds promet de rembourser les clients si leur banque tombe. En France : jusqu'à **100 000 € par client et par banque**, versés en 7 jours ouvrables. Les comptes d'un même client dans une même banque s'additionnent.
:::

:::methode titre="Vérifier ta protection"
1. Fais le total de tes comptes, banque par banque.
2. Compare chaque total à 100 000 €.
3. Vérifie à part les livrets qui suivent d'autres règles.
4. Garde de quoi vivre quelques jours ailleurs.
:::

:::exemple titre="Le parapluie et le surveillant"
La garantie supprime-t-elle le problème ?

--- solution ---

Elle supprime la raison de courir : on sera payé, même en restant chez soi. Mais des clients rassurés ne surveillent plus leur banque, et celle-ci peut prendre plus de risques. Une étude de 61 pays, de 1980 à 1997, trouve que la garantie a plutôt fragilisé les banques, surtout quand les contrôles étaient faibles. Il faut donc les deux : une promesse pour les clients, et quelqu'un qui lit les comptes à leur place. Le nombre de pays ne clôt pas le débat : la façon de garantir compte aussi.
:::

:::attention
Ce cours explique une règle générale, il ne conseille aucune banque. Les montants et les exceptions changent : vérifie-les sur un site officiel.
:::

:::point id=P4 type=nombre unite="€" reponse="35000"
En France, une cliente a 90 000 € sur un compte et 45 000 € sur un autre, dans la même banque. La garantie couvre 100 000 € par client et par banque. Combien n'est pas couvert ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le dernier à table"
Nous étions sept enfants, et il y avait un seul plat. Chacun se servait très vite, et beaucoup trop, de peur qu'il ne reste rien. Ma mère a trouvé une solution. Laquelle ?

--- solution ---

Un soir, avant de poser le plat, elle a dit : « Il y en a un autre dans le four. » On s'est regardés. On s'est servis normalement. Il est même resté deux cuisses. Elle l'a redit le lendemain, et tous les soirs suivants, pendant des années. J'avais trente ans quand j'ai compris. J'ai ouvert le four, un dimanche, en débarrassant. Il était vide, et froid. Je l'ai refermé doucement. « Il en reste un autre ? » a demandé mon fils, derrière moi. « Bien sûr », j'ai dit.
:::

## Récapitulatif {#S7}

:::resume
Une banque solide peut manquer de billets. Comme on sert dans l'ordre, chacun a intérêt à courir si les autres courent. Une rumeur fausse devient alors vraie. Une garantie crédible enlève la raison de courir, mais endort ceux qui surveillaient. Pour juger une chute, regarde l'état de la banque avant la file.
:::

:::references
- [toyokawa-1973] couvre : la rumeur et les retraits de 1973.
- [northern-rock-2008] couvre : les files de 2007.
- [nobel-banques-2022] couvre : pourquoi courir peut être raisonnable.
- [fdic-svb-2023] couvre : les retraits du 9 mars 2023.
- [tresor-garantie] couvre : la garantie en France.
- [fmi-garantie-2000] couvre : le défaut possible des garanties.
:::
