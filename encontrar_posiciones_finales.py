import pdfplumber

pdf_file = "pdf digital.pdf"

print("=" * 80)
print("UBICACIÓN PRECISA DE CAMPOS CON LÍNEAS DE ENTRADA")
print("=" * 80)

with pdfplumber.open(pdf_file) as pdf:
    page = pdf.pages[0]
    chars = page.chars
    rects = page.rects
    
    # Analizar rectángulos horizontales (líneas de entrada)
    lineas_horizontales = [r for r in rects if abs(r['y1'] - r['y0']) < 2 and (r['x1'] - r['x0']) > 50]
    lineas_horizontales.sort(key=lambda x: x['y0'], reverse=True)  # De arriba hacia abajo
    
    print("\n📏 LÍNEAS HORIZONTALES DETECTADAS (posibles campos de entrada):")
    print("-" * 80)
    for i, linea in enumerate(lineas_horizontales, 1):
        print(f"Línea {i:2d}: Y={linea['y0']:6.1f} X=[{linea['x0']:6.1f}, {linea['x1']:6.1f}] Ancho={linea['x1']-linea['x0']:5.1f}")
    
    # Buscar campos específicos
    texto_completo = ''.join(c['text'] for c in chars)
    
    resultados = {}
    
    # 1. "Me adeuda la suma de" - buscar línea cerca de Y=483
    print("\n" + "=" * 80)
    print("1️⃣ CAMPO: 'Me adeuda la suma de'")
    print("-" * 80)
    
    idx = texto_completo.find("Me adeuda la suma de")
    if idx >= 0:
        # Encontrar posición Y del texto
        texto_actual = ""
        for i, char in enumerate(chars):
            texto_actual += char['text']
            if "Me adeuda la suma de" in texto_actual:
                pos_in_texto = texto_actual.find("Me adeuda la suma de")
                inicio_campo = i - len("Me adeuda la suma de") + 1 + pos_in_texto
                campo_chars = chars[inicio_campo:inicio_campo + len("Me adeuda la suma de")]
                y_texto = sum(c['top'] for c in campo_chars) / len(campo_chars)
                x_fin_texto = max(c['x1'] for c in campo_chars)
                
                print(f"   Texto encontrado en Y={y_texto:.2f}, fin en X={x_fin_texto:.2f}")
                
                # Buscar línea más cercana a esta Y
                linea_cerca = min(lineas_horizontales, key=lambda l: abs(l['y0'] - y_texto))
                print(f"   Línea más cercana: Y={linea_cerca['y0']:.2f} (diferencia: {abs(linea_cerca['y0'] - y_texto):.2f})")
                print(f"   Línea: X=[{linea_cerca['x0']:.2f}, {linea_cerca['x1']:.2f}]")
                
                resultados['me_adeuda'] = {
                    'x': linea_cerca['x0'] + 3,
                    'y': linea_cerca['y0'] - 5,  # Un poco arriba de la línea
                    'ancho': linea_cerca['x1'] - linea_cerca['x0'] - 6
                }
                print(f"   ✅ Posición para valor: X={resultados['me_adeuda']['x']:.2f}, Y={resultados['me_adeuda']['y']:.2f}")
    
    # 2. "Valor en Letras:"
    print("\n" + "=" * 80)
    print("2️⃣ CAMPO: 'Valor en Letras:'")
    print("-" * 80)
    
    idx = texto_completo.find("Valor en Letras")
    if idx >= 0:
        texto_actual = ""
        for i, char in enumerate(chars):
            texto_actual += char['text']
            if "Valor en Letras" in texto_actual:
                pos_in_texto = texto_actual.find("Valor en Letras")
                inicio_campo = i - len("Valor en Letras") + 1 + pos_in_texto
                campo_chars = chars[inicio_campo:inicio_campo + len("Valor en Letras")]
                y_texto = sum(c['top'] for c in campo_chars) / len(campo_chars)
                x_fin_texto = max(c['x1'] for c in campo_chars)
                
                print(f"   Texto encontrado en Y={y_texto:.2f}, fin en X={x_fin_texto:.2f}")
                
                # Buscar línea más cercana
                linea_cerca = min(lineas_horizontales, key=lambda l: abs(l['y0'] - y_texto))
                print(f"   Línea más cercana: Y={linea_cerca['y0']:.2f} (diferencia: {abs(linea_cerca['y0'] - y_texto):.2f})")
                print(f"   Línea: X=[{linea_cerca['x0']:.2f}, {linea_cerca['x1']:.2f}]")
                
                resultados['valor_letras'] = {
                    'x': linea_cerca['x0'] + 3,
                    'y': linea_cerca['y0'] - 5,
                    'ancho': linea_cerca['x1'] - linea_cerca['x0'] - 6
                }
                print(f"   ✅ Posición para valor: X={resultados['valor_letras']['x']:.2f}, Y={resultados['valor_letras']['y']:.2f}")
    
    # 3. "VALOR A PAGAR" - este está más abajo
    print("\n" + "=" * 80)
    print("3️⃣ CAMPO: 'VALOR A PAGAR'")
    print("-" * 80)
    
    idx = texto_completo.find("VALOR A PAGAR")
    if idx >= 0:
        texto_actual = ""
        for i, char in enumerate(chars):
            texto_actual += char['text']
            if "VALOR A PAGAR" in texto_actual:
                pos_in_texto = texto_actual.find("VALOR A PAGAR")
                inicio_campo = i - len("VALOR A PAGAR") + 1 + pos_in_texto
                campo_chars = chars[inicio_campo:inicio_campo + len("VALOR A PAGAR")]
                y_texto = sum(c['top'] for c in campo_chars) / len(campo_chars)
                x_fin_texto = max(c['x1'] for c in campo_chars)
                
                print(f"   Texto encontrado en Y={y_texto:.2f}, fin en X={x_fin_texto:.2f}")
                
                # Buscar línea cerca (puede estar un poco más abajo)
                linea_cerca = min(lineas_horizontales, key=lambda l: abs(l['y0'] - y_texto))
                print(f"   Línea más cercana: Y={linea_cerca['y0']:.2f} (diferencia: {abs(linea_cerca['y0'] - y_texto):.2f})")
                
                # Si la diferencia es muy grande, buscar líneas cerca del texto "VALOR $ 0"
                if abs(linea_cerca['y0'] - y_texto) > 30:
                    # Buscar "VALOR $ 0" que está cerca
                    if "VALOR $ 0" in texto_completo:
                        texto_actual2 = ""
                        for j, char2 in enumerate(chars):
                            texto_actual2 += char2['text']
                            if "VALOR $ 0" in texto_actual2:
                                pos_in_texto2 = texto_actual2.find("VALOR $ 0")
                                inicio_campo2 = j - len("VALOR $ 0") + 1 + pos_in_texto2
                                campo_chars2 = chars[inicio_campo2:inicio_campo2 + len("VALOR $ 0")]
                                y_valor = sum(c['top'] for c in campo_chars2) / len(campo_chars2)
                                
                                print(f"   'VALOR $ 0' encontrado en Y={y_valor:.2f}")
                                # Buscar línea cerca de este Y
                                linea_cerca = min(lineas_horizontales, key=lambda l: abs(l['y0'] - y_valor))
                                print(f"   Línea cerca de 'VALOR $ 0': Y={linea_cerca['y0']:.2f}")
                
                print(f"   Línea seleccionada: X=[{linea_cerca['x0']:.2f}, {linea_cerca['x1']:.2f}]")
                
                # Para VALOR A PAGAR, el valor puede ir después del texto o en una línea específica
                # Buscar si hay texto después de "VALOR A PAGAR"
                chars_despues = [c for c in chars if c['x0'] > x_fin_texto + 5 and abs(c['top'] - y_texto) < 25]
                if chars_despues:
                    x_inicio_valor = x_fin_texto + 10
                    x_fin_valor = min(c['x0'] for c in chars_despues)
                    resultados['valor_pagar'] = {
                        'x': x_inicio_valor,
                        'y': y_texto - 5,
                        'ancho': x_fin_valor - x_inicio_valor
                    }
                    print(f"   ✅ Posición para valor (después del texto): X={resultados['valor_pagar']['x']:.2f}, Y={resultados['valor_pagar']['y']:.2f}")
                else:
                    # Usar la línea encontrada
                    resultados['valor_pagar'] = {
                        'x': linea_cerca['x0'] + 3,
                        'y': linea_cerca['y0'] - 5,
                        'ancho': linea_cerca['x1'] - linea_cerca['x0'] - 6
                    }
                    print(f"   ✅ Posición para valor (en línea): X={resultados['valor_pagar']['x']:.2f}, Y={resultados['valor_pagar']['y']:.2f}")
    
    # Resumen final
    print("\n" + "=" * 80)
    print("✅ COORDENADAS FINALES CONFIRMADAS")
    print("=" * 80)
    
    for nombre, coords in resultados.items():
        print(f"\n{nombre.upper().replace('_', ' ')}:")
        print(f"   X: {coords['x']:.2f} puntos")
        print(f"   Y: {coords['y']:.2f} puntos")
        print(f"   Ancho disponible: {coords['ancho']:.2f} puntos")
        print(f"   (Nota: En PDF, Y=0 está en la parte inferior)")
    
    # Nota importante sobre coordenadas Y
    print("\n" + "=" * 80)
    print("⚠️  IMPORTANTE: Sistema de coordenadas")
    print("=" * 80)
    print("En ReportLab, Y=0 está en la parte INFERIOR de la página.")
    print("Para usar estas coordenadas, necesitas convertir:")
    print("   Y_reporte = altura_pagina - Y_pdf")
    print("   Altura A4 = 841.92 puntos")
    print()
    
    print("COORDENADAS CONVERTIDAS PARA REPORTLAB:")
    altura = 841.92
    for nombre, coords in resultados.items():
        y_convertido = altura - coords['y']
        print(f"{nombre}: X={coords['x']:.2f}, Y={y_convertido:.2f}")

