import os
from pathlib import Path

class Settings:
    def __init__(self):
        # API Keys
        self.gemini_api_key = os.getenv("GEMINI_API_KEY", "your_gemini_api_key_here")

        # Server settings
        self.host = os.getenv("HOST", "0.0.0.0")
        self.port = int(os.getenv("PORT", "8000"))

        # Model settings
        self.model_path = os.getenv("MODEL_PATH", "../ai-model/models/lstm_sign_model.h5")
        self.sequence_length = int(os.getenv("SEQUENCE_LENGTH", "60"))

        # Logging
        self.log_level = os.getenv("LOG_LEVEL", "INFO")

# Global settings instance
settings = Settings()