import yfinance as yf

def obtener_datos_tecnicos():
    tickers = ["DIA", "GLD", "NOW", "GOOG"]
    resultados = {}

    for t in tickers:
        try:
            activo = yf.Ticker(t)
            # 1. Precio spot
            hist = activo.history(period="1d")
            precio = hist['Close'].iloc[-1] if not hist.empty else "N/A"

            # 2. Datos de opciones (Put/Call ratio y volumen)
            opciones = activo.options
            if opciones:
                # Tomamos el primer vencimiento disponible
                fecha_venc = opciones[0]
                cadena = activo.option_chain(fecha_venc)
                
                volumen_calls = cadena.calls['volume'].sum()
                volumen_puts = cadena.puts['volume'].sum()
                ratio_put_call = volumen_puts / volumen_calls if volumen_calls > 0 else 0
                
                # Volatilidad Implícita promedio (ATM aprox)
                iv_calls = cadena.calls['impliedVolatility'].mean()
                
                resultados[t] = f"Precio: ${precio:.2f} | Put/Call Ratio: {ratio_put_call:.2f} | IV Promedio: {iv_calls*100:.1f}%"
            else:
                resultados[t] = f"Precio: ${precio:.2f} | Sin datos de opciones"
        except Exception as e:
            resultados[t] = f"Error obteniendo datos: {e}"
            
    return resultados
