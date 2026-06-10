import os
from google import genai
from dotenv import load_dotenv

# Carga de variables de entorno desde el archivo .env
load_dotenv()

clave_api = os.getenv("GEMINI_API_KEY")

# Inicializa el cliente usando la variable que acabamos de leer
cliente = genai.Client(api_key=clave_api)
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
