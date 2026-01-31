"""
Prétraitement des images Fundus
"""

import cv2
import numpy as np


def preprocess_fundus(image_path, img_size=224):
    """
    Prétraitement d'une image Fundus
    
    Args:
        image_path: Chemin vers l'image
        img_size: Taille de sortie (default: 224)
    
    Returns:
        Image prétraitée
    """
    # Lecture de l'image
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Impossible de lire l'image: {image_path}")
    
    # Conversion BGR vers RGB
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Resize
    img = cv2.resize(img, (img_size, img_size))
    
    # TODO: Ajouter CLAHE pour amélioration du contraste
    
    # TODO: Ajouter normalisation
    
    return img


def apply_clahe(image):
    """
    Applique CLAHE (Contrast Limited Adaptive Histogram Equalization)
    
    Args:
        image: Image en RGB
    
    Returns:
        Image avec contraste amélioré
    """
    # TODO: Implémenter CLAHE
    pass


if __name__ == "__main__":
    print("Module de prétraitement Fundus")
    print("Fonctions disponibles:")
    print("  - preprocess_fundus()")
    print("  - apply_clahe()")
