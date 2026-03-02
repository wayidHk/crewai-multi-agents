"""
CrewAI Multi-Agent Orchestrator avec Ollama
============================================
Un systeme multi-agents utilisant CrewAI avec des modeles locaux Ollama:
- llama3.2 (L'Architecte Logique)
- llama3.2 (Le Critique & Optimisateur)  
- llama3.2 (L'Integrateur & Documentaliste)

GRATUIT - Fonctionne entierement en local!
"""

import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM

# Charger les variables d'environnement
load_dotenv()


# ============================================================================
# CONFIGURATION DES MODELES LLM (OLLAMA - LOCAL)
# ============================================================================

def get_architect_llm():
    """Configure llama3.2 pour l'Architecte - temperature elevee pour creativite."""
    return LLM(
        model="ollama/llama3.2",
        base_url="http://localhost:11434",
        temperature=0.8,
    )


def get_critic_llm():
    """Configure llama3.2 pour le Critique - temperature moyenne."""
    return LLM(
        model="ollama/llama3.2",
        base_url="http://localhost:11434",
        temperature=0.5,
    )


def get_integrator_llm():
    """Configure llama3.2 pour l'Integrateur - temperature basse pour precision."""
    return LLM(
        model="ollama/llama3.2",
        base_url="http://localhost:11434",
        temperature=0.3,
    )


# ============================================================================
# DEFINITION DES AGENTS
# ============================================================================

def create_agents():
    """Cree et retourne les trois agents specialises."""
    
    # Agent 1: L'Architecte Logique
    architect_agent = Agent(
        role="L'Architecte Logique",
        goal="Analyser le probleme technique, decomposer les etapes et fournir une solution brute, efficace et optimisee",
        backstory="""Tu es un expert en architecture logicielle et en algorithmique. 
        Tu excelles dans la decomposition de problemes complexes en etapes simples et logiques.
        Tu produis du code propre, efficace et bien structure. Tu privilegies toujours 
        la performance et l'optimisation dans tes solutions.""",
        llm=get_architect_llm(),
        verbose=True,
        allow_delegation=False,
    )
    
    # Agent 2: Le Critique & Optimisateur
    critic_agent = Agent(
        role="Le Critique & Optimisateur",
        goal="Identifier les failles de securite, ameliorer la structure et s'assurer que les consignes sont respectees",
        backstory="""Tu es un expert en revue de code et en securite informatique.
        Tu as un oeil aiguise pour detecter les vulnerabilites, les anti-patterns et 
        les ameliorations possibles. Tu veilles a ce que le code soit maintenable,
        securise et conforme aux meilleures pratiques de l'industrie.""",
        llm=get_critic_llm(),
        verbose=True,
        allow_delegation=False,
    )
    
    # Agent 3: L'Integrateur & Documentaliste
    integrator_agent = Agent(
        role="L'Integrateur & Documentaliste",
        goal="Finaliser le projet, verifier la compatibilite et ajouter une documentation claire",
        backstory="""Tu es un expert en integration et en documentation technique.
        Tu t'assures que les solutions sont compatibles avec les outils modernes,
        bien documentees et faciles a utiliser. Tu produis des documentations 
        claires et accessibles pour tous les niveaux d'utilisateurs.""",
        llm=get_integrator_llm(),
        verbose=True,
        allow_delegation=False,
    )
    
    return architect_agent, critic_agent, integrator_agent


# ============================================================================
# DEFINITION DES TACHES
# ============================================================================

