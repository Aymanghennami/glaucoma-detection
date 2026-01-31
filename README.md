# 🏥 Glaucoma Detection System
## Deep Learning-based Glaucoma Detection using OCT and Fundus Images

Système de détection automatique du glaucome utilisant la fusion d'images OCT et Fundus avec des réseaux de neurones convolutionnels.

---

## 📋 Description

Ce projet implémente un système de détection du glaucome basé sur l'apprentissage profond en utilisant :
- **Images Fundus** (fond d'œil)
- **Images OCT** (Optical Coherence Tomography)
- **Fusion des deux modalités** pour améliorer les performances

---

## 🎯 Objectifs

- Développer des CNN pour chaque modalité (Fundus et OCT)
- Implémenter une architecture de fusion multi-modale
- Comparer les performances des modèles individuels et fusionnés
- Atteindre une accuracy > 90% et une sensitivity > 90%

---

## 📂 Structure du Projet

```
glaucoma-detection/
│
├── data/                    # Données d'entraînement
│   ├── fundus/
│   └── oct/
│
├── preprocessing/           # Scripts de prétraitement
│   ├── fundus_preprocess.py
│   ├── oct_preprocess.py
│   └── augmentation.py
│
├── models/                  # Architectures des modèles
│   ├── fundus_cnn.py
│   ├── oct_cnn.py
│   └── fusion_model.py
│
├── training/                # Scripts d'entraînement
│   ├── train_fundus.py
│   ├── train_oct.py
│   └── train_fusion.py
│
├── evaluation/              # Évaluation et métriques
│   ├── metrics.py
│   ├── confusion_matrix.py
│   └── roc_curve.py
│
├── utils/                   # Utilitaires
│   ├── dataloader.py
│   ├── config.py
│   └── helpers.py
│
├── results/                 # Résultats et modèles sauvegardés
│   ├── models/
│   ├── plots/
│   └── reports/
│
├── main.py                  # Point d'entrée principal
├── requirements.txt         # Dépendances
└── README.md               # Ce fichier
```

---

## 🛠️ Installation

```bash
# Cloner le repository
git clone https://github.com/votre-username/glaucoma-detection.git
cd glaucoma-detection

# Installer les dépendances
pip install -r requirements.txt
```

---

## 🚀 Utilisation

```bash
# Entraîner le modèle de fusion
python main.py --mode train --model fusion

# Entraîner uniquement Fundus
python main.py --mode train --model fundus

# Entraîner uniquement OCT
python main.py --mode train --model oct

# Faire une prédiction
python main.py --mode predict --fundus path/to/fundus.jpg --oct path/to/oct.jpg
```

---

## 📊 Résultats Attendus

| Modèle | Accuracy | Sensitivity | Specificity | AUC-ROC |
|--------|----------|-------------|-------------|---------|
| Fundus seul | ~85-90% | ~85% | ~85% | ~0.85-0.90 |
| OCT seul | ~80-85% | ~80% | ~85% | ~0.80-0.88 |
| **Fusion** | **>90%** | **>90%** | **>90%** | **>0.92** |

---

## 🏗️ Architecture

### CNN Fundus
- ResNet50 / EfficientNet
- Features: 2048-D

### CNN OCT
- ResNet18 / VGG16
- Features: 512-D

### Fusion
- Concaténation des features
- Couches fully connected
- Classification binaire (Normal / Glaucome)

---

## 📈 Métriques d'Évaluation

- **Accuracy** - Précision globale
- **Sensitivity (Recall)** - Détection des vrais positifs
- **Specificity** - Détection des vrais négatifs
- **Precision** - Fiabilité des prédictions positives
- **F1-Score** - Moyenne harmonique
- **AUC-ROC** - Aire sous la courbe ROC

---

## 💻 Technologies

- Python 3.7+
- PyTorch
- OpenCV
- NumPy, Pandas
- Matplotlib, Seaborn
- Scikit-learn

---

## 📄 Licence

Projet académique - 3ème année Génie Informatique

---

