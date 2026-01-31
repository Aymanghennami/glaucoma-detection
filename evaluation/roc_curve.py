"""
Visualisation de la courbe ROC
"""

import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, roc_auc_score


def plot_roc_curve(y_true, y_probs, save_path=None):
    """
    Affiche et sauvegarde la courbe ROC
    
    Args:
        y_true: Labels réels
        y_probs: Probabilités prédites
        save_path: Chemin de sauvegarde (optionnel)
    """
    # Calculer la courbe ROC
    fpr, tpr, thresholds = roc_curve(y_true, y_probs)
    auc = roc_auc_score(y_true, y_probs)
    
    # Créer la figure
    plt.figure(figsize=(8, 6))
    plt.plot(fpr, tpr, linewidth=2, label=f'AUC = {auc:.4f}')
    plt.plot([0, 1], [0, 1], 'k--', label='Random Classifier')
    
    plt.xlabel('False Positive Rate', fontsize=12)
    plt.ylabel('True Positive Rate (Sensitivity)', fontsize=12)
    plt.title('Courbe ROC', fontsize=16, fontweight='bold')
    plt.legend(fontsize=12)
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    # Sauvegarder si un chemin est fourni
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Courbe ROC sauvegardée: {save_path}")
    
    plt.show()


if __name__ == "__main__":
    print("Module de visualisation de la courbe ROC")
    print("Fonctions disponibles:")
    print("  - plot_roc_curve()")
