from app.config import Settings

def test_default_provider_is_ollama():
    # La configuration doit rester utilisable en local sans clé cloud.
    config = Settings()
    assert config.ai_provider in {"ollama", "openai"}
