from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import black
from PyPDF2 import PdfReader, PdfWriter
import io

print("=" * 80)
print("CREANDO PDF DE EJEMPLO CON VALORES (MÉTODO MEJORADO)")
print("=" * 80)

# Coordenadas exactas (sistema ReportLab: Y=0 abajo)
ALTURA_PAGINA = 841.92

COORDENADAS = {
    'me_adeuda': {'x': 158.42, 'y': 363.97},
    'valor_letras': {'x': 158.42, 'y': 351.97},
    'valor_pagar': {'x': 279.47, 'y': 206.50},
}

pdf_original = "pdf digital.pdf"
pdf_salida = "pdf_ejemplo_con_valores.pdf"

print(f"\n📄 Leyendo PDF original: {pdf_original}")

try:
    # Leer el PDF original
    reader = PdfReader(pdf_original)
    
    # Crear un PDF temporal con ReportLab para el overlay
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    
    # Configurar fuente más grande y negrita para que sea visible
    can.setFont("Helvetica-Bold", 11)
    can.setFillColor(black)
    
    # Valores a colocar
    valor_numerico = "$100,000"
    valor_letras = "CIEN MIL PESOS M/CTE"
    
    print(f"\n✍️  Colocando valores con fuente Helvetica-Bold tamaño 11:")
    print(f"   - Campo 'Me adeuda la suma de': {valor_numerico}")
    print(f"   - Campo 'Valor en Letras': {valor_letras}")
    print(f"   - Campo 'VALOR A PAGAR': {valor_numerico}")
    
    # Colocar valores en las posiciones exactas
    # Ajustar ligeramente las posiciones Y para mejor alineación
    can.drawString(COORDENADAS['me_adeuda']['x'], COORDENADAS['me_adeuda']['y'], valor_numerico)
    can.drawString(COORDENADAS['valor_letras']['x'], COORDENADAS['valor_letras']['y'], valor_letras)
    can.drawString(COORDENADAS['valor_pagar']['x'], COORDENADAS['valor_pagar']['y'], valor_numerico)
    
    # También agregar texto de prueba en otras posiciones para verificar
    can.setFont("Helvetica-Bold", 12)
    can.setFillColorRGB(1, 0, 0)  # Rojo para hacerlo más visible
    can.drawString(50, 800, "TEXTO DE PRUEBA - Si ves esto, el overlay funciona")
    
    can.save()
    
    # Mover al inicio del buffer
    packet.seek(0)
    
    # Leer el PDF temporal con el texto agregado
    overlay_reader = PdfReader(packet)
    overlay_page = overlay_reader.pages[0]
    
    # Obtener la página original
    original_page = reader.pages[0]
    
    # Crear writer
    writer = PdfWriter()
    
    # Fusionar el overlay sobre la página original
    original_page.merge_page(overlay_page)
    
    # Agregar la página fusionada
    writer.add_page(original_page)
    
    # Guardar el PDF final
    with open(pdf_salida, 'wb') as output_file:
        writer.write(output_file)
    
    print(f"\n✅ PDF creado: {pdf_salida}")
    print(f"   Tamaño del archivo: {len(open(pdf_salida, 'rb').read())} bytes")
    print(f"\n📋 Verifica el PDF. Deberías ver:")
    print(f"   ✓ Texto rojo de prueba en la parte superior")
    print(f"   ✓ '$100,000' en el campo 'Me adeuda la suma de'")
    print(f"   ✓ 'CIEN MIL PESOS M/CTE' en el campo 'Valor en Letras'")
    print(f"   ✓ '$100,000' en el campo 'VALOR A PAGAR'")
    
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()
    
    # Si falla, intentar método alternativo sin fusionar
    print("\n🔄 Intentando método alternativo: crear PDF nuevo con fondo...")
    try:
        # Método alternativo: crear un PDF completamente nuevo
        c = canvas.Canvas("pdf_ejemplo_alternativo.pdf", pagesize=A4)
        
        # Dibujar un fondo blanco
        c.setFillColorRGB(1, 1, 1)
        c.rect(0, 0, A4[0], A4[1], fill=1)
        
        # Colocar texto en las posiciones
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(black)
        
        c.drawString(COORDENADAS['me_adeuda']['x'], COORDENADAS['me_adeuda']['y'], "$100,000")
        c.drawString(COORDENADAS['valor_letras']['x'], COORDENADAS['valor_letras']['y'], "CIEN MIL PESOS M/CTE")
        c.drawString(COORDENADAS['valor_pagar']['x'], COORDENADAS['valor_pagar']['y'], "$100,000")
        
        # Agregar texto de referencia
        c.setFillColorRGB(1, 0, 0)
        c.drawString(50, 800, "PDF ALTERNATIVO - Solo muestra las posiciones")
        c.drawString(50, 780, f"Campo 1: X={COORDENADAS['me_adeuda']['x']:.2f}, Y={COORDENADAS['me_adeuda']['y']:.2f}")
        c.drawString(50, 760, f"Campo 2: X={COORDENADAS['valor_letras']['x']:.2f}, Y={COORDENADAS['valor_letras']['y']:.2f}")
        c.drawString(50, 740, f"Campo 3: X={COORDENADAS['valor_pagar']['x']:.2f}, Y={COORDENADAS['valor_pagar']['y']:.2f}")
        
        c.save()
        print("✅ PDF alternativo creado: pdf_ejemplo_alternativo.pdf")
        
    except Exception as e2:
        print(f"❌ Error en método alternativo: {str(e2)}")

