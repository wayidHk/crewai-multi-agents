# 🤖 CrewAI Multi-Agent Orchestrator

Un système d'orchestration multi-agents utilisant **CrewAI** pour faire collaborer trois modèles d'IA de pointe sur des problèmes complexes.

## 🎯 Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         WORKFLOW SÉQUENTIEL                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│   ┌──────────────────┐                                                  │
│   │   📥 SUJET       │                                                  │
│   │   (Input)        │                                                  │
│   └────────┬─────────┘                                                  │
│            │                                                            │
│            ▼                                                            │
│   ┌──────────────────┐     ┌────────────────────────────────────────┐   │
│   │  🏗️ DEEPSEEK     │     │ Rôle: L'Architecte Logique             │   │
│   │  (Agent 1)       │────▶│ • Analyse technique                    │   │
│   │                  │     │ • Décomposition du problème            │   │
│   └────────┬─────────┘     │ • Solution brute et optimisée          │   │
│            │               └────────────────────────────────────────┘   │
│            ▼                                                            │
│   ┌──────────────────┐     ┌────────────────────────────────────────┐   │
│   │  🔍 CLAUDE       │     │ Rôle: Le Critique & Optimisateur       │   │
│   │  (Agent 2)       │────▶│ • Revue de sécurité                    │   │
│   │                  │     │ • Amélioration de la structure         │   │
│   └────────┬─────────┘     │ • Conformité aux bonnes pratiques      │   │
│            │               └────────────────────────────────────────┘   │
│            ▼                                                            │
│   ┌──────────────────┐     ┌────────────────────────────────────────┐   │
│   │  📚 GEMINI       │     │ Rôle: L'Intégrateur & Documentaliste   │   │
│   │  (Agent 3)       │────▶│ • Vérification de compatibilité        │   │
│   │                  │     │ • Documentation utilisateur            │   │
│   └────────┬─────────┘     │ • Formatage final                      │   │
│            │               └────────────────────────────────────────┘   │
│            ▼                                                            │
│   ┌──────────────────┐                                                  │
│   │   📤 RÉSULTAT    │                                                  │
│   │   (Output)       │                                                  │
│   └──────────────────┘                                                  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

## 🚀 Installation

### 1. Cloner/Créer le projet

```bash
cd crewai-multi-agents
```

### 2. Créer un environnement virtuel

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configurer les clés API

```bash
# Copier le fichier d'exemple
cp .env.example .env

# Éditer le fichier .env avec vos clés API
```

Vous aurez besoin des clés API suivantes :
- **DeepSeek**: [https://platform.deepseek.com/](https://platform.deepseek.com/)
- **Anthropic (Claude)**: [https://console.anthropic.com/](https://console.anthropic.com/)
- **Google (Gemini)**: [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)

## 📖 Utilisation

### Exécution basique

```bash
python main.py
```

### Modifier le sujet

Éditez la variable `SUJET` dans `main.py` :

```python
SUJET = """
Votre problème ou projet ici...
"""
```

### Utilisation programmatique

```python
from main import run_crew

result = run_crew("""
Créer un script Python qui analyse les logs d'un serveur web
et génère un rapport des erreurs les plus fréquentes.
""")

print(result)
```

## 📁 Structure du Projet

```
crewai-multi-agents/
├── main.py              # Script principal avec la configuration CrewAI
├── requirements.txt     # Dépendances Python
├── .env.example         # Template pour les clés API
├── .env                 # Vos clés API (à créer)
└── README.md            # Cette documentation
```

## 🔧 Configuration Avancée

### Personnaliser les modèles

Vous pouvez modifier les modèles utilisés dans les fonctions `get_*_llm()` :

```python
def get_deepseek_llm():
    return ChatOpenAI(
        model="deepseek-chat",  # ou "deepseek-coder" pour du code
        temperature=0.7,        # Ajuster la créativité
    )
```

### Ajouter un nouvel agent

```python
new_agent = Agent(
    role="Votre Rôle",
    goal="Votre objectif",
    backstory="Votre contexte...",
    llm=your_llm,
    verbose=True,
)
```

### Modifier le processus

```python
crew = Crew(
    agents=[...],
    tasks=[...],
    process=Process.hierarchical,  # Au lieu de sequential
    manager_llm=your_manager_llm,  # Requis pour hierarchical
)
```

## 🎨 Exemples de Sujets

### Développement Web
```python
SUJET = """
Créer une API REST avec FastAPI pour un système de blog avec:
- Authentification JWT
- CRUD pour les articles
- Système de commentaires
- Pagination et recherche
"""
```

### Data Science
```python
SUJET = """
Créer un pipeline de machine learning pour prédire le churn client:
- Prétraitement des données
- Feature engineering
- Entraînement de modèle
- Évaluation et métriques
"""
```

### DevOps
```python
SUJET = """
Créer un Dockerfile multi-stage optimisé pour une application Python 
avec configuration CI/CD pour GitHub Actions.
"""
```

## ⚠️ Dépannage

### Erreur de clé API
```
❌ Erreur: Les clés API suivantes sont manquantes
```
→ Vérifiez que votre fichier `.env` existe et contient les bonnes clés.

### Timeout ou erreur de connexion
→ Vérifiez votre connexion internet et les quotas de vos API.

### Erreur de mémoire
→ Réduisez la taille du sujet ou traitez par morceaux.

## 📄 Licence

Ce projet est sous licence MIT.

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à ouvrir une issue ou une pull request.
