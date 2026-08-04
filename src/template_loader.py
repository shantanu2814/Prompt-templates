# src/template_loader.py
import jinja2
from pathlib import Path

TEMPLATES_DIR = Path(__file__).parent.parent / "templates"

jinja_env = jinja2.Environment(
    loader=jinja2.FileSystemLoader(TEMPLATES_DIR),
    autoescape=False,
    trim_blocks=True,
    lstrip_blocks=True
)

def render_prompt(template_path: str, context: dict) -> str:
    """Loads and populates a Jinja2 template with context data."""
    template = jinja_env.get_template(template_path)
    return template.render(**context)
