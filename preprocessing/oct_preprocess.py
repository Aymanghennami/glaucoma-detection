"""
Prétraitement des images OCT
"""

import cv2
import numpy as np


def preprocess_oct(image_path, img_size=224):
    """
    Prétraitement d'une image OCT
    
    Args:
        image_path: Chemin vers l'image
        img_size: Taille de sortie (default: 224)
    
    Returns:
        Image prétraitée
    """
    # Lecture en niveaux de gris
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError(f"Impossible de lire l'image: {image_path}")
    
    # TODO: Ajouter débruitage
    
    # Resize
    img = cv2.resize(img, (img_size, img_size))
    
    # Conversion en 3 canaux pour compatibilité CNN
    img = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
    
    # TODO: Ajouter normalisation
    
    return img


def denoise_oct(image):
    """
    Applique un débruitage à l'image OCT
    
    Args:
        image: Image OCT en niveaux de gris
    
    Returns:
        Image débruitée
    """
    # TODO: Implémenter débruitage (Non-Local Means)
    pass


if __name__ == "__main__":
    print("Module de prétraitement OCT")
    print("Fonctions disponibles:")
    print("  - preprocess_oct()")
    print("  - denoise_oct()")
