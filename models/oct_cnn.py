"""
Modèle CNN pour les images OCT
"""

import torch
import torch.nn as nn
import torchvision.models as models


class OCTCNN(nn.Module):
    """
    CNN pour extraire les features des images OCT
    Basé sur ResNet18
    """
    
    def __init__(self, pretrained=True):
        super(OCTCNN, self).__init__()
        
        # TODO: Charger ResNet18
        # TODO: Extraire les features (sans la dernière couche FC)
        
        self.feature_dim = 512  # Dimension des features pour ResNet18
    
    def forward(self, x):
        """
        Forward pass
        
        Args:
            x: Tensor d'images [batch_size, 3, 224, 224]
        
        Returns:
            Features extraites [batch_size, feature_dim]
        """
        # TODO: Implémenter le forward pass
        pass


if __name__ == "__main__":
    print("Modèle CNN OCT")
    model = OCTCNN()
    print(f"Feature dimension: {model.feature_dim}")
