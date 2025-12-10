import pandas as pd
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import black
from reportlab.lib.units import mm
from PyPDF2 import PdfReader, PdfWriter
import io
import os

print("=" * 80)
print("CREANDO PDF CON MÚLTIPLES PÁGINAS USANDO PLANTILLA")
print("=" * 80)

# Coordenadas finales guardadas (sistema ReportLab: Y=0 abajo)
# Bajados un renglón todos los campos (-12 puntos)
# Campo VALOR A PAGAR movido 4 espacios más a la derecha (+28 puntos, ~7 puntos por espacio)
# Campo VALOR A PAGAR bajado un renglón adicional (-12 puntos)
# Todos los campos bajados medio renglón más (-6 puntos)
# Campo VALOR A PAGAR movido 4 espacios más a la derecha (+28 puntos adicionales)
# Campos "Me adeuda" y "Valor en Letras" bajados medio renglón más (-6 puntos)
# Campo "VALOR A PAGAR" subido 1/4 de renglón (+3 puntos)
# Todos los campos subidos un tercio de renglón (+4 puntos, 1/3 de 12)
# AJUSTE: Todos los campos bajados dos renglones adicionales (-24 puntos)
# AJUSTE: Campo "Me adeuda" bajado medio renglón adicional (-6 puntos)
# AJUSTE: Campo "Valor en Letras" movido 3 espacios a la derecha (+21 puntos, ~7 puntos por espacio)
# AJUSTE: Campo "Valor en Letras" bajado medio renglón adicional (-6 puntos)
# AJUSTE: Campo "Me adeuda" bajado un renglón adicional (-12 puntos)
# AJUSTE: Campo "Valor en Letras" movido un espacio a la izquierda (-7 puntos)
# AJUSTE: Campo "Me adeuda" subido medio renglón (+6 puntos)
COORDENADAS = {
    'me_adeuda': {'x': 158.42 + 105 + 70, 'y': 471.11 - 12 - 6 - 6 + 4 + 4 + 12 + 6 - 24 - 6 - 12 + 6},  # Subido medio renglón
    'valor_letras': {'x': 218.42 - 35 - 105 + 70 + 21 + 21 - 7, 'y': 461.97 - 12 - 6 - 6 + 4 + 6 - 24 - 6},  # Sin cambios
    'valor_pagar': {'x': 389.47 + 28 + 28 + 14 + 14 + 14 + 14, 'y': 376.50 - 12 - 12 - 6 + 3 + 4 - 12 - 6 - 24},  # Sin cambios
}

# Leer el archivo Excel
excel_file = "Libro1.xlsx"
print(f"\n📄 Leyendo archivo Excel: {excel_file}")

