# SIMBO — African Intelligence Companion

SIMBO est un compagnon IA web dont l'interface et la logique applicative sont pilotées en Python. Cette première base fournit une interface immersive, un buste stylisé CSS et deux adaptateurs IA : OpenAI (cloud) et Ollama (local).

## Prérequis
- Python 3.11+
- Ollama installé avec un modèle téléchargé, ou une clé API OpenAI.

## Installation locale

```bash
git clone https://github.com/Dalab21/simbo.git
cd simbo
python -m venv .venv

# Linux / macOS
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1

pip install -r requirements.txt
cp .env.example .env
```

### Option A — IA locale avec Ollama

```bash
ollama pull llama3.2
ollama serve
```

Dans `.env` :
```env
AI_PROVIDER=ollama
OLLAMA_MODEL=llama3.2
```

### Option B — IA cloud OpenAI

Dans `.env` :
```env
AI_PROVIDER=openai
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-4o-mini
```

Ne jamais committer le fichier `.env` ni exposer une clé API dans le navigateur.

## Démarrer

```bash
python main.py
```

Ouvrir http://localhost:8080. Vérifier l'API de santé sur http://localhost:8080/health.

## Docker

```bash
cp .env.example .env
docker compose up --build
```

Pour un Ollama exécuté sur une autre machine, renseigner `OLLAMA_BASE_URL` dans `.env`.

## Architecture

```text
simbo/
├── app/
│   ├── config.py          # Configuration via variables d'environnement
│   └── llm/
│       └── provider.py    # Adaptateurs OpenAI et Ollama
├── main.py                # Interface NiceGUI + route de santé
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Feuille de route

- [ ] Sessions utilisateur et historique persistant PostgreSQL
- [ ] Streaming token par token et annulation de génération
- [ ] Avatar 3D expressif (modèle GLB sous licence compatible)
- [ ] Mémoire sémantique avec pgvector
- [ ] Orchestration multi-agents LangGraph
- [ ] Authentification, quotas et journalisation
- [ ] Tests automatisés et CI GitHub Actions

## Licence

À définir avant publication. Le projet s'inspire de l'expérience d'interface de Williams ; vérifier les obligations de licence et conserver les attributions applicables si du code ou des assets sont repris.
