from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import black
from reportlab.pdfbase import pdfmetrics
from PyPDF2 import PdfReader, PdfWriter
import io

print("=" * 80)
print("CREANDO PDF DE EJEMPLO CON VALORES")
print("=" * 80)

# Coordenadas exactas (sistema ReportLab: Y=0 abajo)
ALTURA_PAGINA = 841.92

COORDENADAS = {
    'me_adeuda': {'x': 158.42, 'y': 363.97},
    'valor_letras': {'x': 158.42, 'y': 351.97},
    'valor_pagar': {'x': 279.47, 'y': 206.50},
}

# Leer el PDF original
pdf_original = "pdf digital.pdf"
print(f"\n📄 Leyendo PDF original: {pdf_original}")

try:
    # Leer el PDF original
    reader = PdfReader(pdf_original)
    writer = PdfWriter()
    
    # Obtener la primera página
    page = reader.pages[0]
    writer.add_page(page)
    
    # Crear un PDF temporal con ReportLab para agregar el texto
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    
    # Configurar fuente
    can.setFont("Helvetica", 10)
    can.setFillColor(black)
    
    # Valores a colocar
    valor_numerico = "$100,000"
    valor_letras = "CIEN MIL PESOS M/CTE"
    
    print(f"\n✍️  Colocando valores:")
    print(f"   - Campo 'Me adeuda la suma de': {valor_numerico}")
    print(f"   - Campo 'Valor en Letras': {valor_letras}")
    print(f"   - Campo 'VALOR A PAGAR': {valor_numerico}")
    
    # Colocar valores en las posiciones exactas
    can.drawString(COORDENADAS['me_adeuda']['x'], COORDENADAS['me_adeuda']['y'], valor_numerico)
    can.drawString(COORDENADAS['valor_letras']['x'], COORDENADAS['valor_letras']['y'], valor_letras)
    can.drawString(COORDENADAS['valor_pagar']['x'], COORDENADAS['valor_pagar']['y'], valor_numerico)
    
    can.save()
    
    # Mover al inicio del buffer
    packet.seek(0)
    
    # Leer el PDF temporal con el texto agregado
    overlay_pdf = PdfReader(packet)
    overlay_page = overlay_pdf.pages[0]
    
    # Fusionar el PDF original con el overlay
    page.merge_page(overlay_page)
    
    # Guardar el PDF final
    pdf_salida = "pdf_ejemplo_con_valores.pdf"
    with open(pdf_salida, 'wb') as output_file:
        writer.write(output_file)
    
    print(f"\n✅ PDF creado exitosamente: {pdf_salida}")
    print(f"   Ubicación: {pdf_salida}")
    print(f"\n📋 Valores colocados:")
    print(f"   ✓ 'Me adeuda la suma de': {valor_numerico} en X={COORDENADAS['me_adeuda']['x']:.2f}, Y={COORDENADAS['me_adeuda']['y']:.2f}")
    print(f"   ✓ 'Valor en Letras': {valor_letras} en X={COORDENADAS['valor_letras']['x']:.2f}, Y={COORDENADAS['valor_letras']['y']:.2f}")
    print(f"   ✓ 'VALOR A PAGAR': {valor_numerico} en X={COORDENADAS['valor_pagar']['x']:.2f}, Y={COORDENADAS['valor_pagar']['y']:.2f}")

except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()
    
    # Si falla el método anterior, intentar método alternativo
    print("\n🔄 Intentando método alternativo...")
    try:
        # Método alternativo: crear PDF desde cero con ReportLab
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib.units import inch
        
        # Leer el texto del PDF original para referencia
        import pdfplumber
        with pdfplumber.open(pdf_original) as pdf:
            page = pdf.pages[0]
            texto_original = page.extract_text()
        
        # Crear PDF nuevo (esto es solo un ejemplo, no el PDF original)
        print("⚠️  Nota: Creando PDF de ejemplo (no es una copia exacta del original)")
        print("   Para una solución completa, se necesita usar PyPDF2 correctamente")
        
    except Exception as e2:
        print(f"❌ Error en método alternativo: {str(e2)}")

