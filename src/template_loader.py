import logging
from typing import Any, Type
import jinja2
from pydantic import BaseModel, ValidationError

from config.settings import settings

logger = logging.getLogger(__name__)


class PromptTemplateLoader:
    """
    Manages loading, validating, and rendering Jinja2 prompt templates.
    """

    def __init__(self):
        # Configure Jinja2 environment with optimal defaults for LLM prompts
        self.env = jinja2.Environment(
            loader=jinja2.FileSystemLoader(settings.PROMPT_TEMPLATES_DIR),
            autoescape=False,          # Set to False to keep raw code/text unescaped
            trim_blocks=True,          # Strip leading/trailing whitespaces from template tags
            lstrip_blocks=True,        # Strip tabs/spaces from beginning of line to template block
            undefined=jinja2.StrictUndefined  # Raise an error if a missing variable is rendered
        )

    def render(
        self,
        template_name: str,
        context: dict[str, Any],
        schema: Type[BaseModel] | None = None
    ) -> str:
        """
        Loads and renders a prompt template given a context dictionary.

        Args:
            template_name: Path relative to templates directory (e.g. 'user/summarize.jinja2')
            context: Key-value mapping of variables to inject into the template.
            schema: Optional Pydantic model class to validate context variables before rendering.

        Returns:
            Rendered prompt string.

        Raises:
            ValidationError: If context fails Pydantic schema validation.
            jinja2.TemplateNotFound: If template file does not exist.
            jinja2.UndefinedError: If required context key is missing in template.
        """
        # 1. Validate context input schema if provided
        if schema:
            try:
                validated_data = schema(**context)
                context = validated_data.model_dump()
            except ValidationError as e:
                logger.error(f"Context validation failed for template '{template_name}': {e}")
                raise

        # 2. Fetch template from Jinja environment
        try:
            template = self.env.get_template(template_name)
        except jinja2.TemplateNotFound:
            logger.error(f"Template '{template_name}' not found under {settings.PROMPT_TEMPLATES_DIR}")
            raise

        # 3. Render prompt string
        try:
            rendered_prompt = template.render(**context)
        except jinja2.UndefinedError as e:
            logger.error(f"Missing variable in context while rendering '{template_name}': {e}")
            raise

        # 4. Debug logging if enabled
        if settings.ENABLE_PROMPT_LOGGING:
            logger.debug(f"\n--- [Rendered Prompt: {template_name}] ---\n{rendered_prompt}\n---------------------------")

        return rendered_prompt


# Global singleton instance for easy importing across the codebase
template_loader = PromptTemplateLoader()


def render_prompt(
    template_name: str,
    context: dict[str, Any],
    schema: Type[BaseModel] | None = None
) -> str:
    """
    Convenience wrapper to render prompts using the singleton template loader.
    """
    return template_loader.render(template_name, context, schema)
