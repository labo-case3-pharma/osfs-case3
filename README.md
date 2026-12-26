# Crise de la reproductibilité – CASE 3

## Objectif
Réaliser une expertise indépendante des images simulées d’une étude sur un traitement du cancer colorectal (marqueur EpCAM), afin de déterminer quelles affirmations de Northbridge et de Westhaven sont soutenues par les données. L’analyse porte sur l’IHC, l’immunofluorescence et le comptage vivant/mort.

## Reproduction
1. Cloner ce dépôt. Les 14 images originales sont dans `images/`.
2. Mesurer les images avec Fiji/ImageJ selon la section Méthodes.
3. Comparer les mesures à `fiji_results.csv` et aux exports de `results/`.
4. Ouvrir `analysis_starter.ipynb` dans Google Colab, charger les fichiers CSV et exécuter toutes les cellules.
5. Vérifier les tableaux dans `results/` et les graphiques dans `results/figures/`.