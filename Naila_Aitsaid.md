# Immunohistochimie (EpCAM) : analyse au seuil 0–150

## Objectif
Réanalyser de manière indépendante et reproductible le marquage EpCAM sur les 9 images IHC en appliquant un seuil unique (0–150) identique pour toutes les conditions, afin d’évaluer l’impact du seuillage sur les résultats et de vérifier quelles affirmations de Northbridge et de Westhaven sont réellement soutenues par les données après nettoyage.

## Méthode
Nous avons analysé avec Fiji les neuf images IHC : trois contrôles négatifs, trois contrôles positifs et trois images traitées. Nous avons d’abord utilisé l’outil Colour Deconvolution avec les vecteurs H DAB, qui sépare la coloration des noyaux (hématoxyline) du marquage brun (DAB). Les mesures ont été faites sur le canal Colour_2, qui correspond au DAB.

Un seuil de 0–150 a ensuite été appliqué de la même façon aux neuf images. C’est l’intervalle que Westhaven déclare pour ses contrôles ; nous l’avons aussi gardé pour les images traitées, afin que les conditions soient comparables. Pour chaque image, nous avons mesuré le pourcentage de surface marquée sur l’image entière, puis calculé la moyenne par condition.

Enfin, nous avons testé trois seuils (0–75, 0–150 et 0–200) sur l’image IHC_TRT_01, pour voir à quel point le résultat dépend de ce réglage.

## Résultats

| Condition | Northbridge | Westhaven | Notre analyse |
|---|---:|---:|---:|
| Négatif (%) | 0,07 (n = 2) | 0,001 (n = 3) | 0,001 (n = 3) |
| Positif (%) | 66,61 (n = 3) | 55,51 (n = 3) | 55,37 (n = 3) |
| Traité (%) | 47,98 (n = 3) | 8,72 (n = 2) | 30,44 (n = 3) |
| Diminution (%) | 27,97 | 84,30 | 45,02 |

Les valeurs des laboratoires sont recalculées après nettoyage : doublons retirés (20 lignes IHC au départ, 16 après nettoyage), valeur manquante non remplacée, valeur impossible de 140 % écartée.

![Comparaison IHC au seuil 0–150](results/ihc/ihc_comparison.png)

Test du seuil (IHC_TRT_01) : 75 : 8,53 % ; 150 : 26,62 % ; 200 : 43,06 %.

L’[export Fiji](results/ihc/IHC_fiji_resultats,csv.csv) contient aussi des lignes répétées, les essais de seuil et des mesures invalides (surface de 9387 ou 22750 pixels). Seules les mesures sur l’image entière (1482752 pixels) sont retenues.

## Interprétation
On voit clairement la différence entre les contrôles négatifs (0,001 %) et les positifs (55,37 %). Après traitement, le marquage baisse à 30,44 %, ce qui représente une diminution d’environ 45 %. Cette baisse se situe entre celle de Northbridge (environ 28 %) et celle de Westhaven (environ 84 %).

L’écart entre les deux laboratoires vient en grande partie du choix des seuils : Northbridge a pris une plage très large (0–200), alors que Westhaven a gardé 0–150 pour les contrôles mais l’a resserrée à 0–75 pour les traités. Changer le seuil d’un groupe à l’autre fausse la comparaison, car on exclut des pixels moyennement marqués uniquement dans les images traitées : la baisse observée vient alors en partie du réglage lui-même et non uniquement du traitement.

## Conclusion
En appliquant un seuil unique à toutes nos images, on observe bien une diminution du marquage EpCAM, mais elle reste moins marquée que celle rapportée par Westhaven. Le résultat final dépend donc beaucoup de ce paramètre. De plus, comme nous n’avons analysé que trois champs par condition sur des images simulées, ces données ne suffisent pas pour affirmer que le traitement est réellement efficace.

## Aide de l’IA
Pour la partie IHC, Claude a guidé les manipulations dans Fiji, écrit le code (dont celui de la figure), proposé les règles de nettoyage, et j’ai réalisé moi-même les mesures Fiji.
## Mes fichiers

![Comparaison des deux laboratoires](results/ihc/ihc_Labos.png)

[Mesures Fiji retenues (CSV)](results/ihc/fiji_results.csv)
[Export brut de Fiji (CSV)](results/ihc/IHC_fiji_resultats,csv.csv)
[Figure avec notre analyse](results/ihc/ihc_comparison.png)
