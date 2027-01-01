## Tout le monde sourit {#S1}

:::presentation
Ce chapitre apprend à vérifier l'origine d'un mot. On cherche la première trace, on pose trois questions, et on compte ceux qui ont vraiment cherché. Certaines belles histoires tombent. D'autres tiennent debout. Et quelques-unes finissent par « on ne sait pas », ce qui est une vraie réponse.
:::

:::objectifs
- Mesurer le silence entre une légende et la première trace.
- Poser les trois questions : la date, la forme, le sens.
- Compter des sources, et non des copies.
- Expliquer pourquoi une fausse histoire court plus vite que sa correction.
:::

## La première trace {#S2}

:::definition id=def-trace titre="La première trace"
C'est le **plus ancien texte connu** où l'on lit un mot. Ce n'est pas sa naissance : on parle avant d'écrire. Et cette date peut **reculer**, le jour où l'on trouve un texte plus vieux.
:::

:::exemple titre="Le bistro et les Cosaques"
On raconte qu'en 1814, à Paris, des soldats russes criaient « bystro », vite. Le mot est lu pour la première fois en 1884, en argot, et il désigne le patron. Que vaut l'histoire ?

--- solution ---

Soixante-dix ans de silence, c'est long. Un mot d'argot peut rester quelque temps sans être écrit. Mais aucun texte ne fait le lien avec les soldats, et le premier sens n'est ni « vite », ni un café. Le grand dictionnaire du CNRS juge l'histoire insuffisamment fondée. Il propose une autre piste, un mot de l'Ouest pour un petit domestique, et il ne la donne pas pour sûre. Conclusion : origine obscure.
:::

:::attention
Un silence n'est pas une preuve. Il pose une question. Plus il est long, et plus celui qui raconte l'histoire doit y répondre.
:::

:::point id=P1 type=nombre reponse="5.8"
Une légende place la naissance d'un mot fictif en 1720. La première trace date de 1865. À 25 ans par génération, combien de générations de silence ?
:::

## Trois questions à une belle histoire {#S3}

:::definition id=def-questions titre="Les trois questions"
**La date** : depuis quand l'écrit-on ? **La forme** : les sons ont-ils pu passer d'un mot à l'autre ? **Le sens** : le mot de départ voulait-il bien dire cela ?
:::

:::exemple titre="Deux histoires qui se ressemblent"
Le vasistas viendrait d'une question, « was ist das ? ». Le kangourou viendrait d'une réponse, « je ne sais pas ». Passe-les à l'interrogatoire.

--- solution ---

Le vasistas tient : on le lit en 1760, la forme colle, et l'ouverture servait bien à parler à quelqu'un. Le kangourou tombe sur la troisième question. Banks note le mot le 12 juillet 1770. Dans la langue du lieu, le guugu yimithirr, il nommait une grande espèce. Deux histoires presque jumelles, et une seule est vraie. Il fallait vérifier les deux.
:::

:::attention
Ces trois questions sont un outil de ce cours, tiré de ces exemples. Elles écartent beaucoup de légendes. Elles en laissent passer.
:::

:::point id=P2 type=nombre unite="histoires" reponse="20"
Sur 250 histoires fictives, 80 % sont fausses. Les trois questions écartent 90 % des fausses. Combien de fausses passent quand même ?
:::

## Une source, et dix copies {#S4}

:::definition id=def-source titre="Une source"
C'est **quelqu'un qui est allé voir**. Ceux qui le recopient ne s'ajoutent pas à lui. Cent pages avec la même phrase font **une source**.
:::

:::propriete id=prop-groupes titre="Compter les sources"
Parmi $n$ pages, si des groupes de copieurs comptent $c_1, c_2, \dots, c_g$ pages, il y a au plus $n - (c_1 + \dots + c_g) + g$ sources.
:::

:::demonstration de=prop-groupes
Les pages hors des groupes sont $n - (c_1 + \dots + c_g)$. Chacune compte au plus pour une source. Dans un groupe, toutes les pages disent la même phrase : le groupe entier compte pour une source. Il y a $g$ groupes, donc on ajoute $g$. On écrit « au plus », car deux pages différentes peuvent avoir lu le même livre.
:::

