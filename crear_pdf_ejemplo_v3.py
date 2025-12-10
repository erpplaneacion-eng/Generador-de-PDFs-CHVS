import pdfplumber
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import black
from PyPDF2 import PdfReader, PdfWriter
import io

print("=" * 80)
print("CREANDO PDF CON VALORES - VERIFICACIÓN DE COORDENADAS")
print("=" * 80)

# Primero, verificar las coordenadas reales del PDF
pdf_original = "pdf digital.pdf"

print(f"\n📄 Analizando PDF original: {pdf_original}")

with pdfplumber.open(pdf_original) as pdf:
    page = pdf.pages[0]
    chars = page.chars
    
    # Buscar los campos específicos para obtener sus coordenadas reales
    texto_completo = ''.join(c['text'] for c in chars)
    
    # Encontrar "Me adeuda la suma de"
    if "Me adeuda la suma de" in texto_completo:
        texto_actual = ""
        for i, char in enumerate(chars):
            texto_actual += char['text']
            if "Me adeuda la suma de" in texto_actual:
                pos = texto_actual.find("Me adeuda la suma de")
                inicio = i - len("Me adeuda la suma de") + 1 + pos
                campo_chars = chars[inicio:inicio + len("Me adeuda la suma de")]
                if campo_chars:
                    y_real = sum(c['top'] for c in campo_chars) / len(campo_chars)
                    x_fin_real = max(c['x1'] for c in campo_chars)
                    print(f"\n✓ 'Me adeuda la suma de' encontrado:")
                    print(f"   Y real (PDF): {y_real:.2f}")
                    print(f"   X fin: {x_fin_real:.2f}")
                    print(f"   Y para ReportLab (841.92 - {y_real:.2f}): {841.92 - y_real:.2f}")
                    break

# Coordenadas ajustadas (probando diferentes valores)
print("\n" + "=" * 80)
print("CREANDO PDF CON MÚLTIPLES VERSIONES PARA PRUEBA")
print("=" * 80)

# Crear un PDF de prueba con texto en diferentes posiciones
packet = io.BytesIO()
can = canvas.Canvas(packet, pagesize=A4)

# Configurar fuente grande y negrita
can.setFont("Helvetica-Bold", 12)
can.setFillColorRGB(1, 0, 0)  # Rojo para visibilidad

# Colocar texto de prueba en diferentes posiciones Y
altura = 841.92
y_positions = [
    480,  # Cerca de "Me adeuda"
    490,  # Cerca de "Valor en Letras"
    640,  # Cerca de "VALOR A PAGAR"
]

for i, y_pdf in enumerate(y_positions, 1):
    y_rl = altura - y_pdf
    can.drawString(160, y_rl, f"PRUEBA {i} - Y_PDF={y_pdf:.0f} Y_RL={y_rl:.0f}")

# Ahora colocar los valores reales
can.setFont("Helvetica-Bold", 11)
can.setFillColor(black)

# Valores
valor_numerico = "$100,000"
valor_letras = "CIEN MIL PESOS M/CTE"

# Intentar diferentes posiciones Y para encontrar la correcta
# Para "Me adeuda la suma de" - probar alrededor de Y=480
y_me_adeuda = altura - 480  # Convertir a sistema ReportLab
can.drawString(158, y_me_adeuda, valor_numerico)

# Para "Valor en Letras" - probar alrededor de Y=490
y_valor_letras = altura - 490
can.drawString(158, y_valor_letras, valor_letras)

# Para "VALOR A PAGAR" - probar alrededor de Y=640
y_valor_pagar = altura - 640
can.drawString(279, y_valor_pagar, valor_numerico)

# También colocar en las coordenadas originales calculadas
can.setFillColorRGB(0, 0, 1)  # Azul para diferenciar
can.drawString(158, 363.97, f"{valor_numerico} (ORIG)")
can.drawString(158, 351.97, f"{valor_letras[:20]} (ORIG)")
can.drawString(279, 206.50, f"{valor_numerico} (ORIG)")

can.save()
packet.seek(0)

# Leer PDF original
reader = PdfReader(pdf_original)
overlay_reader = PdfReader(packet)
overlay_page = overlay_reader.pages[0]

# Fusionar
original_page = reader.pages[0]
original_page.merge_page(overlay_page)

writer = PdfWriter()
writer.add_page(original_page)

pdf_salida = "pdf_ejemplo_con_valores.pdf"
with open(pdf_salida, 'wb') as output_file:
    writer.write(output_file)

print(f"\n✅ PDF creado: {pdf_salida}")
print(f"\n📋 El PDF contiene:")
print(f"   - Texto rojo de prueba en diferentes posiciones Y")
print(f"   - Valores en negro en posiciones ajustadas (Y=480, 490, 640)")
print(f"   - Valores en azul en posiciones originales calculadas")
print(f"\n💡 Abre el PDF y verifica qué valores se ven correctamente.")
print(f"   Esto nos ayudará a ajustar las coordenadas finales.")

