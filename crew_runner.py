"""
CrewAI Runner - Interface en ligne de commande
===============================================
Script utilitaire pour exécuter la Crew avec un sujet personnalisé.
"""

import argparse
import sys
from main import run_crew


def main():
    parser = argparse.ArgumentParser(
        description="Exécute la Crew multi-agents sur un sujet donné",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemples d'utilisation:
  python crew_runner.py "Créer un script de web scraping"
  python crew_runner.py --file sujet.txt
  python crew_runner.py --output resultat.md "Mon sujet"
        """
    )
    
    parser.add_argument(
        "sujet",
        nargs="?",
        help="Le sujet à traiter par la Crew"
    )
    
    parser.add_argument(
        "-f", "--file",
        help="Lire le sujet depuis un fichier"
    )
    
    parser.add_argument(
        "-o", "--output",
        help="Sauvegarder le résultat dans un fichier"
    )
    
    args = parser.parse_args()
    
    # Déterminer le sujet
    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as f:
                sujet = f.read().strip()
        except FileNotFoundError:
            print(f"❌ Erreur: Fichier '{args.file}' non trouvé")
            sys.exit(1)
    elif args.sujet:
        sujet = args.sujet
    else:
        print("❌ Erreur: Veuillez fournir un sujet ou utiliser --file")
        parser.print_help()
        sys.exit(1)
    
    # Exécuter la Crew
    result = run_crew(sujet)
    
    # Sauvegarder ou afficher le résultat
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(str(result))
        print(f"\n💾 Résultat sauvegardé dans: {args.output}")
    else:
        print("\n" + "=" * 80)
        print("📄 RÉSULTAT FINAL")
        print("=" * 80)
        print(result)


if __name__ == "__main__":
    main()
