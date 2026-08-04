from src.template_loader import render_prompt
from schemas.input_schemas import SummarizeSchema

context = {
    "document_text": "Prompt engineering requires structured templates, strict context typing, and automated evaluation pipelines.",
    "max_words": 50,
    "bullet_points": True
}

# Renders with runtime context validation
prompt = render_prompt("user/summarize.jinja2", context, schema=SummarizeSchema)
print(prompt)
