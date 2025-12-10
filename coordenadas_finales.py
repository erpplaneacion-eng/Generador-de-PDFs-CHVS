import pdfplumber

pdf_file = "pdf digital.pdf"

print("=" * 80)
print("COORDENADAS FINALES PARA COLOCAR $100,000")
print("=" * 80)

with pdfplumber.open(pdf_file) as pdf:
    page = pdf.pages[0]
    chars = page.chars
    rects = page.rects
    
    # Buscar los campos específicos
    texto_completo = ''.join(c['text'] for c in chars)
    
    resultados = {}
    
    # 1. "Me adeuda la suma de" - línea en Y=482.9
    print("\n1️⃣ CAMPO: 'Me adeuda la suma de'")
    print("-" * 80)
    
    # Buscar el texto
    if "Me adeuda la suma de" in texto_completo:
        # Encontrar posición Y del texto
        texto_actual = ""
        for i, char in enumerate(chars):
            texto_actual += char['text']
            if "Me adeuda la suma de" in texto_actual and len(texto_actual) < 500:
                pos = texto_actual.find("Me adeuda la suma de")
                inicio = i - len("Me adeuda la suma de") + 1 + pos
                campo_chars = chars[inicio:inicio + len("Me adeuda la suma de")]
                if campo_chars:
                    y_texto = sum(c['top'] for c in campo_chars) / len(campo_chars)
                    x_fin = max(c['x1'] for c in campo_chars)
                    
                    # Buscar rectángulo en Y=482.9 (Rect 10)
                    rect_campo = [r for r in rects if abs(r['y0'] - 482.9) < 2 and r['x1'] - r['x0'] > 200]
                    if rect_campo:
                        rect = rect_campo[0]
                        resultados['me_adeuda'] = {
                            'x': rect['x0'] + 3,
                            'y': rect['y0'] - 5,
                            'y_pdf': rect['y0']
                        }
                        print(f"   ✓ Línea encontrada: Y={rect['y0']:.2f}, X=[{rect['x0']:.2f}, {rect['x1']:.2f}]")
                        print(f"   ✓ Posición para valor: X={resultados['me_adeuda']['x']:.2f}, Y={resultados['me_adeuda']['y']:.2f}")
                    break
    
    # 2. "Valor en Letras:" - línea en Y=494.9
    print("\n2️⃣ CAMPO: 'Valor en Letras:'")
    print("-" * 80)
    
    if "Valor en Letras" in texto_completo:
        texto_actual = ""
        for i, char in enumerate(chars):
            texto_actual += char['text']
            if "Valor en Letras" in texto_actual and len(texto_actual) < 500:
                pos = texto_actual.find("Valor en Letras")
                inicio = i - len("Valor en Letras") + 1 + pos
                campo_chars = chars[inicio:inicio + len("Valor en Letras")]
                if campo_chars:
                    # Buscar rectángulo en Y=494.9 (Rect 9)
                    rect_campo = [r for r in rects if abs(r['y0'] - 494.9) < 2 and r['x1'] - r['x0'] > 200]
                    if rect_campo:
                        rect = rect_campo[0]
                        resultados['valor_letras'] = {
                            'x': rect['x0'] + 3,
                            'y': rect['y0'] - 5,
                            'y_pdf': rect['y0']
                        }
                        print(f"   ✓ Línea encontrada: Y={rect['y0']:.2f}, X=[{rect['x0']:.2f}, {rect['x1']:.2f}]")
                        print(f"   ✓ Posición para valor: X={resultados['valor_letras']['x']:.2f}, Y={resultados['valor_letras']['y']:.2f}")
                    break
    
    # 3. "VALOR A PAGAR" - buscar después del texto
    print("\n3️⃣ CAMPO: 'VALOR A PAGAR'")
    print("-" * 80)
    
    if "VALOR A PAGAR" in texto_completo:
        texto_actual = ""
        for i, char in enumerate(chars):
            texto_actual += char['text']
            if "VALOR A PAGAR" in texto_actual and len(texto_actual) < 1000:
                pos = texto_actual.find("VALOR A PAGAR")
                inicio = i - len("VALOR A PAGAR") + 1 + pos
                campo_chars = chars[inicio:inicio + len("VALOR A PAGAR")]
                if campo_chars:
                    y_texto = sum(c['top'] for c in campo_chars) / len(campo_chars)
                    x_fin = max(c['x1'] for c in campo_chars)
                    
                    # Buscar si hay texto después
                    chars_despues = [c for c in chars if c['x0'] > x_fin + 5 and abs(c['top'] - y_texto) < 20]
                    if chars_despues:
                        x_inicio = x_fin + 10
                        x_fin_valor = min(c['x0'] for c in chars_despues)
                        resultados['valor_pagar'] = {
                            'x': x_inicio,
                            'y': y_texto - 5,
                            'y_pdf': y_texto
                        }
                        print(f"   ✓ Texto encontrado en Y={y_texto:.2f}")
                        print(f"   ✓ Posición para valor: X={resultados['valor_pagar']['x']:.2f}, Y={resultados['valor_pagar']['y']:.2f}")
                    else:
                        # Usar posición después del texto
                        resultados['valor_pagar'] = {
                            'x': x_fin + 10,
                            'y': y_texto - 5,
                            'y_pdf': y_texto
                        }
                        print(f"   ✓ Texto encontrado en Y={y_texto:.2f}")
                        print(f"   ✓ Posición para valor: X={resultados['valor_pagar']['x']:.2f}, Y={resultados['valor_pagar']['y']:.2f}")
                    break
    
    # Resumen final
    print("\n" + "=" * 80)
    print("✅ COORDENADAS FINALES (Sistema PDF: Y=0 arriba)")
    print("=" * 80)
    
    altura_pdf = 841.92
    
    for nombre, coords in resultados.items():
        y_reportlab = altura_pdf - coords['y']
        print(f"\n{nombre.upper().replace('_', ' ')}:")
        print(f"   X: {coords['x']:.2f} puntos")
        print(f"   Y (PDF): {coords['y']:.2f} puntos")
        print(f"   Y (ReportLab): {y_reportlab:.2f} puntos")
    
    # Generar código
    print("\n" + "=" * 80)
    print("💻 CÓDIGO PARA COLOCAR VALORES")
    print("=" * 80)
    print("""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import black

# Coordenadas (sistema ReportLab: Y=0 abajo)
ALTURA_PAGINA = 841.92

COORDENADAS = {""")
    
    for nombre, coords in resultados.items():
        y_rl = altura_pdf - coords['y']
        print(f"    '{nombre}': {{'x': {coords['x']:.2f}, 'y': {y_rl:.2f}}},")
    
    print("""}

# Crear canvas
c = canvas.Canvas("pdf_con_valores.pdf", pagesize=A4)
c.setFont("Helvetica", 10)

# Valores
valor_numerico = "$100,000"
valor_letras = "CIEN MIL PESOS M/CTE"

# Colocar valores
c.drawString(COORDENADAS['me_adeuda']['x'], COORDENADAS['me_adeuda']['y'], valor_numerico)
c.drawString(COORDENADAS['valor_letras']['x'], COORDENADAS['valor_letras']['y'], valor_letras)
c.drawString(COORDENADAS['valor_pagar']['x'], COORDENADAS['valor_pagar']['y'], valor_numerico)

c.save()
print("PDF creado exitosamente")
""")

