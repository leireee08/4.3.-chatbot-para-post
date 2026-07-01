from pydantic import BaseModel, Field

class LinkedinPost(BaseModel, extra="forbid"):
    title: str = Field(
        ..., 
        description="Un título llamativo y profesional para el post de LinkedIn."
    )
    content: str = Field(
        ..., 
        description="El cuerpo principal del post, optimizado para enganchar al lector, usando saltos de línea adecuados y un tono profesional."
    )
    hashtags: list[str] = Field(
        ..., 
        description="Una lista de 3 a 5 hashtags relevantes sin el símbolo '#' (solo el texto)."
    )
    category: str = Field(
        ..., 
        description="La categoría temática del post (ej. Tecnología, Liderazgo, Marketing, Productividad)."
    )