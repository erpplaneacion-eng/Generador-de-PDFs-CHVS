import pdfplumber

pdf_file = "pdf digital.pdf"

print("=" * 80)
print("ANÁLISIS DETALLADO DE POSICIONES")
print("=" * 80)

with pdfplumber.open(pdf_file) as pdf:
    page = pdf.pages[0]
    chars = page.chars
    rects = page.rects
    
    # Buscar campos específicos y analizar su contexto
    campos_info = {}
    
    # 1. "Me adeuda la suma de"
    print("\n1️⃣ CAMPO: 'Me adeuda la suma de'")
    print("-" * 80)
    
    # Encontrar todos los caracteres de este texto
    texto_completo = ''.join(c['text'] for c in chars)
    idx = texto_completo.find("Me adeuda la suma de")
    
    if idx >= 0:
        # Encontrar los caracteres
        char_idx = 0
        texto_actual = ""
        inicio_campo = None
        
        for i, char in enumerate(chars):
            texto_actual += char['text']
            if "Me adeuda la suma de" in texto_actual and inicio_campo is None:
                # Encontrar el inicio exacto
                pos_in_texto = texto_actual.find("Me adeuda la suma de")
                inicio_campo = i - len("Me adeuda la suma de") + 1 + pos_in_texto
                break
        
        if inicio_campo is not None:
            campo_chars = chars[inicio_campo:inicio_campo + len("Me adeuda la suma de")]
            x_fin_campo = max(c['x1'] for c in campo_chars)
            y_campo = sum(c['top'] for c in campo_chars) / len(campo_chars)
            
            print(f"   Fin del texto del campo: X={x_fin_campo:.2f}, Y={y_campo:.2f}")
            
            # Buscar rectángulos/líneas cerca de esta posición
            rects_cerca = [r for r in rects if abs(r['y0'] - y_campo) < 15 and r['x0'] > x_fin_campo - 50]
            if rects_cerca:
                rect_campo = min(rects_cerca, key=lambda r: abs(r['y0'] - y_campo))
                print(f"   Línea encontrada cerca:")
                print(f"      X inicio: {rect_campo['x0']:.2f}")
                print(f"      X fin: {rect_campo['x1']:.2f}")
                print(f"      Y: {rect_campo['y0']:.2f}")
                print(f"      Ancho: {rect_campo['x1'] - rect_campo['x0']:.2f}")
                
                campos_info['me_adeuda'] = {
                    'x': rect_campo['x0'] + 2,  # Un poco después del inicio de la línea
                    'y': rect_campo['y0'] - 3,  # Un poco arriba de la línea
                    'ancho': rect_campo['x1'] - rect_campo['x0'] - 4
                }
            else:
                # Buscar caracteres después del campo
                chars_despues = [c for c in chars if c['x0'] > x_fin_campo + 10 and abs(c['top'] - y_campo) < 15]
                if chars_despues:
                    x_inicio_valor = x_fin_campo + 5
                    x_fin_valor = min(c['x0'] for c in chars_despues)
                    campos_info['me_adeuda'] = {
                        'x': x_inicio_valor,
                        'y': y_campo - 3,
                        'ancho': x_fin_valor - x_inicio_valor
                    }
                else:
                    campos_info['me_adeuda'] = {
                        'x': x_fin_campo + 5,
                        'y': y_campo - 3,
                        'ancho': 200
                    }
    
    # 2. "Valor en Letras:"
    print("\n2️⃣ CAMPO: 'Valor en Letras:'")
    print("-" * 80)
    
    idx = texto_completo.find("Valor en Letras")
    if idx >= 0:
        char_idx = 0
        texto_actual = ""
        inicio_campo = None
        
        for i, char in enumerate(chars):
            texto_actual += char['text']
            if "Valor en Letras" in texto_actual and inicio_campo is None:
                pos_in_texto = texto_actual.find("Valor en Letras")
                inicio_campo = i - len("Valor en Letras") + 1 + pos_in_texto
                break
        
        if inicio_campo is not None:
            campo_chars = chars[inicio_campo:inicio_campo + len("Valor en Letras")]
            x_fin_campo = max(c['x1'] for c in campo_chars)
            y_campo = sum(c['top'] for c in campo_chars) / len(campo_chars)
            
            print(f"   Fin del texto del campo: X={x_fin_campo:.2f}, Y={y_campo:.2f}")
            
            # Buscar rectángulos cerca
            rects_cerca = [r for r in rects if abs(r['y0'] - y_campo) < 15 and r['x0'] > x_fin_campo - 50]
            if rects_cerca:
                rect_campo = min(rects_cerca, key=lambda r: abs(r['y0'] - y_campo))
                print(f"   Línea encontrada cerca:")
                print(f"      X inicio: {rect_campo['x0']:.2f}")
                print(f"      X fin: {rect_campo['x1']:.2f}")
                print(f"      Y: {rect_campo['y0']:.2f}")
                print(f"      Ancho: {rect_campo['x1'] - rect_campo['x0']:.2f}")
                
                campos_info['valor_letras'] = {
                    'x': rect_campo['x0'] + 2,
                    'y': rect_campo['y0'] - 3,
                    'ancho': rect_campo['x1'] - rect_campo['x0'] - 4
                }
            else:
                campos_info['valor_letras'] = {
                    'x': x_fin_campo + 5,
                    'y': y_campo - 3,
                    'ancho': 200
                }
    
    # 3. "VALOR A PAGAR"
    print("\n3️⃣ CAMPO: 'VALOR A PAGAR'")
    print("-" * 80)
    
    idx = texto_completo.find("VALOR A PAGAR")
    if idx >= 0:
        char_idx = 0
        texto_actual = ""
        inicio_campo = None
        
        for i, char in enumerate(chars):
            texto_actual += char['text']
            if "VALOR A PAGAR" in texto_actual and inicio_campo is None:
                pos_in_texto = texto_actual.find("VALOR A PAGAR")
                inicio_campo = i - len("VALOR A PAGAR") + 1 + pos_in_texto
                break
        
        if inicio_campo is not None:
            campo_chars = chars[inicio_campo:inicio_campo + len("VALOR A PAGAR")]
            x_fin_campo = max(c['x1'] for c in campo_chars)
            y_campo = sum(c['top'] for c in campo_chars) / len(campo_chars)
            
            print(f"   Fin del texto del campo: X={x_fin_campo:.2f}, Y={y_campo:.2f}")
            
            # Buscar rectángulos cerca (más amplio porque puede estar más lejos)
            rects_cerca = [r for r in rects if abs(r['y0'] - y_campo) < 20]
            print(f"   Rectángulos cerca (Y ±20): {len(rects_cerca)}")
            
            # Buscar también caracteres después
            chars_despues = [c for c in chars if c['x0'] > x_fin_campo + 5 and abs(c['top'] - y_campo) < 20]
            
            if chars_despues:
                x_inicio_valor = x_fin_campo + 10
                x_fin_valor = min(c['x0'] for c in chars_despues)
                print(f"   Hay texto después, espacio hasta: X={x_fin_valor:.2f}")
                campos_info['valor_pagar'] = {
                    'x': x_inicio_valor,
                    'y': y_campo - 3,
                    'ancho': x_fin_valor - x_inicio_valor
                }
            elif rects_cerca:
                # Buscar el rectángulo más a la derecha cerca de esta Y
                rects_derecha = [r for r in rects_cerca if r['x0'] > x_fin_campo]
                if rects_derecha:
                    rect_campo = min(rects_derecha, key=lambda r: r['x0'])
                    print(f"   Línea encontrada a la derecha:")
                    print(f"      X inicio: {rect_campo['x0']:.2f}")
                    print(f"      X fin: {rect_campo['x1']:.2f}")
                    campos_info['valor_pagar'] = {
                        'x': rect_campo['x0'] + 2,
                        'y': rect_campo['y0'] - 3,
                        'ancho': rect_campo['x1'] - rect_campo['x0'] - 4
                    }
                else:
                    # Estimar basado en el ancho de página
                    campos_info['valor_pagar'] = {
                        'x': x_fin_campo + 10,
                        'y': y_campo - 3,
                        'ancho': 150
                    }
            else:
                campos_info['valor_pagar'] = {
                    'x': x_fin_campo + 10,
                    'y': y_campo - 3,
                    'ancho': 150
                }
    
    # Mostrar todas las rectángulos para referencia
    print("\n" + "=" * 80)
    print("📐 TODOS LOS RECTÁNGULOS EN EL PDF (para referencia)")
    print("=" * 80)
    for i, rect in enumerate(rects, 1):
        print(f"Rect {i:2d}: X=[{rect['x0']:6.1f}, {rect['x1']:6.1f}] Y=[{rect['y0']:6.1f}, {rect['y1']:6.1f}] "
              f"Ancho={rect['x1']-rect['x0']:5.1f} Alto={rect['y1']-rect['y0']:4.1f}")
    
    # Resumen final
    print("\n" + "=" * 80)
    print("✅ COORDENADAS FINALES PARA COLOCAR $100,000")
    print("=" * 80)
    
    for nombre, coords in campos_info.items():
        print(f"\n{nombre.upper().replace('_', ' ')}:")
        print(f"   X: {coords['x']:.2f} puntos")
        print(f"   Y: {coords['y']:.2f} puntos")
        print(f"   Ancho disponible: {coords['ancho']:.2f} puntos")
    
    # Generar código
    print("\n" + "=" * 80)
    print("💻 CÓDIGO PYTHON PARA COLOCAR VALORES")
    print("=" * 80)
    print("""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import black

# Coordenadas exactas (en puntos)
COORDENADAS = {""")
    
    for nombre, coords in campos_info.items():
        print(f"    '{nombre}': {{'x': {coords['x']:.2f}, 'y': {coords['y']:.2f}}},")
    
    print("""}

# Crear canvas
c = canvas.Canvas("pdf_con_valores.pdf", pagesize=A4)

# Configurar fuente
c.setFont("Helvetica", 10)

# Valores a colocar
valor_numerico = "$100,000"
valor_letras = "CIEN MIL PESOS M/CTE"

# Colocar valores
c.drawString(COORDENADAS['me_adeuda']['x'], COORDENADAS['me_adeuda']['y'], valor_numerico)
c.drawString(COORDENADAS['valor_letras']['x'], COORDENADAS['valor_letras']['y'], valor_letras)
c.drawString(COORDENADAS['valor_pagar']['x'], COORDENADAS['valor_pagar']['y'], valor_numerico)

c.save()
print("PDF creado: pdf_con_valores.pdf")
""")

