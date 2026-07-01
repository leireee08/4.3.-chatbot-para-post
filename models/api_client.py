import os
from openai import OpenAI
from dotenv import load_dotenv
from models.linkedin_post import LinkedinPost

load_dotenv()

class OpenAIClient:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("La variable de entorno OPENAI_API_KEY no está configurada.")
        self.client = OpenAI(api_key=api_key)
        # Usamos un modelo compatible con Structured Outputs (ej. gpt-4o-2024-08-06 o gpt-4o)
        self.model = "gpt-4o-2024-08-06"

    def generate_linkedin_post(self, user_idea: str) -> LinkedinPost:
        system_prompt = (
            "Eres un experto en marca personal y copywriter profesional para LinkedIn. "
            "Tu objetivo es transformar las ideas del usuario en posts de alto impacto, "
            "estructurados de forma impecable y atractivos para la audiencia profesional."
        )

        # Usamos beta.chat.completions.parse para validar automáticamente contra el modelo Pydantic
        response = self.client.beta.chat.completions.parse(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Genera un post basado en esta idea: {user_idea}"}
            ],
            response_format=LinkedinPost,
        )
        
        return response.choices[0].message