"""
Modèle CNN pour les images Fundus
"""

import torch
import torch.nn as nn
import torchvision.models as models


class FundusCNN(nn.Module):
    """
    CNN pour extraire les features des images Fundus
    Basé sur ResNet50
    """
    
    def __init__(self, pretrained=True):
        super(FundusCNN, self).__init__()
        
        # TODO: Charger ResNet50
        # TODO: Extraire les features (sans la dernière couche FC)
        
        self.feature_dim = 2048  # Dimension des features pour ResNet50
    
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
    print("Modèle CNN Fundus")
    model = FundusCNN()
    print(f"Feature dimension: {model.feature_dim}")
