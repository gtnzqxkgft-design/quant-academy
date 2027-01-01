## Un vélo, de mémoire {#S1}

:::presentation
Tu as relu, c'était clair, et le lendemain il ne reste presque rien. Ce chapitre explique quoi faire ce soir à la place. On y verra des vélos qui ne peuvent pas rouler, deux groupes qui échangent leurs places en une semaine, et une page qui devient cinq questions. Le cours de psychologie explique pourquoi la mémoire fonctionne ainsi. Ici, on s'occupe du geste.
:::

:::objectifs
- Distinguer reconnaître une page et la savoir.
- Comparer relire et se tester, selon la date du contrôle.
- Transformer une page en questions, et prévoir le temps.
- Mesurer l'écart entre la note annoncée et la note obtenue.
:::

## C'est le livre qui sait {#S2}

:::definition id=def-illusion titre="L'illusion de savoir"
**Reconnaître** une page, et croire qu'on saurait la **redire**. Le texte est sous les yeux, et c'est lui qui fait le travail.
:::

:::methode titre="Qui sait : toi, ou le livre ?"
1. Lis la page une fois.
2. Donne-toi une note sur 10.
3. Ferme le livre.
4. Écris ce que tu sais, ou dessine-le.
5. Rouvre, et compare.
:::

:::exemple titre="Les vélos de Liverpool"
64 personnes qui ne font pas de vélo en dessinent un de mémoire. 44 % placent mal la chaîne. On refait l'exercice avec un vrai vélo devant les yeux : 12 %. Que faut-il en penser ?

--- solution ---

$44 - 12 = 32$ points d'erreurs en moins. Les gens n'ont rien appris entre les deux. Ils ont regardé. Chez ceux qui font du vélo, environ 6 % seulement se trompent sur la chaîne, de mémoire. Voir souvent apporte peu. Se servir de la chose apporte beaucoup.
:::

:::attention
« C'est clair » veut dire que le texte est bien écrit. Ce n'est pas encore une information sur toi.
:::

:::point id=P1 type=nombre unite="%" reponse="44"
Dans une ville fictive, 150 personnes dessinent un vélo de mémoire. 66 dessins sont faux. Quelle part, en pour cent ?
:::

## Qui gagne, dans une semaine ? {#S3}

:::definition id=def-tester titre="Se tester"
**Aller chercher la réponse dans sa tête, livre fermé**, puis vérifier. Pas de note, pas de juge. Le petit blanc avant la réponse fait partie du travail.
:::

:::exemple titre="Ils échangent leurs places"
Une étude de 2006 compare deux groupes sur le même texte. Après 5 minutes, ceux qui ont relu en retrouvent 81 %, ceux qui se sont testés 75 %. Après une semaine, 40 % et 61 %. Qui a la bonne méthode ?

--- solution ---

Cela dépend de la date. Pour un contrôle dans cinq minutes, relire gagne de 6 points. Pour un contrôle dans une semaine, se tester gagne de 21 points. Ceux qui avaient relu étaient aussi les plus confiants. Ils ne pouvaient pas deviner, le premier soir, qu'ils allaient perdre la moitié.
:::

:::python
```python
textes = 60
teste = 61
relu = 40
ecart = teste - relu
print(ecart)
print(textes * ecart / 100)
```
```sortie
21
12.6
```
:::

:::attention
Des chercheurs pensent que l'avantage de se tester **baisse** quand la matière est très complexe. D'autres répondent qu'il **tient** aussi dans ce cas. Le débat n'est pas clos. Un conseil prudent : teste-toi sur ce que tu as déjà compris.
:::

:::point id=P2 type=nombre unite="idées" reponse="8"
Un texte fictif contient 40 idées. Une semaine après, un groupe en retient 65 %, et l'autre 45 %. Combien d'idées de différence ?
:::

## Une page, cinq questions {#S4}

:::definition id=def-question titre="Une bonne question"
Une question dont la réponse **se fabrique**, et ne se devine pas. Elle commence souvent par « pourquoi », « comment » ou « que se passe-t-il si ».
:::

:::propriete id=prop-hasard titre="Oui ou non, sans rien savoir"
Sur $n$ questions à répondre par oui ou par non, quelqu'un qui répond au hasard obtient en moyenne $n \div 2$ bonnes réponses.
:::

:::demonstration de=prop-hasard
Prends une feuille de réponses quelconque, et écris à côté la feuille contraire : « non » partout où il y a « oui ». Pour chaque question, une seule des deux feuilles a raison. À elles deux, elles ont donc exactement $n$ bonnes réponses, soit $n \div 2$ en moyenne. On peut ranger toutes les feuilles possibles par paires de ce genre. La moyenne générale est donc $n \div 2$.
:::

