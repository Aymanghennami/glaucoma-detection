#!/bin/bash

# Script d'initialisation Git pour le projet Glaucoma Detection
# À exécuter dans le dossier racine du projet

echo "======================================================================"
echo "INITIALISATION DU DÉPÔT GIT - GLAUCOMA DETECTION"
echo "======================================================================"

# 1. Initialiser le dépôt Git
echo ""
echo "1. Initialisation du dépôt Git..."
git init

# 2. Ajouter tous les fichiers
echo ""
echo "2. Ajout des fichiers au staging..."
git add .

# 3. Créer le premier commit
echo ""
echo "3. Création du premier commit..."
git commit -m "Initial commit: Structure de base du projet

- Structure de dossiers complète
- Modules: preprocessing, models, training, evaluation, utils
- Configuration et README
- Scripts d'entraînement de base (Fundus, OCT, Fusion)
- Métriques d'évaluation (Accuracy, Sensitivity, Specificity, AUC-ROC)
- Gitignore configuré"

# 4. Instructions pour GitHub
echo ""
echo "======================================================================"
echo "✅ DÉPÔT GIT INITIALISÉ AVEC SUCCÈS!"
echo "======================================================================"
echo ""
echo "📝 PROCHAINES ÉTAPES POUR POUSSER SUR GITHUB:"
echo ""
echo "1. Créer un nouveau repository sur GitHub:"
echo "   https://github.com/new"
echo "   Nom suggéré: glaucoma-detection"
echo ""
echo "2. Lier le dépôt local à GitHub:"
echo "   git remote add origin https://github.com/VOTRE-USERNAME/glaucoma-detection.git"
echo ""
echo "3. Pousser le code:"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "======================================================================"
