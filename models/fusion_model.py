"""
Modèle de fusion des features Fundus et OCT
"""

import torch
import torch.nn as nn
from .fundus_cnn import FundusCNN
from .oct_cnn import OCTCNN


class FusionModel(nn.Module):
    """
    Modèle de fusion combinant les features Fundus et OCT
    """
    
    def __init__(self, num_classes=2, pretrained=True):
        super(FusionModel, self).__init__()
        
        # CNN pour chaque modalité
        self.fundus_cnn = FundusCNN(pretrained=pretrained)
        self.oct_cnn = OCTCNN(pretrained=pretrained)
        
        # Dimension totale après concaténation
        fusion_dim = self.fundus_cnn.feature_dim + self.oct_cnn.feature_dim
        
        # TODO: Implémenter les couches de fusion
        # Couches fully connected pour la classification
        self.fusion_layers = nn.Sequential(
            # TODO: Ajouter couches Dense + ReLU + Dropout
        )
    
    def forward(self, fundus_img, oct_img):
        """
        Forward pass
        
        Args:
            fundus_img: Images Fundus [batch_size, 3, 224, 224]
            oct_img: Images OCT [batch_size, 3, 224, 224]
        
        Returns:
            Prédictions [batch_size, num_classes]
        """
        # TODO: Extraire les features de chaque modalité
        # TODO: Concaténer les features
        # TODO: Passer par les couches de fusion
        pass


if __name__ == "__main__":
    print("Modèle de Fusion")
    model = FusionModel()
    print("Modèle créé avec succès")
