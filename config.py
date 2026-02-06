# Configuration file for Email Assistant

class Config:
    """Base configuration"""
    
    # Flask settings
    SECRET_KEY = 'your-secret-key-change-in-production'
    DEBUG = True
    HOST = '0.0.0.0'
    PORT = 5000
    
    # Ollama settings
    OLLAMA_URL = 'http://localhost:11434/api/generate'
    MODEL_NAME = 'llama2'
    
    # AI parameters
    TEMPERATURE = 0.7  # Controls randomness (0.0 - 1.0)
    MAX_TOKENS = 1000  # Maximum response length
    TOP_P = 0.9        # Nucleus sampling parameter
    
    # Timeout settings (in seconds)
    REQUEST_TIMEOUT = 60


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    SECRET_KEY = 'generate-a-strong-random-key-here'


# Default configuration
config = DevelopmentConfig