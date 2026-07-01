from core.api_client import OpenAIClient
from pydantic import ValidationError
import openai

class LinkedInChatbot:
    def __init__(self):
        self.client = OpenAIClient()

    def process_request(self, idea: str):
        try:
            print("\n[Pensando] Generando y validando tu post ideal...")
            message = self.client.generate_linkedin_post(idea)

            # 1. Gestionar rechazos (Refusals) de la API (filtros de contenido/seguridad)
            if getattr(message, "refusal", None):
                print(f"\n[Error de Contenido] La API rechazó la solicitud por políticas de seguridad: {message.refusal}")
                return None

            # 2. Extraer el objeto ya validado por Pydantic
            parsed_post = message.parsed
            return parsed_post

        except ValidationError as ve:
            print(f"\n[Error de Validación] El resultado de la API no cumple con el esquema: {ve}")
        except openai.LengthFinishReasonError:
            print("\n[Error de Límite] Se ha excedido el límite de tokens permitido para la respuesta.")
        except openai.RateLimitError:
            print("\n[Error de API] Has superado el límite de peticiones (Rate Limit). Inténtalo más tarde.")
        except openai.APIConnectionError:
            print("\n[Error de Conexión] No se pudo conectar con los servidores de OpenAI. Revisa tu red.")
        except openai.APIStatusError as e:
            print(f"\n[Error de API] Error de estado HTTP recibido de OpenAI ({e.status_code}): {e.message}")
        except Exception as e:
            print(f"\n[Error Inesperado] Ocurrió un fallo imprevisto: {e}")
        
        return None