try:
    df = pd.read_excel(excel_file)
    print(f"   ✓ Filas encontradas: {len(df)}")
    
    # Función para convertir número a letras en español
    def numero_a_letras(numero):
        """Convierte un número a letras en español"""
        unidades = ['', 'UNO', 'DOS', 'TRES', 'CUATRO', 'CINCO', 'SEIS', 'SIETE', 'OCHO', 'NUEVE']
        decenas = ['', '', 'VEINTE', 'TREINTA', 'CUARENTA', 'CINCUENTA', 'SESENTA', 'SETENTA', 'OCHENTA', 'NOVENTA']
        especiales = ['DIEZ', 'ONCE', 'DOCE', 'TRECE', 'CATORCE', 'QUINCE', 'DIECISÉIS', 'DIECISIETE', 'DIECIOCHO', 'DIECINUEVE']
        centenas = ['', 'CIENTO', 'DOSCIENTOS', 'TRESCIENTOS', 'CUATROCIENTOS', 'QUINIENTOS', 'SEISCIENTOS', 'SETECIENTOS', 'OCHOCIENTOS', 'NOVECIENTOS']
        
        if numero == 0:
            return 'CERO'
        
        def convertir_tres_digitos(num, es_miles=False):
            """Convierte un número de hasta 3 dígitos a letras
            es_miles: si es True, usa 'UN' en lugar de 'UNO' cuando el último dígito es 1"""
            if num == 0:
                return ''
            if num == 100:
                return 'CIEN'
            
            resultado = []
            num_str = str(num).zfill(3)
            
            # Centenas
            centena = int(num_str[0])
            if centena > 0:
                if centena == 1 and int(num_str[1:]) == 0:
                    resultado.append('CIEN')
                    return ' '.join(resultado)
                else:
                    resultado.append(centenas[centena])
            
            # Decenas y unidades
            resto = int(num_str[1:])
            if resto > 0:
                if resto < 10:
                    # Si es miles y el último dígito es 1, usar "UN" en lugar de "UNO"
                    if es_miles and resto == 1:
                        resultado.append('UN')
                    else:
                        resultado.append(unidades[resto])
                elif resto < 20:
                    resultado.append(especiales[resto-10])
                else:
                    decena = resto // 10
                    unidad = resto % 10
                    if unidad == 0:
                        resultado.append(decenas[decena])
                    else:
                        # Si es miles y la unidad es 1, usar "UN" en lugar de "UNO"
                        if es_miles and unidad == 1:
                            resultado.append(decenas[decena] + ' Y UN')
                        else:
                            resultado.append(decenas[decena] + ' Y ' + unidades[unidad])
            
            return ' '.join(resultado)
        
        numero_int = int(numero)
        resultado = []
        
        # Miles (si el número tiene más de 3 dígitos)
        if numero_int >= 1000:
            miles = numero_int // 1000
            resto = numero_int % 1000
            
            if miles == 1:
                resultado.append('MIL')
            else:
                texto_miles = convertir_tres_digitos(miles, es_miles=True)
                if texto_miles:
                    resultado.append(texto_miles + ' MIL')
            
            # Agregar el resto (centenas, decenas, unidades)
            if resto > 0:
                texto_resto = convertir_tres_digitos(resto, es_miles=False)
                if texto_resto:
                    resultado.append(texto_resto)
        else:
            # Número menor a 1000
            texto = convertir_tres_digitos(numero_int, es_miles=False)
            if texto:
                resultado.append(texto)
        
        texto_final = ' '.join(resultado)
        if not texto_final:
            texto_final = 'CERO'
        return texto_final + ' PESOS M/CTE'
    
    # Archivo PDF plantilla
    pdf_plantilla = "pdf escaner.pdf"
    
    # Verificar que existe la plantilla
    if not os.path.exists(pdf_plantilla):
        print(f"\n❌ Error: No se encontró el archivo plantilla: {pdf_plantilla}")
        raise FileNotFoundError(f"El archivo {pdf_plantilla} no existe")
    
    # Leer todas las páginas del PDF plantilla
    print(f"\n📄 Leyendo plantilla PDF: {pdf_plantilla}")
    reader_plantilla = PdfReader(pdf_plantilla)
    total_paginas_plantilla = len(reader_plantilla.pages)
    
    print(f"   ✓ Páginas en plantilla: {total_paginas_plantilla}")
    print(f"   ✓ Filas en Excel: {len(df)}")
    
    # Verificar que hay suficientes páginas en la plantilla
    if total_paginas_plantilla < len(df):
        print(f"\n⚠️  Advertencia: El PDF plantilla tiene {total_paginas_plantilla} páginas pero hay {len(df)} filas en el Excel")
        print(f"   Se usarán las páginas disponibles y se repetirá la última página si es necesario")
    
    # Crear el PDF de salida
    pdf_salida = "pdf_multiple_paginas.pdf"
    print(f"\n📝 Creando PDF: {pdf_salida}")
    print(f"📄 Usando plantilla: {pdf_plantilla}")
    
    writer = PdfWriter()
    
    # Procesar cada fila del Excel
    for idx, row in df.iterrows():
        valor_pagar = row['Valor a Pagar']
        nombre = row['Nombre']
        cedula = row['Cedula']
        
        # Formatear valor numérico
        valor_numerico = f"${valor_pagar:,}"
        
        # Convertir a letras
        valor_letras = numero_a_letras(valor_pagar)
        
        # Si el texto es muy largo, truncarlo
        if len(valor_letras) > 80:
            valor_letras = valor_letras[:77] + "..."
        
        # Usar la página correspondiente del PDF escaner (página 0 para fila 0, página 1 para fila 1, etc.)
        # Si hay más filas que páginas, usar la última página disponible
        pagina_idx = min(idx, total_paginas_plantilla - 1)
        pagina_base = reader_plantilla.pages[pagina_idx]
        
        print(f"   Página {idx+1}/{len(df)} (usando página {pagina_idx+1} de plantilla): {nombre[:30]}... - {valor_numerico}")
        
        # Crear overlay con los valores usando ReportLab
        packet = io.BytesIO()
        can = canvas.Canvas(packet, pagesize=A4)
        
        # Configurar fuente
        can.setFont("Helvetica-Bold", 11)
        can.setFillColor(black)
        
        # Colocar valores en las posiciones guardadas
        can.drawString(COORDENADAS['me_adeuda']['x'], COORDENADAS['me_adeuda']['y'], valor_numerico)
        
        # Campo "Valor en Letras" con fuente más pequeña (sin rotación)
        can.setFont("Helvetica-Bold", 9)  # Fuente más pequeña (9 en lugar de 11)
        can.drawString(COORDENADAS['valor_letras']['x'], COORDENADAS['valor_letras']['y'], valor_letras)
        can.setFont("Helvetica-Bold", 11)  # Restaurar tamaño original
        
        can.drawString(COORDENADAS['valor_pagar']['x'], COORDENADAS['valor_pagar']['y'], valor_numerico)
        
        can.save()
        packet.seek(0)
        
        # Leer el overlay
        overlay_reader = PdfReader(packet)
        overlay_page = overlay_reader.pages[0]
        
        # Fusionar el overlay con la página de la plantilla
        pagina_base.merge_page(overlay_page)
        
        # Agregar la página al writer
        writer.add_page(pagina_base)
    
    # Guardar el PDF final
    with open(pdf_salida, 'wb') as output_file:
        writer.write(output_file)
    
    print(f"\n✅ PDF creado exitosamente: {pdf_salida}")
    print(f"   Total de páginas: {len(df)}")
    print(f"   Plantilla utilizada: {pdf_plantilla}")
    print(f"\n📋 Nota: Cada página contiene la plantilla base con los valores en las posiciones especificadas")
    print(f"   - Campo 'Me adeuda la suma de': valor numérico")
    print(f"   - Campo 'Valor en Letras': valor en letras")
    print(f"   - Campo 'VALOR A PAGAR': valor numérico")
    
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()

