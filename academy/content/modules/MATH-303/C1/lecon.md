## La machine se trompe {#S1}

:::presentation
Une machine range chaque nombre dans une case de taille fixe. Elle arrondit donc presque tout, et elle doit arrêter les calculs infinis en route. Ce chapitre apprend à mesurer ces deux erreurs, et à trouver le réglage où leur somme est la plus petite.
:::

:::objectifs
- Dire quels nombres une machine range exactement.
- Calculer une erreur absolue et une erreur relative.
- Reconnaître une annulation, et réécrire la formule.
- Mesurer l'ordre d'une méthode.
- Choisir le meilleur pas d'une dérivée numérique.
:::

```python
print(0.1 + 0.2 == 0.3)
```

Python affiche `False`.

## Compter avec des moitiés {#S2}

:::definition id=def-binaire titre="Écriture en base 2"
Après la virgule, les chiffres comptent des demis, des quarts, des huitièmes, des seizièmes… En base 2, $0{,}101$ vaut $\frac{1}{2} + \frac{1}{8} = 0{,}625$.

L'écriture s'arrête seulement si la fraction simplifiée a pour dénominateur une **puissance de 2**.
:::

Un dixième a pour dénominateur $10 = 2 \times 5$ : son écriture en base 2 ne s'arrête pas. La machine range un nombre très proche, jamais un dixième.

:::point id=P1 type=nombre reponse="0.75"
En base 2, un nombre s'écrit $0{,}11$. Que vaut-il en base 10 ?
:::

## Seize chiffres, pas un de plus {#S3}

:::definition id=def-flottant titre="Nombre à virgule flottante"
Un signe, un nombre fixe de **chiffres significatifs**, et un exposant qui place la virgule. Python garde 53 chiffres en base 2, soit environ **16 chiffres** en base 10.

L'erreur **relative** d'un arrondi reste proche de $10^{-16}$, quelle que soit la taille du nombre. L'erreur **absolue** grandit avec lui.
:::

Ajouter un très petit nombre à un très grand peut ne rien changer : c'est une **absorption**. On ne teste donc pas l'égalité de deux nombres à virgule, mais leur distance.

:::point id=P2 type=nombre reponse="1230"
Une machine garde 3 chiffres significatifs. Que range-t-elle pour 1 234 ?
:::

## La soustraction dangereuse {#S4}

:::definition id=def-erreurs titre="Erreur absolue, erreur relative, annulation"
- **Absolue** : distance entre la valeur calculée et la vraie valeur.
- **Relative** : cette distance, divisée par la vraie valeur.
- **Annulation** : en soustrayant deux nombres proches, on efface les chiffres justes. L'erreur relative explose.
:::

:::propriete id=met-reecrire titre="Réécrire pour ne plus soustraire"
$$\sqrt{x+1} - \sqrt{x} = \frac{1}{\sqrt{x+1} + \sqrt{x}}$$
:::

:::demonstration de=met-reecrire
On multiplie la différence par $\frac{\sqrt{x+1} + \sqrt{x}}{\sqrt{x+1} + \sqrt{x}} = 1$. En haut, le produit $(a - b)(a + b)$ donne $a^2 - b^2 = (x + 1) - x = 1$.
:::

:::point id=P3 type=nombre reponse="2" unite="%"
La vraie valeur est 50. La machine trouve 49. Quelle est l'erreur relative ?
:::

## S'arrêter trop tôt {#S5}

:::definition id=def-troncature titre="Erreur de troncature"
L'erreur commise en remplaçant un calcul infini (limite, série, intégrale) par un calcul fini. Elle existerait même sur une machine sans arrondi.
:::

:::propriete id=prop-ordre titre="Ordre d'une méthode"
Une méthode est d'**ordre $p$** si son erreur est proche de $C h^p$, avec $h$ le pas. Diviser le pas par $c$ divise alors l'erreur par $c^p$.