:::python
```python
pages = ["A", "A", "B", "A", "C", "A"]
print(len(pages))
print(len(set(pages)))
```
```sortie
6
3
```
:::

:::exemple titre="D'où vient « travail » ?"
Le programme compte six pages, et trois phrases différentes. Essaie avec « travail » : presque partout, on lit qu'il vient d'un instrument de torture à trois pieux. Est-ce réglé ?

--- solution ---

Non. L'Académie donne cette origine, avec un mot latin attesté au VIe siècle. Elle note aussi un sens plus calme : l'appareil qui tient un cheval que l'on ferre. Un linguiste, Franck Lebas, juge le lien mal prouvé, et propose une racine qui parle de mouvement, proche de l'anglais « travel ». Son texte est un billet, et non un article de revue. On peut donc dire : origine souvent donnée, et discutée.
:::

:::attention
Le nombre de pages mesure le succès d'une histoire. Il ne mesure pas sa vérité.
:::

:::point id=P3 type=nombre unite="sources" reponse="14"
60 pages racontent la même origine fictive. 47 ont exactement la même phrase. Combien de sources différentes, au plus ?
:::

## Pourquoi la fausse histoire court {#S5}

:::definition id=def-legende titre="L'étymologie populaire"
C'est une origine **trouvée après coup**, parce qu'elle **sonne bien**. Elle plaît, elle se retient, et elle se donne comme un petit cadeau.
:::

:::exemple titre="Cinquante ans de retard"
La légende du « je ne sais pas » est démontée depuis les années 1970. On la raconte encore. Comment la faire reculer ?

--- solution ---

Dire « c'est faux » laisse un trou, et la légende revient s'y asseoir. On peut mettre quelque chose à la place : il y avait un habitant, une langue qui a un nom, et un mot précis pour une grande espèce. Ce sont les voyageurs qui ont mis tous les kangourous dans le même sac. C'est aussi une bonne histoire. Cette façon de faire est un conseil de ce cours, et non un résultat mesuré.
:::

:::attention
Avant de corriger quelqu'un, demande-toi pourquoi il aime cette histoire. La réponse te dira comment lui raconter la vraie.
:::

:::point id=P4 type=nombre unite="personnes" reponse="490"
Une fausse histoire fictive gagne 90 personnes par jour. La correction en rattrape 20 par jour. Après 7 jours, combien y croient encore ?
:::

## Comme face à un proche {#S6}

:::exemple titre="D'où vient Solange ?"
Je m'appelle Solange. Mon père dit que c'était une navigatrice. Ma mère dit que c'était une tante très riche. Il n'y a jamais eu de tante, et mon père a le mal de mer. Où chercher la première trace ?

--- solution ---

À la maternité. J'ai demandé la page de mon registre. En bas, il y avait la signature de l'aide-soignante de nuit : Solange. Mes parents avaient dix-neuf ans. Personne n'était venu les voir. Elle leur avait montré comment me tenir, trois nuits de suite. Ils n'avaient pas osé me le dire, à cause du « personne n'était venu ». J'ai retrouvé son numéro. Elle a quatre-vingt-un ans. « Bonjour, ai-je dit. Je m'appelle Solange. » Il y a eu un long silence. Puis elle a demandé : « Et votre papa, il a encore peur de vous casser ? »
:::

## Récapitulatif {#S7}

:::resume
Pour vérifier l'origine d'un mot, cherche la première trace, puis demande la date, la forme et le sens. Compte les sources, et non les copies. Vasistas tient, kangourou tombe, bistro reste obscur, travail se discute. Une fausse histoire court parce qu'on aime la raconter.
:::

:::references
- [bistro-cnrtl] couvre : la première trace et la légende des Cosaques.
- [vasistas-cnrtl] couvre : une belle histoire confirmée.
- [kangourou-macquarie] couvre : le mot noté par Banks, et la légende démontée.
- [travail-academie] couvre : l'origine par l'instrument à trois pieux.
- [travail-lebas] couvre : la critique de cette origine.
:::
