from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import black
from PyPDF2 import PdfReader, PdfWriter
import io

print("=" * 80)
print("CREANDO PDF CON VALORES AJUSTADOS (MÁS ARRIBA)")
print("=" * 80)

# Coordenadas ajustadas - aumentando Y para subir los valores
ALTURA_PAGINA = 841.92

# Ajustes individuales por campo
# Un renglón ≈ 12-15 puntos, medio renglón ≈ 6-7 puntos

COORDENADAS = {
    'me_adeuda': {'x': 158.42, 'y': 363.97 + 140 - 12 - 6},  # Bajado medio renglón más (-6)
    'valor_letras': {'x': 158.42 + 30 + 30, 'y': 351.97 + 140 - 12 - 6 - 12},  # Bajado un renglón más (-12)
    'valor_pagar': {'x': 279.47 + 30 + 20 + 30 + 30, 'y': 206.50 + 140 + 24 + 6},  # Movido más a la derecha (+30 adicional)
}

pdf_original = "pdf digital.pdf"
pdf_salida = "pdf_ejemplo_con_valores.pdf"

print(f"\n📄 Leyendo PDF original: {pdf_original}")
print(f"📐 Ajustes aplicados:")
print(f"   - 'Me adeuda': posición sin cambios")
print(f"   - 'Valor en Letras': movido a la derecha")
print(f"   - 'VALOR A PAGAR': movido más a la derecha")

try:
    # Leer el PDF original
    reader = PdfReader(pdf_original)
    
    # Crear overlay
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    
    # Configurar fuente
    can.setFont("Helvetica-Bold", 11)
    can.setFillColor(black)
    
    # Valores
    valor_numerico = "$100,000"
    valor_letras = "CIEN MIL PESOS M/CTE"
    
    print(f"\n✍️  Colocando valores en posiciones ajustadas:")
    print(f"   - 'Me adeuda la suma de': Y={COORDENADAS['me_adeuda']['y']:.2f}")
    print(f"   - 'Valor en Letras': Y={COORDENADAS['valor_letras']['y']:.2f}")
    print(f"   - 'VALOR A PAGAR': Y={COORDENADAS['valor_pagar']['y']:.2f}")
    
    # Colocar valores
    can.drawString(COORDENADAS['me_adeuda']['x'], COORDENADAS['me_adeuda']['y'], valor_numerico)
    can.drawString(COORDENADAS['valor_letras']['x'], COORDENADAS['valor_letras']['y'], valor_letras)
    can.drawString(COORDENADAS['valor_pagar']['x'], COORDENADAS['valor_pagar']['y'], valor_numerico)
    
    can.save()
    packet.seek(0)
    
    # Fusionar
    overlay_reader = PdfReader(packet)
    overlay_page = overlay_reader.pages[0]
    
    original_page = reader.pages[0]
    original_page.merge_page(overlay_page)
    
    writer = PdfWriter()
    writer.add_page(original_page)
    
    with open(pdf_salida, 'wb') as output_file:
        writer.write(output_file)
    
    print(f"\n✅ PDF creado: {pdf_salida}")
    print(f"\n💡 Si aún no están en la posición correcta, puedo ajustar más.")
    print(f"   Dime si necesitan subir más o bajar un poco.")

except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()

