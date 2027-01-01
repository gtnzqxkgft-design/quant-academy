## Le bilan {#S1}

:::presentation
Six mois ont passé. Certaines décisions ont bien fini, d'autres non. Le bilan facile applaudit les premières et gronde les secondes. Ce chapitre en apprend un autre : juger une décision avec ce que l'on savait, retirer la part de la chance, comparer avec un endroit où rien n'a changé, et n'en garder qu'une seule règle, chiffrée. C'est la fin du module. Les entreprises sont fictives. Les faits réels portent leur source.
:::

:::objectifs
- Séparer la qualité d'une décision et sa fin.
- Prévoir le retour vers l'habitude après un mois extrême.
- Mesurer l'effet d'un changement avec un témoin.
- Écrire une règle, et dire ce qu'elle coûte.
:::

## Bonne décision, mauvaise fin {#S2}

:::definition id=def-resultat titre="Juger sur la fin"
Une fin contient deux choses : la décision, et la chance. Juger une décision d'après sa fin seulement, c'est l'erreur du **résultat**. On la corrige en relisant ce que l'on savait avant.
:::

:::exemple titre="La même décision, deux fins"
En 1988, Jonathan Baron et John Hershey racontent à des gens une décision, médicale ou d'argent. Aux uns, ils disent qu'elle a bien fini. Aux autres, qu'elle a mal fini. Tout le reste est identique. Que se passe-t-il ?

--- solution ---

Ceux qui lisent la bonne fin trouvent la décision meilleure, et celui qui l'a prise plus capable. Pourtant, il savait exactement la même chose dans les deux histoires. Une équipe a refait la première expérience en 2023, avec 692 personnes au lieu de 20, et l'effet est toujours là. Le connaître ne suffit pas à s'en défaire. Il faut un papier, daté d'avant.
:::

:::attention
Cela ne veut pas dire que les fins ne comptent pas. Une décision qui finit mal dix fois sur dix n'a pas de malchance.
:::

:::point id=P1 type=nombre unite="€" reponse="1000"
Un pari rapporte 3 000 € avec 60 % de chances, et fait perdre 2 000 € sinon. Combien rapporte-t-il en moyenne ?
:::

## La part de la chance {#S3}

:::definition id=def-chance titre="Le retour vers l'habitude"
Après un résultat très haut ou très bas, le suivant est souvent plus proche de la moyenne. Il n'y a pas de cause à chercher : une partie de l'écart était de la chance, et la chance ne se répète pas sur commande.
:::

:::python
```python
import random
random.seed(4)
g = random.gauss
a = [g(50, 10) for i in range(40)]
b = [g(50, 10) for i in range(40)]
t = range(40)
t = sorted(t, key=lambda i: -a[i])
t = t[:5]
print(round(sum(a[i] for i in t)/5))
print(round(sum(b[i] for i in t)/5))
```
```sortie
67
53
```
:::

:::exemple titre="Quarante vendeurs identiques"
Ce programme invente quarante vendeurs exactement aussi bons : 50 ventes en moyenne, avec des hauts et des bas. Il prend les cinq meilleurs du premier mois, puis regarde les mêmes au deuxième. Que montrent les deux nombres ?

--- solution ---

Le premier mois, ces cinq-là ont l'air très forts. Le deuxième, ils redeviennent ordinaires. Aucun n'a changé : ils étaient pareils depuis le début. On avait choisi les plus chanceux. Si tu leur avais donné une prime, tu aurais cru qu'elle les avait endormis. Dans la vraie vie, les gens ne sont pas identiques, et une part de l'écart reste. Il faut plusieurs mois pour savoir laquelle.
:::

:::attention
Former les plus mauvais du mois « marche » toujours un peu. Ils seraient remontés sans toi.
:::

:::point id=P2 type=nombre unite="pièces" reponse="1200"
Un magasin vend d'habitude 1 000 pièces par mois. En mars, il en vend 1 400. La moitié de l'écart est de la chance. Combien en attendre en avril ?
:::

## Comparer à quoi ? {#S4}

:::definition id=def-temoin titre="Témoin"
Un endroit semblable, où l'on n'a rien changé. Il montre ce qui serait arrivé sans ta règle : la saison, le carburant, les vacances.
:::

:::propriete id=prop-temoin titre="L'effet d'un changement"
Ici, un nombre passe de $a_1$ à $a_2$ après un changement. Chez le témoin, il passe de $b_1$ à $b_2$. Si les deux endroits auraient bougé pareil sans le changement, celui-ci a fait baisser le nombre de $(a_1 - a_2) - (b_1 - b_2)$.
:::