- Dérivée simple $\frac{f(x+h) - f(x)}{h}$ : ordre 1.
- Dérivée centrée $\frac{f(x+h) - f(x-h)}{2h}$ : ordre 2.
:::

:::demonstration de=prop-ordre
La formule de Taylor donne $f(x+h) = f(x) + h f'(x) + \frac{h^2}{2} f''(x) + \dots$ En divisant par $h$, la dérivée simple vaut $f'(x) + \frac{h}{2} f''(x) + \dots$ : l'erreur est proportionnelle à $h$. Dans la formule centrée, les termes en $h^2$ de $f(x+h)$ et de $f(x-h)$ sont égaux et s'annulent. Le premier terme restant donne une erreur en $h^2$.
:::

:::point id=P4 type=nombre reponse="6.1"
Avec $f(x) = x^2$, $x = 3$ et $h = 0{,}1$, que vaut $\frac{f(x+h) - f(x)}{h}$ ?
:::

## Le meilleur pas {#S6}

:::propriete id=prop-pas titre="Équilibre des deux erreurs"
Pour une dérivée simple, avec une précision machine $\varepsilon \approx 10^{-16}$ :
$$\text{erreur} \approx h + \frac{\varepsilon}{h}$$
Elle est la plus petite quand les deux termes sont égaux, soit $h = \sqrt{\varepsilon} \approx 10^{-8}$. Pour la formule centrée, $h^2 = \frac{\varepsilon}{h}$ donne $h \approx 10^{-5}$.
:::

:::demonstration de=prop-pas
On dérive $h + \frac{\varepsilon}{h}$ par rapport à $h$ : $1 - \frac{\varepsilon}{h^2}$. Cette dérivée s'annule pour $h^2 = \varepsilon$. Avant ce point elle est négative, après elle est positive : c'est bien un minimum. Les constantes, qui dépendent de la fonction, sont prises ici égales à 1.
:::

:::point id=P5 type=nombre reponse="-11"
L'erreur d'arrondi d'une dérivée vaut environ $10^{-16} \div h$. Pour $h = 10^{-5}$, quel est l'exposant de cette erreur ?
:::

## Comme un quant {#S7}

:::exemple titre="La sensibilité d'une option"
Un programme donne le prix d'une option. Tu veux savoir de combien ce prix bouge quand l'action, qui vaut 100 €, monte un peu. Quel pas choisir ?

--- solution ---

1. **La formule** : la dérivée centrée, car elle coûte seulement deux prix.
2. **L'échelle** : l'action vaut 100, donc on raisonne en pas **relatif**. Un pas de $10^{-5}$ fois 100 donne $0{,}001$ €.
3. **Le doute** : si le prix vient lui-même d'un calcul juste à 6 chiffres seulement, on remplace $10^{-16}$ par $10^{-6}$. L'équilibre $h^3 = 10^{-6}$ donne un pas relatif de $10^{-2}$, soit 1 €.
4. **La vérification** : on compare trois pas voisins. Si la réponse bouge peu, on la garde.
:::

**Ton tour.** Dans Python, calcule `((1 + h)**2 - 1) / h` pour `h` valant `1e-2`, `1e-5`, `1e-8`, `1e-11`, `1e-14`. Note à chaque fois l'écart avec 2. Où est le minimum ?

## Récapitulatif {#S8}

:::resume
- Un dixième n'a pas d'écriture finie en base 2.
- Environ 16 chiffres significatifs, pas plus.
- On compare des distances, pas des égalités.
- Soustraire deux nombres proches détruit les chiffres justes.
- Ordre $p$ : l'erreur suit $h^p$.
- Meilleur pas : troncature égale arrondi.
:::

:::references
- [driscoll-braun-fnc] couvre : les nombres à virgule flottante, l'annulation et les différences finies ; en anglais.
- [mit-18-330] couvre : l'analyse numérique de base, racines, intégration et équations différentielles ; en anglais.
:::
