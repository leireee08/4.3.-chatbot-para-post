import os
from core.chatbot import LinkedInChatbot

def display_post(post):
    print("\n" + "="*50)
    print(f"CATEGORÍA: {post.category.upper()}")
    print("="*50)
    print(f" TÍTULO: {post.title}\n")
    print(f" CONTENIDO:\n{post.content}\n")
    
    # Formatear la lista de hashtags con el símbolo '#'
    formatted_hashtags = " ".join([f"#{tag.strip()}" for tag in post.hashtags])
    print(f"HASHTAGS: {formatted_hashtags}")
    print("="*50 + "\n")

def main():
    print("Bienvenido al Generador Avanzado de Posts para LinkedIn 🚀")
    print("Escribe 'salir' en cualquier momento para terminar.\n")
    
    try:
        chatbot = LinkedInChatbot()
    except Exception as e:
        print(f"Error de inicialización: {e}")
        return

    while True:
        user_input = input("💡 Introduce la idea o tema para tu post: ").strip()
        
        if not user_input:
            print("Por favor, introduce una idea válida.")
            continue
            
        if user_input.lower() == 'salir':
            print("\n¡Gracias por usar el generador! Hasta la próxima. 👋")
            break
            
        post_generado = chatbot.process_request(user_input)
        
        if post_generado:
            display_post(post_generado)

if __name__ == "__main__":
    main()