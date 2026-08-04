import logging
from typing import Any, Literal
from pydantic import BaseModel

from config.settings import settings

logger = logging.getLogger(__name__)

# Lazy imports / client initialization
try:
    from openai import OpenAI
    _openai_client = OpenAI(api_key=settings.OPENAI_API_KEY) if settings.OPENAI_API_KEY else None
except ImportError:
    _openai_client = None

try:
    from google import genai
    from google.genai import types
    _gemini_client = genai.Client(api_key=settings.GEMINI_API_KEY) if settings.GEMINI_API_KEY else None
except ImportError:
    _gemini_client = None


class LLMClient:
    """
    Unified client for generating text and structured JSON outputs 
    across OpenAI and Google Gemini providers.
    """

    def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        provider: Literal["openai", "gemini"] | None = None,
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
        response_schema: Type[BaseModel] | None = None,
    ) -> str | BaseModel:
        """
        Executes a rendered prompt against the chosen LLM provider.

        Args:
            prompt: The user prompt string (rendered template).
            system_prompt: Optional system prompt or instructions.
            provider: 'openai' or 'gemini' (defaults to settings.DEFAULT_MODEL_PROVIDER).
            model: Model identifier string (defaults to settings.DEFAULT_MODEL_NAME).
            temperature: Sampling temperature (defaults to settings.DEFAULT_TEMPERATURE).
            max_tokens: Max completion tokens (defaults to settings.DEFAULT_MAX_TOKENS).
            response_schema: Optional Pydantic model for structured outputs.

        Returns:
            String response if response_schema is None, or parsed Pydantic instance if provided.
        """
        active_provider = provider or settings.DEFAULT_MODEL_PROVIDER
        active_model = model or settings.DEFAULT_MODEL_NAME
        active_temp = temperature if temperature is not None else settings.DEFAULT_TEMPERATURE
        active_max_tokens = max_tokens or settings.DEFAULT_MAX_TOKENS

        if active_provider == "openai":
            return self._call_openai(
                prompt=prompt,
                system_prompt=system_prompt,
                model=active_model,
                temperature=active_temp,
                max_tokens=active_max_tokens,
                response_schema=response_schema,
            )
        elif active_provider == "gemini":
            return self._call_gemini(
                prompt=prompt,
                system_prompt=system_prompt,
                model=active_model,
                temperature=active_temp,
                max_tokens=active_max_tokens,
                response_schema=response_schema,
            )
        else:
            raise ValueError(f"Unsupported LLM provider: {active_provider}")

    def _call_openai(
        self,
        prompt: str,
        system_prompt: str | None,
        model: str,
        temperature: float,
        max_tokens: int,
        response_schema: Type[BaseModel] | None,
    ) -> str | BaseModel:
        if not _openai_client:
            raise RuntimeError("OpenAI client is not initialized. Ensure 'openai' is installed and OPENAI_API_KEY is set.")

        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        logger.info(f"Sending request to OpenAI model '{model}'...")

        if response_schema:
            response = _openai_client.beta.chat.completions.parse(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
                response_format=response_schema,
            )
            return response.choices[0].message.parsed
        else:
            response = _openai_client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return response.choices[0].message.content or ""

    def _call_gemini(
        self,
        prompt: str,
        system_prompt: str | None,
        model: str,
        temperature: float,
        max_tokens: int,
        response_schema: Type[BaseModel] | None,
    ) -> str | BaseModel:
        if not _gemini_client:
            raise RuntimeError("Gemini client is not initialized. Ensure 'google-genai' is installed and GEMINI_API_KEY is set.")

        logger.info(f"Sending request to Gemini model '{model}'...")

        config_kwargs: dict[str, Any] = {
            "temperature": temperature,
            "max_output_tokens": max_tokens,
        }

        if system_prompt:
            config_kwargs["system_instruction"] = system_prompt

        if response_schema:
            config_kwargs["response_mime_type"] = "application/json"
            config_kwargs["response_schema"] = response_schema

        config = types.GenerateContentConfig(**config_kwargs)

        response = _gemini_client.models.generate_content(
            model=model,
            contents=prompt,
            config=config,
        )

        if response_schema and response.parsed:
            return response.parsed
        return response.text or ""


# Singleton instance
llm_client = LLMClient()
