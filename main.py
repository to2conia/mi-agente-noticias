import os
from langchain_openai import ChatOpenAI
from scraper import obtener_datos_finviz

# 1. Tu llave de Google
api_key = os.getenv("GEMINI_API_KEY")

print(f"🔑 Comprobando llave: {api_key[:5]}...")

# 2. Conectamos con Google Gemini (Modelo actualizado)
print("🧠 Conectando con la Inteligencia Artificial (Google Gemini)...")
llm = ChatOpenAI(
    model="gemini-2.5-flash", # <--- MODELO ACTUALIZADO
    openai_api_base="https://generativelanguage.googleapis.com/v1beta/openai/",
    openai_api_key=api_key,
    temperature=0
)

# 3. El Robot sale a buscar los datos reales de Finviz
datos_reales = obtener_datos_finviz()

# 4. Preparamos el texto para la IA
texto_para_ia = "DATOS EXTRAÍDOS DE FINVIZ EN TIEMPO REAL:\n"
for categoria, info in datos_reales.items():
    if isinstance(info, list):
        texto_para_ia += f"\n{categoria}:\n" + "\n".join(info)
    else:
        texto_para_ia += f"\n{categoria}: {info}"

print("\n✅ Datos reales obtenidos. Enviando al Analista IA...")

# 5. La IA analiza los datos
prompt = f"""
Eres un Analista Senior de derivados y estratega macro.
Hoy es la fecha actual. Estoy operando en España.

--- DATOS MACRO Y FUTUROS ---
{texto_macro}

--- CALENDARIO ECONÓMICO ---
{texto_calendario}

--- DATOS TÉCNICOS Y DE OPCIONES ---
{texto_tecnico}

--- INSTRUCCIONES METODOLÓGICAS ---
Analiza la información y genera un informe accionable. Presta MÁXIMA ATENCIÓN al calendario. Busca palabras clave de ALTO IMPACTO (las que tú sabes que son cuadro rojo: CPI, Core CPI, FOMC, Fed Interest Rate Decision, Nonfarm Payroll, PPI, Retail Sales, GDP).

1. ALERTA DE ALTO IMPACTO: ¿Hay alguna noticia de "cuadro rojo" en el calendario para el día de hoy? ¿A qué hora de España sale? (Ej: Si dice 8:30 AM, traduce a las 14:30 España). Advierte si está cerca.
2. RIESGO DE IV CRUSH: Si hay una noticia de alto impacto, advierte que NO se deben comprar opciones a pocos minutos de la noticia (por el colapso de la volatilidad), sino operar la reacción.
3. ANÁLISIS DE FUTUROS Y OPCIONES: Analiza cómo están los futuros y los Put/Call ratios de DIA, GLD, NOW y GOOG.
4. CONCLUSIÓN: Da una advertencia clara para operar hoy basándote en la hora exacta de la noticia macro.

Sé directo, técnico y no inventes datos.
"""

respuesta = llm.invoke(prompt)

# 6. Mostrar el informe final
print("\n" + "="*60)
print("📊 INFORME DIARIO DEL AGENTE ANALISTA (DATOS FINVIZ) 📊")
print("="*60)
print(respuesta.content)
print("="*60)
