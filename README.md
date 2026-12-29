# Case 3 — OSFS (labo-case3-pharma)

## Présentation
Dépôt de travail pour l'étude de cas **OSFS** (Case 3). Il regroupe les données brutes et traitées, le notebook d'analyse ainsi que les documents de synthèse.

## Structure du dépôt
- `analysis_starter.ipynb` : notebook d'analyse (exploration, nettoyage, visualisations).
- `measurements_raw.csv` : mesures brutes.
- `fiji_results.csv` : résultats issus de Fiji / traitement d'image.
- `images/` : images associées à l'étude.
- `NORTHBRIDGE_REPORT.md` : rapport Northbridge.
- `WESTHAVEN_MEMO.md` : mémo Westhaven.

## Utilisation
1. Cloner le dépôt :
  
# Crise de la reproductibilité – CASE 3

## Objectif
Réaliser une expertise indépendante des images simulées d’une étude sur un traitement du cancer colorectal (marqueur EpCAM), afin de déterminer quelles affirmations de Northbridge et de Westhaven sont soutenues par les données. L’analyse porte sur l’IHC, l’immunofluorescence et le comptage vivant/mort.

## Reproduction
1. Cloner ce dépôt. Les 14 images originales sont dans `images/`.
2. Mesurer les images avec Fiji/ImageJ selon la section Méthodes.
3. Comparer les mesures à `fiji_results.csv` et aux exports de `results/`.
4. Ouvrir `analysis_starter.ipynb` dans Google Colab, charger les fichiers CSV et exécuter toutes les cellules.
5. Vérifier les tableaux dans `results/` et les graphiques dans `results/figures/`.
6. Immunofluorescence et viabilité apparente

Méthode

Mesures réalisées avec ImageJ.JS (Safari, iPad). L’ouverture directe des TIFF modifiait les valeurs des pixels (probablement par conversion de couleurs sur l’iPad : 58,02 au lieu de 64,05 pour IF_POS_01). Les images ont donc été converties sans perte en fichiers RAW (RGB 24 bits), puis importées par File > Import > Raw. Les originaux sont inchangés.

• IF : Split Channels, puis Measure sur le canal rouge, image entière, sans seuillage.
• Comptage : canaux vert (vivantes) et rouge (mortes), seuil 60–255, Fill Holes, Watershed, Analyze Particles (taille ≥ 200 px², circularité 0–1, bords exclus).
• Correction visuelle : Watershed a coupé certaines cellules en deux. Comptage vert automatique avant/après : 67/32 ; après correction : 66/29 (avant : objets 58+59 ; après : 1+2, 15+16, 31+32).

Immunofluorescence (mean_red, 0–255)

Image	Notre groupe	Northbridge	Westhaven
Négatif	1,578	1,58	0,00
Non traité	64,045	64,05	135,57
Traité	28,813	28,81	42,19

Le signal rouge diminue de 55,0 % après traitement. Nos valeurs concordent avec celles de Northbridge. Westhaven a binarisé l’image (pixels ≥ 50 = 255) avant de la mesurer : sa moyenne reflète la surface au-dessus du seuil, et non l’intensité du marquage.
### Graphique des résultats


Viabilité apparente : vivantes / (vivantes + mortes)

Équipe	Avant	Après
Northbridge	37/6 : 86,05 %	29/29 : 50,00 %
Westhaven	52/5 : 91,23 %	28/27 : 50,91 %
Notre groupe	66/5 : 92,96 %	29/28 : 50,88 %

Les trois analyses montrent une nette baisse après traitement. L’écart avant traitement vient surtout du nombre de cellules vivantes : les deux laboratoires n’ont pas utilisé Watershed, des cellules accolées ont donc pu être comptées comme une seule. Leurs seuils diffèrent aussi (40 et 80).

Limites

Images simulées, un seul champ par condition, aucune répétition indépendante. La correction visuelle comporte une part de jugement. Il s’agit d’une viabilité apparente sur un champ, qui ne permet pas de conclure sur l’efficacité réelle du traitement.

Preuves

Tableau récapitulatif · captures d’écran dans results.

Assistance IA

Claude (Anthropic) a guidé les manipulations, calculé des valeurs de contrôle, préparé les fichiers RAW, aidé à la correction visuelle et rédigé le code du graphique ainsi que le brouillon de cette section.


## IHC (seuil DAB 0–150, Colour Deconvolution H DAB, image entière)
| Surface (%) | Northbridge | Westhaven | Nous |
|—|—|—|—|
| Négatif | 0,07 (n=2) | 0,001 (n=3) | 0,001 (n=3) |
| Positif | 66,61 (n=3) | 55,51 (n=3) | 55,37 (n=3) |
| Traité | 47,98 (n=3) | 8,72 (n=2) | 30,44 (n=3) |
| Diminution | 27,97 | 84,30 | 45,02 |

Test sur IHC_TRT_01 : seuil 75 : 8,53 % ; 150 : 26,62 % ; 200 : 43,06 %.
[Export Fiji](results/ihc/IHC_fiji_resultats,csv.csv) · [Graphique](results/ihc/ihc_comparison.png) · [Captures IF et comptage](results/results/figures/)

## FAIR et qualité des données
Problèmes : doublons, une valeur manquante, une valeur de 140 %, métriques non comparables (IF binarisée), pas de calibration physique. Doublons retirés, valeurs manquante et impossible exclues sans remplacement (34 lignes → 30).

## Verdict
Le marquage baisse après traitement, mais l’ampleur dépend du seuil. Des seuils différents selon la condition (Westhaven) faussent la comparaison. L’efficacité du traitement n’est pas démontrée.

## Limites
Le notebook, les exports Python et les graphiques de results/figures n’ont pas été recalculés : ils utilisent le seuil IHC 0–120 et d’autres comptages. Pour notre analyse, fiji_results.csv et ce README font foi. Les 4 tableaux de comptage CSV sont absents.

## Contributions et aide IA
membre-1 : Git et assemblage ; membre-2 : IHC ; membre-3 : IF et comptage ; membre-4 : qualité des données.
IA : Claude (étapes Git, rédaction, vérification, aide IHC et code).
de2d79d1cc747a1625ad7dc06609c440efb13873
