"""
Métriques d'évaluation pour la détection du glaucome
"""

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix
)


def calculate_metrics(y_true, y_pred, y_probs=None):
    """
    Calcule toutes les métriques d'évaluation
    
    Args:
        y_true: Labels réels
        y_pred: Prédictions
        y_probs: Probabilités (pour AUC-ROC)
    
    Returns:
        dict: Dictionnaire contenant toutes les métriques
    """
    metrics = {}
    
    # Accuracy
    metrics['accuracy'] = accuracy_score(y_true, y_pred)
    
    # Precision
    metrics['precision'] = precision_score(y_true, y_pred, zero_division=0)
    
    # Sensitivity (Recall)
    metrics['sensitivity'] = recall_score(y_true, y_pred)
    
    # F1-Score
    metrics['f1_score'] = f1_score(y_true, y_pred)
    
    # Specificity
    cm = confusion_matrix(y_true, y_pred)
    if cm.shape == (2, 2):
        tn, fp, fn, tp = cm.ravel()
        metrics['specificity'] = tn / (tn + fp) if (tn + fp) > 0 else 0
    
    # AUC-ROC
    if y_probs is not None:
        metrics['auc_roc'] = roc_auc_score(y_true, y_probs)
    
    return metrics


def print_metrics(metrics):
    """
    Affiche les métriques de manière formatée
    
    Args:
        metrics: Dictionnaire de métriques
    """
    print("\n" + "="*50)
    print("MÉTRIQUES D'ÉVALUATION")
    print("="*50)
    
    for key, value in metrics.items():
        print(f"{key.capitalize():15s}: {value:.4f} ({value*100:.2f}%)")
    
    print("="*50 + "\n")


if __name__ == "__main__":
    print("Module de calcul des métriques")
    print("Fonctions disponibles:")
    print("  - calculate_metrics()")
    print("  - print_metrics()")
