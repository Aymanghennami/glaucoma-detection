"""
Visualisation de la matrice de confusion
"""

import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix


def plot_confusion_matrix(y_true, y_pred, save_path=None):
    """
    Affiche et sauvegarde la matrice de confusion
    
    Args:
        y_true: Labels réels
        y_pred: Prédictions
        save_path: Chemin de sauvegarde (optionnel)
    """
    # Calculer la matrice de confusion
    cm = confusion_matrix(y_true, y_pred)
    
    # Créer la figure
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=['Normal', 'Glaucome'],
                yticklabels=['Normal', 'Glaucome'])
    
    plt.title('Matrice de Confusion', fontsize=16, fontweight='bold')
    plt.ylabel('Vraie Classe', fontsize=12)
    plt.xlabel('Classe Prédite', fontsize=12)
    
    plt.tight_layout()
    
    # Sauvegarder si un chemin est fourni
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Matrice de confusion sauvegardée: {save_path}")
    
    plt.show()


if __name__ == "__main__":
    print("Module de visualisation de la matrice de confusion")
    print("Fonctions disponibles:")
    print("  - plot_confusion_matrix()")