def create_tasks(subject: str, architect: Agent, critic: Agent, integrator: Agent):
    """Cree les taches pour le workflow sequentiel."""
    
    # Tache 1: Analyse et resolution technique
    task_analysis = Task(
        description=f"""
        Analyse le probleme suivant et fournis une solution technique complete:
        
        **SUJET:** {subject}
        
        **Instructions:**
        1. Decompose le probleme en sous-problemes logiques
        2. Identifie les technologies et approches appropriees
        3. Fournis une implementation complete avec du code fonctionnel
        4. Explique brievement chaque partie de ta solution
        5. Assure-toi que la solution est optimisee en termes de performance
        
        Fournis le code complet et fonctionnel avec des commentaires explicatifs.
        """,
        expected_output="""
        Une solution technique complete comprenant:
        - L'analyse du probleme
        - Le code source complet et commente
        - Les explications des choix techniques
        """,
        agent=architect,
    )
    
    # Tache 2: Revue et optimisation
    task_review = Task(
        description="""
        Examine la solution technique fournie par l'Architecte Logique et effectue une revue approfondie.
        
        **Instructions:**
        1. Analyse le code pour identifier les failles de securite potentielles
        2. Verifie la conformite aux bonnes pratiques de programmation
        3. Identifie les anti-patterns et propose des corrections
        4. Ameliore la lisibilite et la maintenabilite du code
        5. Verifie que toutes les consignes originales sont respectees
        6. Propose des optimisations si necessaire
        
        Fournis une version amelioree du code avec tes corrections et explications.
        """,
        expected_output="""
        Un rapport de revue comprenant:
        - Les problemes identifies (securite, structure, etc.)
        - Les corrections appliquees
        - Le code ameliore et optimise
        - Les recommandations supplementaires
        """,
        agent=critic,
        context=[task_analysis],
    )
    
    # Tache 3: Integration et documentation
    task_documentation = Task(
        description="""
        Finalise le projet en integrant les ameliorations et en creant une documentation complete.
        
        **Instructions:**
        1. Integre toutes les corrections et optimisations proposees
        2. Verifie la compatibilite avec les outils et frameworks modernes
        3. Ajoute une gestion d'erreurs robuste si necessaire
        4. Cree une documentation utilisateur claire et complete comprenant:
           - Description du projet
           - Prerequis et installation
           - Guide d'utilisation avec exemples
           - API/Fonctions disponibles
           - FAQ ou troubleshooting si pertinent
        5. Formate le resultat final de maniere professionnelle
        
        Fournis le livrable final pret a l'emploi.
        """,
        expected_output="""
        Le livrable final comprenant:
        - Le code source finalise et pret a la production
        - La documentation utilisateur complete (format Markdown)
        - Les instructions d'installation et de deploiement
        - Des exemples d'utilisation
        """,
        agent=integrator,
        context=[task_review],
    )
    
    return [task_analysis, task_review, task_documentation]


# ============================================================================
# CREATION ET EXECUTION DE LA CREW
# ============================================================================

def create_crew(subject: str) -> Crew:
    """Cree une Crew complete pour traiter un sujet."""
    architect, critic, integrator = create_agents()
    tasks = create_tasks(subject, architect, critic, integrator)
    
    crew = Crew(
        agents=[architect, critic, integrator],
        tasks=tasks,
        process=Process.sequential,
        verbose=True,
    )
    
    return crew


def run_crew(subject: str) -> str:
    """Execute la Crew sur un sujet donne."""
    print("\n" + "=" * 80)
    print("[LAUNCH] LANCEMENT DE LA CREW MULTI-AGENTS (OLLAMA LOCAL)")
    print("=" * 80)
    print(f"\n[SUJET]: {subject}\n")
    print("=" * 80 + "\n")
    
    crew = create_crew(subject)
    result = crew.kickoff()
    
    print("\n" + "=" * 80)
    print("[DONE] TRAITEMENT TERMINE")
    print("=" * 80 + "\n")
    
    return result


# ============================================================================
# POINT D'ENTREE PRINCIPAL
# ============================================================================

if __name__ == "__main__":
    # Exemple de sujet simple pour tester - MODIFIEZ POUR CHANGER LE SUJET
    SUJET = """
    Creer une fonction Python simple qui calcule la suite de Fibonacci.
    La fonction doit:
    - Prendre un nombre n en parametre
    - Retourner les n premiers nombres de la suite de Fibonacci
    - Gerer les cas d'erreur (n negatif, n non entier)
    """
    
    print("[INFO] Ce script utilise Ollama avec le modele llama3.2 en local.")
    print("[INFO] Assurez-vous qu'Ollama est en cours d'execution.\n")
    
    # Executer la crew
    result = run_crew(SUJET)
    
    # Afficher le resultat final
    print("\n" + "=" * 80)
    print("[RESULT] RESULTAT FINAL")
    print("=" * 80)
    print(result)
