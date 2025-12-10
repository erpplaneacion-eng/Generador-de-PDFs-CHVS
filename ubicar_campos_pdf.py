import pdfplumber
import re

pdf_file = "pdf digital.pdf"

print("=" * 80)
print("UBICACIÓN EXACTA DE CAMPOS EN EL PDF")
print("=" * 80)

with pdfplumber.open(pdf_file) as pdf:
    page = pdf.pages[0]
    
    # Buscar los campos específicos
    campos_buscar = [
        "Me adeuda la suma de",
        "Valor en Letras",
        "VALOR A PAGAR"
    ]
    
    print(f"\n🔍 Buscando posiciones de campos...\n")
    
    # Obtener todos los caracteres con sus posiciones
    chars = page.chars
    
    resultados = {}
    
    for campo_texto in campos_buscar:
        print(f"📋 Buscando: '{campo_texto}'")
        print("-" * 80)
        
        # Buscar el texto en los caracteres
        texto_completo = ''.join(c['text'] for c in chars)
        
        # Encontrar la posición del texto
        if campo_texto in texto_completo:
            # Buscar los caracteres que forman este texto
            campo_chars = []
            texto_actual = ""
            
            for i, char in enumerate(chars):
                texto_actual += char['text']
                # Buscar si el campo está en el texto actual
                if campo_texto in texto_actual:
                    # Encontrar el inicio del campo
                    inicio = texto_actual.find(campo_texto)
                    if inicio >= 0:
                        # Calcular qué caracteres corresponden
                        start_idx = i - len(campo_texto) + 1 + inicio
                        end_idx = start_idx + len(campo_texto)
                        campo_chars = chars[start_idx:end_idx]
                        break
                    texto_actual = texto_actual[-50:]  # Mantener solo los últimos 50 caracteres
            
            if campo_chars:
                # Obtener las coordenadas del campo
                x0 = min(c['x0'] for c in campo_chars)
                y0 = min(c['top'] for c in campo_chars)
                x1 = max(c['x1'] for c in campo_chars)
                y1 = max(c['bottom'] for c in campo_chars)
                
                print(f"   ✓ Campo encontrado")
                print(f"   Posición del texto:")
                print(f"      X inicial: {x0:.2f}")
                print(f"      Y superior: {y0:.2f}")
                print(f"      X final: {x1:.2f}")
                print(f"      Y inferior: {y1:.2f}")
                print(f"      Ancho: {x1 - x0:.2f}")
                print(f"      Alto: {y0 - y1:.2f}")
                
                # Buscar el espacio después del campo (donde iría el valor)
                # Buscar caracteres después del final del campo
                campo_end_x = x1
                campo_y = (y0 + y1) / 2  # Y medio del campo
                
                # Buscar caracteres cerca del final del campo
                chars_despues = []
                for char in chars:
                    # Caracteres que están a la derecha del campo y aproximadamente a la misma altura
                    if (char['x0'] > campo_end_x + 5 and 
                        abs(char['top'] - campo_y) < 15):
                        chars_despues.append(char)
                
                if chars_despues:
                    # Hay texto después, encontrar el espacio
                    espacio_inicio_x = campo_end_x
                    espacio_fin_x = min(c['x0'] for c in chars_despues)
                    espacio_y = campo_y
                else:
                    # No hay texto después, buscar líneas o rectángulos cerca
                    rects = page.rects
                    rects_cerca = []
                    for rect in rects:
                        # Rectángulos horizontales cerca de la Y del campo
                        if (abs(rect['y0'] - campo_y) < 10 and 
                            rect['x0'] > campo_end_x - 20):
                            rects_cerca.append(rect)
                    
                    if rects_cerca:
                        # Usar el rectángulo más cercano
                        rect_cerca = min(rects_cerca, key=lambda r: abs(r['y0'] - campo_y))
                        espacio_inicio_x = campo_end_x
                        espacio_fin_x = rect_cerca['x1']
                        espacio_y = rect_cerca['y0']
                    else:
                        # Estimar posición (aproximadamente 50 puntos después del campo)
                        espacio_inicio_x = campo_end_x + 10
                        espacio_fin_x = espacio_inicio_x + 200  # Ancho estimado
                        espacio_y = campo_y
                
                print(f"\n   📍 Posición para colocar valor:")
                print(f"      X inicial: {espacio_inicio_x:.2f}")
                print(f"      Y (centro vertical): {espacio_y:.2f}")
                print(f"      X final estimado: {espacio_fin_x:.2f}")
                print(f"      Ancho disponible: {espacio_fin_x - espacio_inicio_x:.2f}")
                
                resultados[campo_texto] = {
                    'texto_x0': x0,
                    'texto_y': campo_y,
                    'texto_x1': x1,
                    'valor_x': espacio_inicio_x,
                    'valor_y': espacio_y,
                    'valor_x_fin': espacio_fin_x,
                    'ancho_disponible': espacio_fin_x - espacio_inicio_x
                }
            else:
                print(f"   ✗ No se pudieron encontrar las coordenadas exactas")
        else:
            print(f"   ✗ Campo no encontrado en el texto")
        
        print()
    
    # Resumen con coordenadas para usar
    print("=" * 80)
    print("📊 RESUMEN DE COORDENADAS PARA COLOCAR $100,000")
    print("=" * 80)
    
    for campo, coords in resultados.items():
        print(f"\n{campo}:")
        print(f"   Posición X: {coords['valor_x']:.2f}")
        print(f"   Posición Y: {coords['valor_y']:.2f}")
        print(f"   Ancho disponible: {coords['ancho_disponible']:.2f}")
    
    # Generar código Python para ReportLab con estas coordenadas
    print("\n" + "=" * 80)
    print("💻 CÓDIGO PARA COLOCAR VALORES EN EL PDF")
    print("=" * 80)
    
    print("""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm

# Crear PDF
c = canvas.Canvas("pdf_con_valores.pdf", pagesize=A4)

# Cargar la página base (necesitarías usar PyPDF2 o similar para esto)
# Por ahora, estas son las coordenadas:

# Coordenadas (en puntos, donde 1 punto = 1/72 pulgadas)
# A4: 595.32 x 841.92 puntos
""")
    
    for campo, coords in resultados.items():
        nombre_var = campo.replace(" ", "_").replace(":", "").lower()
        print(f"# {campo}")
        print(f"{nombre_var}_x = {coords['valor_x']:.2f}")
        print(f"{nombre_var}_y = {coords['valor_y']:.2f}")
        print()
    
    print("""
# Colocar valores
valor = "$100,000"
valor_letras = "CIEN MIL PESOS M/CTE"

# Campo 1: Me adeuda la suma de
c.drawString(me_adeuda_la_suma_de_x, me_adeuda_la_suma_de_y, valor)

# Campo 2: Valor en Letras
c.drawString(valor_en_letras_x, valor_en_letras_y, valor_letras)

# Campo 3: VALOR A PAGAR
c.drawString(valor_a_pagar_x, valor_a_pagar_y, valor)

c.save()
""")

