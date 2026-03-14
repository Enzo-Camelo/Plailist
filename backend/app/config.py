from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

song = "GOOD DAY"
artist = "Forrest Frank"
connective = f"de {artist}" if artist != "" else ", identifique o artista"

response = client.models.generate_content(
    model="gemini-2.5-flash-lite", 
    contents=f"""
    Analise a letra da música "{song}" {connective}, diga se ela é aceitável para um cristão ouvir, considerando estes critérios:

    - Reprovar se houver: drogas, prostituição, luxúria explícita, palavrões pesados, referências sexuais explícitas ou partes íntimas explícitas.
    - Se houver palavrão leve, avisar claramente qual é.
    - Se houver referência sexual implícita, avisar claramente que é implícita.
    - Se houver romantização de pecado, desejo carnal excessivo ou conteúdo moralmente questionável, explicar.
    - No final, responder em uma das categorias:
    1. Aceitável
    2. Aceitável com ressalvas
    3. Não recomendada

    Responda de forma objetiva, curta e direta, justificando com no mínimo 1 trecho da música e o tema encontrado. Sem markdown, sem introdução, sem "entendido", sem sugestões finais — apenas a resposta em formato simples, como saída de terminal.
    """
)
print(response.text)