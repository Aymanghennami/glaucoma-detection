"""
Fonctions utilitaires
"""

import os
import torch
import random
import numpy as np


def set_seed(seed=42):
    """
    Fixe les seeds pour la reproductibilité
    
    Args:
        seed: Valeur du seed
    """
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed(seed)
        torch.cuda.manual_seed_all(seed)


def save_checkpoint(model, optimizer, epoch, filepath):
    """
    Sauvegarde un checkpoint
    
    Args:
        model: Modèle à sauvegarder
        optimizer: Optimiseur
        epoch: Numéro de l'époque
        filepath: Chemin de sauvegarde
    """
    checkpoint = {
        'epoch': epoch,
        'model_state_dict': model.state_dict(),
        'optimizer_state_dict': optimizer.state_dict()
    }
    torch.save(checkpoint, filepath)
    print(f"Checkpoint sauvegardé: {filepath}")


def load_checkpoint(filepath, model, optimizer=None):
    """
    Charge un checkpoint
    
    Args:
        filepath: Chemin du checkpoint
        model: Modèle
        optimizer: Optimiseur (optionnel)
    
    Returns:
        int: Numéro de l'époque
    """
    checkpoint = torch.load(filepath)
    model.load_state_dict(checkpoint['model_state_dict'])
    
    if optimizer is not None:
        optimizer.load_state_dict(checkpoint['optimizer_state_dict'])
    
    epoch = checkpoint['epoch']
    print(f"Checkpoint chargé: {filepath} (epoch {epoch})")
    return epoch


def count_parameters(model):
    """
    Compte le nombre de paramètres du modèle
    
    Args:
        model: Modèle PyTorch
    
    Returns:
        int: Nombre de paramètres entraînables
    """
    return sum(p.numel() for p in model.parameters() if p.requires_grad)


if __name__ == "__main__":
    print("Fonctions utilitaires:")
    print("  - set_seed()")
    print("  - save_checkpoint()")
    print("  - load_checkpoint()")
    print("  - count_parameters()")
