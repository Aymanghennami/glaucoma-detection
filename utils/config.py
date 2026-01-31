"""
Configuration du projet
"""

import os


class Config:
    """Configuration globale du projet"""
    
    # Chemins
    ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_DIR = os.path.join(ROOT_DIR, 'data')
    RESULTS_DIR = os.path.join(ROOT_DIR, 'results')
    
    # Paramètres d'images
    IMG_SIZE = 224
    
    # Paramètres d'entraînement
    BATCH_SIZE = 16
    EPOCHS = 50
    LEARNING_RATE = 0.0001
    
    # Split des données
    TRAIN_SPLIT = 0.7
    VAL_SPLIT = 0.1
    TEST_SPLIT = 0.2
    
    # Device
    DEVICE = 'cuda'  # ou 'cpu'
    
    # Nombre de workers pour le DataLoader
    NUM_WORKERS = 2


if __name__ == "__main__":
    config = Config()
    print("Configuration du projet:")
    print(f"  Root directory: {config.ROOT_DIR}")
    print(f"  Image size: {config.IMG_SIZE}")
    print(f"  Batch size: {config.BATCH_SIZE}")
    print(f"  Epochs: {config.EPOCHS}")
