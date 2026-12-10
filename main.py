import os
from langchain_openai import ChatOpenAI
from scraper import obtener_datos_finviz

# 1. Tu llave de Google
api_key = "AIzaSyDTVOl_yd_u4kmALbSOpF44XvZ_JENuXi8"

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
Eres un Analista Senior de un fondo de cobertura en Wall Street.
Tienes los siguientes datos reales extraídos de la web hace 2 segundos:
{texto_para_ia}

Haz un informe breve y directo para un trader de opciones sobre DIA (Dow), GLD (Oro), NOW (ServiceNow) y GOOG (Google).
1. Análisis Macro: ¿Cómo están los futuros (S&P, Nasdaq, Oro) y qué dicen del sentimiento del mercado hoy?
2. Riesgo de Calendario: ¿Hay algún dato económico hoy (inflación, empleo, etc.) que pueda generar volatilidad en las opciones?
3. Conclusión: Dame una frase de advertencia o recomendación basándote en estos datos.
"""

respuesta = llm.invoke(prompt)

# 6. Mostrar el informe final
print("\n" + "="*60)
print("📊 INFORME DIARIO DEL AGENTE ANALISTA (DATOS FINVIZ) 📊")
print("="*60)
print(respuesta.content)
print("="*60)