:::exemple titre="Une page sur les vélos"
Voici trois questions écrites dans la marge : « La chaîne est-elle importante ? », « À quoi sert la chaîne ? », « Que se passerait-il si elle reliait les deux roues ? » Lesquelles garder ?

--- solution ---

La première se devine : une chance sur deux, même sans avoir lu. La deuxième demande une vraie réponse. La troisième demande de comprendre, parce que la roue avant doit tourner avec le guidon. On garde les deux dernières. Cinq par page est un choix de ce cours : c'est assez pour couvrir la page, et assez peu pour le faire ce soir.
:::

:::attention
Surligner, résumer et relire sont classés parmi les techniques les moins utiles d'une comparaison de dix. Elles ne sont pas interdites. Elles ne remplacent pas le moment où le livre est fermé.
:::

:::point id=P3 type=nombre unite="min" reponse="20"
Tu apprends 6 pages. Tu écris 5 questions par page, et chaque réponse prend 40 secondes. Combien de minutes pour répondre à tout ?
:::

## La note que tu te donnes {#S5}

:::definition id=def-ecart titre="L'écart de confiance"
La **note que tu t'annonces**, moins la **note obtenue livre fermé**, toutes les deux sur 10. Proche de zéro : tu es bien réglé, même avec une note basse.
:::

:::exemple titre="Huit sur dix, avant de fermer"
Un élève fictif s'annonce 8 sur 10. Livre fermé, il a 3 bonnes réponses sur 5. Quel est son écart, et qu'en faire ?

--- solution ---

$3 \times 10 \div 5 = 6$ sur 10. L'écart est de $8 - 6 = 2$ points. Il en sait moins qu'il ne croit, et il allait ranger ses affaires. Il reprend les deux questions ratées, et seulement celles-là. La semaine suivante, il s'annoncera peut-être 7. C'est un progrès, même si le nombre baisse.
:::

:::attention
L'écart peut être **négatif** : tu sais plus que tu ne penses. C'est aussi une erreur, et elle fait perdre des soirées, et parfois des rêves.
:::

:::point id=P4 type=nombre unite="points" reponse="3"
Tu t'annonces 9 sur 10. Livre fermé, tu as 12 bonnes réponses sur 20. Quel est l'écart, sur 10 ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Son numéro, sans regarder"
Ma grand-mère me faisait dire son numéro de téléphone. Il était écrit sur le frigo, et elle mettait sa main dessus. « Vas-y. » Je me trompais à l'avant-dernier chiffre, toujours. Nous le faisions dans le bain, dans le bus, et une fois pendant un enterrement, tout bas. J'avais sept ans quand j'ai perdu mes parents dans une gare. Une dame avec un chapeau violet s'est accroupie, et elle a sorti son téléphone. Le numéro était sur le frigo, à trois cents kilomètres. Qu'est-ce que j'avais, moi ?

--- solution ---

Dix chiffres, dans l'ordre. J'ai buté avant l'avant-dernier, j'ai fermé les yeux, et il est venu. Cela a sonné deux fois. « Allô ? » J'ai dit : « C'est moi. » Elle a dit : « Alors tu l'as eu. » Elle a parlé à la dame, puis à un agent, et elle est restée au téléphone avec moi jusqu'à ce que mon père arrive en courant. J'ai quarante ans. Elle vit dans une maison où l'on écrit le nom des gens sur les portes. Dimanche, elle m'a demandé comment on fait pour l'appeler. J'ai mis ma main sur le papier. « Vas-y », ai-je dit. Elle s'est trompée à l'avant-dernier. Nous avons recommencé.
:::

## Récapitulatif {#S7}

:::resume
Une page claire donne l'impression de savoir. Ferme le livre : ce qui revient est à toi. Après cinq minutes, relire gagne ; après une semaine, se tester gagne nettement. Change chaque page en cinq questions dont la réponse se fabrique. Annonce ta note avant, compare après, et reprends seulement ce que tu as raté.
:::

:::references
- [lawson-velo-2006] couvre : les vélos dessinés de mémoire, puis avec un modèle.
- [roediger-karpicke-2006] couvre : relire ou se tester, après cinq minutes et après une semaine.
- [karpicke-2009-strategies] couvre : ce que font les étudiants quand ils révisent seuls.
- [dunlosky-2013] couvre : dix techniques comparées.
- [van-gog-sweller-2015] couvre : la critique, quand la matière est complexe.
- [karpicke-aue-2015] couvre : la réponse à cette critique.
:::
