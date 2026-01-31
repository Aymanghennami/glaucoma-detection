"""
DataLoader pour charger les données Fundus et OCT
"""

import os
from torch.utils.data import Dataset, DataLoader


class GlaucomaDataset(Dataset):
    """
    Dataset custom pour les paires d'images Fundus et OCT
    """
    
    def __init__(self, fundus_dir, oct_dir, split='train', transform=None):
        """
        Args:
            fundus_dir: Dossier contenant les images Fundus
            oct_dir: Dossier contenant les images OCT
            split: 'train', 'val', ou 'test'
            transform: Transformations à appliquer
        """
        self.fundus_dir = os.path.join(fundus_dir, split)
        self.oct_dir = os.path.join(oct_dir, split)
        self.transform = transform
        
        # TODO: Charger les chemins des images
        # TODO: Créer les labels (0=normal, 1=glaucome)
        
    def __len__(self):
        """Retourne le nombre d'échantillons"""
        # TODO: Implémenter
        return 0
    
    def __getitem__(self, idx):
        """
        Retourne un échantillon (fundus_img, oct_img, label)
        
        Args:
            idx: Index de l'échantillon
        
        Returns:
            tuple: (fundus_img, oct_img, label)
        """
        # TODO: Charger les images
        # TODO: Appliquer les transformations
        # TODO: Retourner (fundus_img, oct_img, label)
        pass


def get_dataloaders(fundus_dir, oct_dir, batch_size=16, num_workers=2):
    """
    Crée les dataloaders pour train, val, et test
    
    Args:
        fundus_dir: Dossier des images Fundus
        oct_dir: Dossier des images OCT
        batch_size: Taille des batches
        num_workers: Nombre de workers
    
    Returns:
        tuple: (train_loader, val_loader, test_loader)
    """
    # TODO: Créer les datasets
    # TODO: Créer les dataloaders
    pass


if __name__ == "__main__":
    print("Module DataLoader")
    print("Classes disponibles:")
    print("  - GlaucomaDataset")
    print("Fonctions disponibles:")
    print("  - get_dataloaders()")
