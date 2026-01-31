"""
Point d'entrée principal du système de détection du glaucome
"""

import argparse
import sys


def main():
    """Fonction principale"""
    
    parser = argparse.ArgumentParser(
        description='Système de Détection du Glaucome'
    )
    
    parser.add_argument(
        '--mode',
        type=str,
        choices=['train', 'test', 'predict'],
        default='train',
        help='Mode d\'exécution: train, test, ou predict'
    )
    
    parser.add_argument(
        '--model',
        type=str,
        choices=['fundus', 'oct', 'fusion'],
        default='fusion',
        help='Type de modèle: fundus, oct, ou fusion'
    )
    
    parser.add_argument(
        '--fundus',
        type=str,
        help='Chemin vers l\'image Fundus pour la prédiction'
    )
    
    parser.add_argument(
        '--oct',
        type=str,
        help='Chemin vers l\'image OCT pour la prédiction'
    )
    
    args = parser.parse_args()
    
    print("="*70)
    print("SYSTÈME DE DÉTECTION DU GLAUCOME")
    print("="*70)
    print(f"\nMode: {args.mode}")
    print(f"Modèle: {args.model}")
    
    if args.mode == 'train':
        print("\n🚧 Module d'entraînement en cours de développement...")
        print("   Les scripts de training seront ajoutés prochainement.")
        
    elif args.mode == 'test':
        print("\n🚧 Module de test en cours de développement...")
        print("   Les scripts d'évaluation seront ajoutés prochainement.")
        
    elif args.mode == 'predict':
        if not args.fundus or not args.oct:
            print("\n❌ Erreur: Les chemins --fundus et --oct sont requis pour la prédiction")
            sys.exit(1)
        
        print("\n🚧 Module de prédiction en cours de développement...")
        print(f"   Image Fundus: {args.fundus}")
        print(f"   Image OCT: {args.oct}")
    
    print("\n" + "="*70)


if __name__ == "__main__":
    main()
