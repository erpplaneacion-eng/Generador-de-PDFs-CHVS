import pdfplumber
import json

pdf_file = "pdf digital.pdf"

print("=" * 80)
print("ANÁLISIS DETALLADO DE ESTRUCTURA DEL PDF")
print("=" * 80)

with pdfplumber.open(pdf_file) as pdf:
    print(f"\n📄 INFORMACIÓN GENERAL")
    print(f"   Número de páginas: {len(pdf.pages)}")
    print(f"   Formato: A4 (595.32 x 841.92 puntos)")
    
    for page_num, page in enumerate(pdf.pages, 1):
        print(f"\n{'='*80}")
        print(f"📋 PÁGINA {page_num} - ANÁLISIS DE ESTRUCTURA")
        print(f"{'='*80}")
        
        # Dimensiones
        print(f"\n📐 Dimensiones: {page.width:.2f} x {page.height:.2f} puntos")
        
        # Extraer texto completo con posiciones
        print(f"\n📝 CONTENIDO DE TEXTO:")
        print("-" * 80)
        text = page.extract_text()
        if text:
            lines = text.split('\n')
            for i, line in enumerate(lines, 1):
                if line.strip():
                    print(f"   Línea {i:2d}: {line[:80]}")
        
        # Analizar tablas
        print(f"\n📊 ANÁLISIS DE TABLAS:")
        print("-" * 80)
        tables = page.extract_tables()
        if tables:
            print(f"   Se encontraron {len(tables)} tabla(s)")
            for table_idx, table in enumerate(tables, 1):
                print(f"\n   Tabla {table_idx}:")
                print(f"      Filas: {len(table)}")
                if table:
                    print(f"      Columnas: {len(table[0])}")
                    print(f"      Estructura:")
                    for row_idx, row in enumerate(table[:10]):  # Primeras 10 filas
                        print(f"         Fila {row_idx+1}: {row}")
                    if len(table) > 10:
                        print(f"         ... ({len(table)-10} filas más)")
        else:
            print("   No se detectaron tablas estructuradas")
        
        # Analizar líneas (bordes, separadores)
        print(f"\n📏 LÍNEAS Y BORDES:")
        print("-" * 80)
        lines = page.lines
        if lines:
            print(f"   Total de líneas detectadas: {len(lines)}")
            # Agrupar líneas por orientación
            horizontales = [l for l in lines if abs(l['y0'] - l['y1']) < 1]
            verticales = [l for l in lines if abs(l['x0'] - l['x1']) < 1]
            print(f"   Líneas horizontales: {len(horizontales)}")
            print(f"   Líneas verticales: {len(verticales)}")
            if horizontales:
                print(f"   Rango Y (horizontal): {min(l['y0'] for l in horizontales):.1f} - {max(l['y0'] for l in horizontales):.1f}")
            if verticales:
                print(f"   Rango X (vertical): {min(l['x0'] for l in verticales):.1f} - {max(l['x0'] for l in verticales):.1f}")
        else:
            print("   No se detectaron líneas")
        
        # Analizar rectángulos (campos, cajas)
        print(f"\n⬜ RECTÁNGULOS Y CAJAS:")
        print("-" * 80)
        rects = page.rects
        if rects:
            print(f"   Total de rectángulos: {len(rects)}")
            for i, rect in enumerate(rects[:10], 1):  # Primeros 10
                print(f"   Rectángulo {i}:")
                print(f"      Posición: ({rect['x0']:.1f}, {rect['y0']:.1f}) a ({rect['x1']:.1f}, {rect['y1']:.1f})")
                print(f"      Tamaño: {rect['x1']-rect['x0']:.1f} x {rect['y1']-rect['y0']:.1f}")
            if len(rects) > 10:
                print(f"   ... ({len(rects)-10} rectángulos más)")
        else:
            print("   No se detectaron rectángulos")
        
        # Analizar caracteres por posición (para entender el layout)
        print(f"\n🔤 DISTRIBUCIÓN DE TEXTO POR REGIONES:")
        print("-" * 80)
        chars = page.chars
        if chars:
            print(f"   Total de caracteres: {len(chars)}")
            
            # Agrupar por posición Y (filas aproximadas)
            y_positions = {}
            for char in chars:
                y_rounded = round(char['top'] / 10) * 10  # Redondear a múltiplos de 10
                if y_rounded not in y_positions:
                    y_positions[y_rounded] = []
                y_positions[y_rounded].append(char)
            
            print(f"   Regiones verticales detectadas: {len(y_positions)}")
            print(f"   Principales regiones (de arriba hacia abajo):")
            for y_pos in sorted(y_positions.keys(), reverse=True)[:15]:  # Top 15
                chars_in_row = y_positions[y_pos]
                text_in_row = ''.join(c['text'] for c in sorted(chars_in_row, key=lambda x: x['x0']))
                if text_in_row.strip():
                    print(f"      Y={y_pos:6.1f}: {text_in_row[:70]}")
        
        # Identificar campos de formulario (basado en patrones de texto)
        print(f"\n📋 CAMPOS IDENTIFICADOS EN EL FORMULARIO:")
        print("-" * 80)
        if text:
            campos = [
                "FECHA", "RAZON SOCIAL", "NIT", "DIRECCION", "TELEFONO",
                "Apellido", "Nombre", "Nit y/o C.C.", "Dirección", "Telefono",
                "Me adeuda la suma de", "Valor en Letras", "Por concepto de",
                "VALOR", "Impuestos y tasas", "VALOR A PAGAR", "FIRMA"
            ]
            for campo in campos:
                if campo in text:
                    print(f"   ✓ {campo}")
        
        # Resumen de estructura
        print(f"\n📑 RESUMEN DE ESTRUCTURA:")
        print("-" * 80)
        print(f"   Tipo de documento: Formulario de Cuenta de Cobro")
        print(f"   Estilo: Formulario con campos de texto y declaraciones legales")
        print(f"   Elementos principales:")
        print(f"      - Encabezado con información legal")
        print(f"      - Campos de información del cliente (Razón Social, NIT, etc.)")
        print(f"      - Campos de información del vendedor")
        print(f"      - Sección de valores y montos")
        print(f"      - Declaraciones legales y notas")
        print(f"      - Espacio para firma")

print(f"\n{'='*80}")
print("Análisis completado")
print(f"{'='*80}")

