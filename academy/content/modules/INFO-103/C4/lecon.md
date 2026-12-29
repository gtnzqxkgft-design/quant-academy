## Une heure de calcul, et puis rien {#S1}

:::presentation
Les variables disparaissent quand le programme s'arrête. Un **fichier** reste. Ce chapitre apprend à lire et à écrire des fichiers texte, CSV et JSON, à transformer leur texte en nombres, et à garder les accents intacts.
:::

:::objectifs
- Lire et écrire un fichier sans l'effacer par erreur.
- Lire une colonne d'un CSV par son nom.
- Convertir et nettoyer des nombres écrits en texte.
- Enregistrer un résultat en CSV ou en JSON.
- Choisir un encodage explicite.
:::

Les portefeuilles et les prix de ce chapitre sont inventés.

## Ouvrir, écrire, refermer {#S2}

:::definition id=def-fichier titre="Ouvrir un fichier"
`with open(nom, mode) as f:` ouvre le fichier, puis le referme à la fin du bloc, même après une erreur.

- `"r"` lit : c'est le choix par défaut.
- `"w"` efface tout, puis écrit.
- `"a"` ajoute à la fin.

`f.write(t)` écrit exactement `t` : la fin de ligne `"\n"` s'ajoute à la main. `f.read()` rend tout le texte, `f.readlines()` la liste des lignes, et `for l in f:` donne une ligne à la fois.
:::

:::point id=P1 type=nombre reponse="3"
Un fichier contient une ligne `A`, une ligne vide, puis une ligne `B`. Combien d'éléments dans `f.readlines()` ?
:::

## Une colonne par son nom {#S3}

:::definition id=def-dictreader titre="`csv.DictReader`"
`csv.DictReader(f)` lit la première ligne comme des titres, puis fait de chaque ligne suivante un dictionnaire : `l["prix"]` donne la colonne `prix`, où qu'elle soit. Toutes les valeurs sont du **texte**. Pour des points-virgules : `csv.DictReader(f, delimiter=";")`.
:::

:::python
```python
import csv
f = ["nom,q", "ALTO,3", "BUZE,5"]
for l in csv.DictReader(f):
    print(l["nom"], int(l["q"]))
```
```sortie
ALTO 3
BUZE 5
```
:::

:::point id=P2 type=nombre reponse="15"
La colonne `q` contient `3`, `5` et `7`. Que vaut la somme de `int(l["q"])` sur toutes les lignes ?
:::

## Du texte aux nombres {#S4}

:::propriete id=prop-nettoyer titre="Nettoyer une valeur"
- `x.strip()` retire les blancs et la fin de ligne.
- `x.replace(",", ".")` change la virgule en point.
- `float("")` provoque une erreur : on teste `x != ""` avant.

Une case vide veut dire « inconnu ». On l'écarte du calcul, et on dit combien il en manque.
:::

:::point id=P3 type=nombre reponse="6"
Une colonne contient `"4"`, `""` et `"8"`. Quelle est la moyenne des cases remplies ?
:::

## Garder son travail {#S5}

:::definition id=def-json titre="JSON"
Le **JSON** écrit en texte des dictionnaires, des listes, des nombres et des textes, et garde leurs types.

- `json.dump(d, f)` et `json.load(f)` : avec un fichier.
- `json.dumps(d)` et `json.loads(t)` : avec un texte.
:::

Avec un vrai fichier, `csv.DictWriter` écrit les titres et les lignes, et protège les virgules contenues dans les textes. Ouvre ce fichier avec `newline=""`.

:::point id=P4 type=nombre reponse="7"
`d = json.loads('{"a": 2, "b": 5}')`. Que vaut `d["a"] + d["b"]` ?
:::

## Les accents {#S6}

:::definition id=def-encodage titre="Encodage"
Un fichier ne contient que des **octets**, des nombres de 0 à 255. L'encodage relie ces nombres aux lettres. En **UTF-8**, une lettre simple prend 1 octet, une lettre accentuée française 2. Écris `encoding="utf-8"` à chaque ouverture, en lecture comme en écriture.
:::

:::point id=P5 type=nombre reponse="5"
Combien d'octets prend le mot `café`, en UTF-8 ?
:::

## Comme un quant {#S7}

:::exemple titre="Un fichier reçu ce matin"
Un fichier `prix.csv` arrive d'un tableur français. Que vérifies-tu avant de calculer ?

--- solution ---

1. **Le séparateur** : virgule, ou point-virgule ?
2. **Les accents** : le premier nom s'affiche-t-il bien ?
3. **Les titres** : les colonnes ont-elles le nom attendu ?
4. **Les nombres** : virgules, espaces, signes `€`.
5. **Les trous** : combien de cases vides, et quels jours ?
:::

**Ton tour.** Exporte un petit tableau depuis ton tableur, en CSV. Ouvre-le avec un éditeur de texte, et cherche les cinq points.

## Récapitulatif {#S8}

:::resume
- `with open(…)` : ouvert, puis refermé.
- `"w"` efface, `"a"` ajoute.
- `DictReader` : une colonne par son nom, en texte.
- Vide n'est pas zéro.
- JSON garde les types.
- `encoding="utf-8"`, partout.
:::

:::references
- [python-tutoriel-fr] couvre : la lecture et l'écriture de fichiers, et le module `json`.
- [mit-6-0001] couvre : les fichiers et les structures de données ; en anglais.
:::
