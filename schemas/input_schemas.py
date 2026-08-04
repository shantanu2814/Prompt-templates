from pydantic import BaseModel, Field

class SummarizeSchema(BaseModel):
    document_text: str = Field(..., min_length=10)
    max_words: int = Field(default=100, ge=10)
    bullet_points: bool = True
