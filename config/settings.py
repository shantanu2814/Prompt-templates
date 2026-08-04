from pathlib import Path
from typing import Literal
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# Define root project path dynamically
BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    """
    Application settings and environment variable validation.
    Values are automatically loaded from system environment or .env file.
    """

    # ------------------------------------------------------------------
    # LLM Provider API Keys (Optional defaults so app won't crash if unneeded)
    # ------------------------------------------------------------------
    OPENAI_API_KEY: str | None = Field(default=None, description="OpenAI API Key")
    ANTHROPIC_API_KEY: str | None = Field(default=None, description="Anthropic API Key")
    GEMINI_API_KEY: str | None = Field(default=None, description="Google Gemini API Key")

    # ------------------------------------------------------------------
    # Application Environment Settings
    # ------------------------------------------------------------------
    ENV: Literal["development", "staging", "production"] = Field(
        default="development",
        description="Deployment environment"
    )
    LOG_LEVEL: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = Field(
        default="INFO",
        description="Application log level"
    )

    # ------------------------------------------------------------------
    # Default Model Configurations
    # ------------------------------------------------------------------
    DEFAULT_MODEL_PROVIDER: str = Field(
        default="openai",
        description="Default LLM provider to route requests to"
    )
    DEFAULT_MODEL_NAME: str = Field(
        default="gpt-4o",
        description="Default model string ID"
    )
    DEFAULT_TEMPERATURE: float = Field(
        default=0.2,
        ge=0.0,
        le=2.0,
        description="Sampling temperature (0.0 to 2.0)"
    )
    DEFAULT_MAX_TOKENS: int = Field(
        default=1000,
        gt=0,
        description="Max completion tokens allowed"
    )

    # ------------------------------------------------------------------
    # Prompt Template Settings
    # ------------------------------------------------------------------
    PROMPT_TEMPLATES_DIR: Path = Field(
        default=BASE_DIR / "templates",
        description="Directory path where template files live"
    )
    ENABLE_PROMPT_LOGGING: bool = Field(
        default=True,
        description="Whether to log rendered prompt strings for debugging"
    )

    # ------------------------------------------------------------------
    # Pydantic Settings Configuration
    # ------------------------------------------------------------------
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"  # Ignore unmapped extra keys in .env
    )


# Singleton instance to import across the codebase
settings = Settings()
