import os
from google import genai
from dotenv import load_dotenv

# Carga de variables de entorno (por si acaso)
load_dotenv()

# Inicializa el cliente de Gemini DIRECTAMENTE con tu clave real
# (Reemplaza lo que está entre comillas con tu clave larga real de Google AI Studio)
cliente = genai.Client(GEMINI_API_KEY)

def ejecutar_consulta():
    print("🚀 Ejecutando consulta a Gemini...")
    
    try:
        respuesta = cliente.models.generate_content(
            model="gemini-3.5-flash",
            contents="Preséntate como experto en ML y responde a esta pregunta: ¿Cuáles son las mejores prácticas para entrenar un modelo?"
        )
        print("\nRespuesta de Gemini:")
        print(respuesta.text)
        
    except Exception as e:
        print("\n❌ Error al ejecutar la consulta:", e)

if __name__ == "__main__":
    ejecutar_consulta()