:::demonstration de=prop-temoin
Sans le changement, le nombre d'ici aurait baissé comme chez le témoin, de $b_1 - b_2$. Il aurait donc fini à $a_1 - (b_1 - b_2)$. Il a fini à $a_2$. La différence entre ce qui serait arrivé et ce qui est arrivé vaut $a_1 - (b_1 - b_2) - a_2$, c'est-à-dire $(a_1 - a_2) - (b_1 - b_2)$. Tout repose sur le « si » du début. On ne peut pas le prouver. On peut le rendre crédible, en vérifiant que les deux endroits bougeaient ensemble avant.
:::

:::attention
Choisis le témoin **avant** de voir les résultats. Après, on trouve toujours un témoin qui nous donne raison.
:::

:::point id=P3 type=nombre unite="retards" reponse="15"
Ici, avec la règle, les retards passent de 80 à 50. Ailleurs, sans elle, de 80 à 65. Combien de retards la règle a-t-elle évités ?
:::

## Une seule chose à changer {#S5}

:::definition id=def-regle titre="Une règle"
Une phrase qui dit **quand**, **quoi**, et **combien**. « Au-dessus de 5 000 €, on relit à deux. » Elle se suit sans courage ni mémoire. Elle a un coût, et elle a une date où l'on vérifie qu'elle sert encore.
:::

:::methode titre="Le bilan de six mois"
1. Relire le carnet, seul, avant la réunion.
2. Pour chaque décision : que savait-on ? La reprendrait-on ?
3. Retirer les mois extrêmes, qui parlent surtout de chance.
4. Chercher un témoin pour chaque réussite que l'on veut raconter.
5. Choisir une chose, l'écrire comme une règle, et prendre rendez-vous.
:::

:::exemple titre="Le bilan de ce module"
Six mois aux commandes. Le fournisseur muet, la machine au bruit de canard, le lancement, les ventes folles. Que garde-t-on ?

--- solution ---

La machine a plu, mais c'est l'essai qui était la bonne décision, et il aurait été bon même si elle avait déçu. Le mois record ne dit presque rien. Le fournisseur a rappelé : c'était de la chance, et il aurait pu ne pas le faire. Une seule règle sort de tout cela : « Quand il reste moins de quinze jours d'une pièce, on appelle un deuxième fournisseur. » Elle coûte un appel. Elle a un nombre. On la relira dans trois mois.
:::

:::attention
« Faire plus attention » n'est pas une règle. C'est ce que l'on écrit quand on a envie de rentrer chez soi.
:::

:::point id=P4 type=nombre unite="€" reponse="300"
Une règle évite 12 erreurs par mois, à 50 € chacune. Elle prend 10 heures, à 30 € l'heure. Combien rapporte-t-elle par mois ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le bilan de mon père"
Le soir de ses soixante ans, mon père a voulu faire « le bilan ». Il avait une feuille, avec une colonne « réussi » et une colonne « raté ». Il remplissait surtout la deuxième. Ma mère a pris le stylo. Qu'a-t-elle fait ?

--- solution ---

Elle a lu la colonne « raté » à voix haute. « L'atelier, fermé. » Elle a écrit à côté : « C'est là que nous nous sommes rencontrés. » « Le voyage, annulé. » Elle a écrit : « Nous avons dormi sous la table, avec les enfants, et c'était une île. » Elle a continué jusqu'en bas. Puis elle a plié la feuille, avec les deux colonnes l'une contre l'autre. Il la garde dans son portefeuille. On ne sait plus laquelle est laquelle.
:::

## Récapitulatif {#S7}

:::resume
Juge une décision avec ce que l'on savait, et non avec sa fin. Après un résultat extrême, attends-toi à revenir vers l'habitude. Pour savoir si un changement a servi, compare avec un témoin, choisi d'avance. Et ne garde qu'une chose : une règle avec un nombre, un coût, et une date où l'on vérifie qu'elle sert encore.
:::

:::references
- [baron-hershey-1988] couvre : la même décision, jugée selon sa fin.
- [biais-resultat-replique] couvre : l'expérience refaite en 2023.
- [mauboussin-chance] couvre : quand la chance pèse lourd, juger la méthode.
- [oliva-watson-leitax] couvre : mesurer qui se trompe, et de combien.
:::
