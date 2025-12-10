import sys
import os

# Intentar importar diferentes bibliotecas de PDF (priorizar pdfplumber)
try:
    import pdfplumber
    PDF_LIB = "pdfplumber"
except ImportError:
    try:
        import PyPDF2
        PDF_LIB = "PyPDF2"
    except ImportError:
        try:
            import pypdf
            PDF_LIB = "pypdf"
        except ImportError:
            PDF_LIB = None

if PDF_LIB is None:
    print("ERROR: No se encontró ninguna biblioteca de PDF instalada.")
    print("Instalando pdfplumber...")
    os.system("pip install pdfplumber")
    try:
        import pdfplumber
        PDF_LIB = "pdfplumber"
    except ImportError:
        print("No se pudo instalar pdfplumber. Intentando con PyPDF2...")
        os.system("pip install PyPDF2")
        try:
            import PyPDF2
            PDF_LIB = "PyPDF2"
        except ImportError:
            print("ERROR: No se pudo instalar ninguna biblioteca de PDF.")
            sys.exit(1)

pdf_file = "pdf digital.pdf"

if not os.path.exists(pdf_file):
    print(f"ERROR: No se encontró el archivo {pdf_file}")
    sys.exit(1)

print(f"Analizando PDF: {pdf_file}")
print(f"Usando biblioteca: {PDF_LIB}")
print("=" * 80)

if PDF_LIB == "pdfplumber":
    import pdfplumber
    
    with pdfplumber.open(pdf_file) as pdf:
        print(f"\nNúmero de páginas: {len(pdf.pages)}")
        print("\n" + "=" * 80)
        
        for page_num, page in enumerate(pdf.pages, 1):
            print(f"\n--- PÁGINA {page_num} ---")
            print(f"Dimensiones: {page.width} x {page.height}")
            
            # Extraer texto
            text = page.extract_text()
            if text:
                print(f"\nTexto extraído ({len(text)} caracteres):")
                print("-" * 80)
                print(text[:2000])  # Primeros 2000 caracteres
                if len(text) > 2000:
                    print(f"... (texto truncado, total: {len(text)} caracteres)")
            
            # Extraer tablas
            tables = page.extract_tables()
            if tables:
                print(f"\nTablas encontradas: {len(tables)}")
                for i, table in enumerate(tables, 1):
                    print(f"\n  Tabla {i}:")
                    print(f"    Filas: {len(table)}")
                    if table:
                        print(f"    Columnas: {len(table[0])}")
                        print(f"    Primera fila (encabezado): {table[0]}")
                        if len(table) > 1:
                            print(f"    Segunda fila (ejemplo): {table[1]}")
            
            # Información de objetos
            chars = page.chars
            if chars:
                print(f"\nCaracteres detectados: {len(chars)}")
                if len(chars) > 0:
                    print(f"  Primeros caracteres: {chars[:5]}")
            
            # Líneas y rectángulos
            lines = page.lines
            rects = page.rects
            if lines:
                print(f"\nLíneas detectadas: {len(lines)}")
            if rects:
                print(f"Rectángulos detectados: {len(rects)}")

elif PDF_LIB == "PyPDF2" or PDF_LIB == "pypdf":
    try:
        file = open(pdf_file, 'rb')
        if PDF_LIB == "PyPDF2":
            pdf_reader = PyPDF2.PdfReader(file)
        else:
            import pypdf
            pdf_reader = pypdf.PdfReader(file)
        
        print(f"\nNúmero de páginas: {len(pdf_reader.pages)}")
        print(f"Información del documento:")
        if pdf_reader.metadata:
            for key, value in pdf_reader.metadata.items():
                print(f"  {key}: {value}")
        
        print("\n" + "=" * 80)
        
        for page_num, page in enumerate(pdf_reader.pages, 1):
            print(f"\n--- PÁGINA {page_num} ---")
            print(f"Dimensiones: {page.mediabox.width} x {page.mediabox.height}")
            
            # Extraer texto
            try:
                text = page.extract_text()
                if text:
                    print(f"\nTexto extraído ({len(text)} caracteres):")
                    print("-" * 80)
                    print(text[:2000])  # Primeros 2000 caracteres
                    if len(text) > 2000:
                        print(f"... (texto truncado, total: {len(text)} caracteres)")
            except Exception as e:
                print(f"Error al extraer texto: {e}")
            
            # Información de recursos
            try:
                if hasattr(page, 'resources') and page.resources:
                    print(f"\nRecursos de la página:")
                    if '/Font' in page.resources:
                        print(f"  Fuentes: {list(page.resources['/Font'].keys())}")
                    if '/XObject' in page.resources:
                        print(f"  Objetos XObject: {list(page.resources['/XObject'].keys())}")
            except Exception as e:
                print(f"Error al leer recursos: {e}")
        
        file.close()
    
    except Exception as e:
        print(f"Error al leer PDF: {e}")
        import traceback
        traceback.print_exc()
        try:
            file.close()
        except:
            pass

print("\n" + "=" * 80)
print("Análisis completado.")

