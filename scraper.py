import re
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

def obtener_datos_finviz():
    print("🤖 Robot: Abriendo Chrome invisible y entrando a Finviz...")
    
    opciones = Options()
    opciones.add_argument('--headless') 
    opciones.add_argument('--disable-gpu')
    opciones.add_argument('--no-sandbox')
    opciones.add_argument('window-size=1920,1080')
    opciones.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opciones)
    datos = {}
    
    try:
        # 1. FUTUROS
        driver.get("https://finviz.com/futures")
        time.sleep(8) 
        
        # EL TRUCO MAESTRO: Extraemos TODO el texto visible de la pantalla
        texto_pantalla = driver.find_element(By.TAG_NAME, "body").text
        
        # Definimos qué buscar y cómo encontrarlo (Nombre exacto y el número que le sigue)
        activos = {
            "S&P 500": r"S&P 500.*?([\d,]+\.\d{2})",
            "NASDAQ 100": r"NASDAQ 100.*?([\d,]+\.\d{2})",
            "DOW JONES (DJIA)": r"DJIA.*?([\d,]+\.\d{2})",
            "GOLD (Oro)": r"GOLD.*?([\d,]+\.\d{2})",
            "SILVER (Plata)": r"SILVER.*?([\d,]+\.\d{2})"
        }
        
        for nombre, patron in activos.items():
            # Busca el nombre y captura el primer número decimal que aparezca después
            match = re.search(patron, texto_pantalla, re.DOTALL)
            if match:
                precio = match.group(1)
                datos[nombre] = f"Precio: {precio}"
            else:
                datos[nombre] = "No encontrado"
        
        # 2. CALENDARIO ECONÓMICO
        driver.get("https://finviz.com/calendar/economic")
        time.sleep(5) 
        
        eventos = []
        tablas_cal = driver.find_elements(By.TAG_NAME, "table")
        if tablas_cal:
            for tabla in tablas_cal:
                filas_cal = tabla.find_elements(By.TAG_NAME, "tr")
                for fila in filas_cal:
                    celdas = fila.find_elements(By.TAG_NAME, "td")
                    if len(celdas) > 4:
                        hora = celdas[0].text.strip()
                        evento = celdas[1].text.strip()
                        actual = celdas[4].text.strip()
                        if len(evento) > 3: 
                            eventos.append(f"{hora} - {evento}: {actual}")
                            
        datos["Calendario Económico"] = eventos[:5] 
        
    except Exception as e:
        print(f"El robot tuvo un problema: {e}")
    finally:
        driver.quit() 

    return datos

if __name__ == "__main__":
    resultados = obtener_datos_finviz()
    print("\n=== DATOS EN TIEMPO REAL DESDE FINVIZ ===")
    for k, v in resultados.items():
        print(f"\n{k}:")
        if isinstance(v, list):
            for item in v: print(f"  - {item}")
        else:
            print(f"  - {v}")