"""
Data Augmentation pour les images médicales
"""

import torchvision.transforms as transforms


def get_train_transforms():
    """
    Retourne les transformations pour l'entraînement
    
    Returns:
        Transformations composées
    """
    # TODO: Implémenter les transformations d'augmentation
    return transforms.Compose([
        transforms.ToPILImage(),
        # TODO: Ajouter RandomHorizontalFlip
        # TODO: Ajouter RandomRotation
        # TODO: Ajouter ColorJitter
        transforms.ToTensor(),
        # TODO: Ajouter Normalize
    ])


def get_val_transforms():
    """
    Retourne les transformations pour la validation/test
    
    Returns:
        Transformations composées
    """
    # TODO: Implémenter les transformations sans augmentation
    return transforms.Compose([
        transforms.ToPILImage(),
        transforms.ToTensor(),
        # TODO: Ajouter Normalize
    ])


if __name__ == "__main__":
    print("Module d'augmentation de données")
    print("Fonctions disponibles:")
    print("  - get_train_transforms()")
    print("  - get_val_transforms()")
