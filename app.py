import streamlit as st
import pandas as pd
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import black
from PyPDF2 import PdfReader, PdfWriter
import io
import os
from pathlib import Path

# Configuración de la página
st.set_page_config(
    page_title="Generador de PDFs CHVS",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado para una interfaz más atractiva
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
        border-radius: 5px;
        padding: 0.5rem 1rem;
    }
    .stButton>button:hover {
        background-color: #45a049;
    }
    .info-box {
        padding: 1rem;
        border-radius: 5px;
        background-color: #f0f2f6;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Título principal
st.markdown('<h1 class="main-header">📄 Generador de PDFs CHVS</h1>', unsafe_allow_html=True)

# Función para convertir número a letras (copiada del script original)
def numero_a_letras(numero):
    """Convierte un número a letras en español"""
    unidades = ['', 'UNO', 'DOS', 'TRES', 'CUATRO', 'CINCO', 'SEIS', 'SIETE', 'OCHO', 'NUEVE']
    decenas = ['', '', 'VEINTE', 'TREINTA', 'CUARENTA', 'CINCUENTA', 'SESENTA', 'SETENTA', 'OCHENTA', 'NOVENTA']
    especiales = ['DIEZ', 'ONCE', 'DOCE', 'TRECE', 'CATORCE', 'QUINCE', 'DIECISÉIS', 'DIECISIETE', 'DIECIOCHO', 'DIECINUEVE']
    centenas = ['', 'CIENTO', 'DOSCIENTOS', 'TRESCIENTOS', 'CUATROCIENTOS', 'QUINIENTOS', 'SEISCIENTOS', 'SETECIENTOS', 'OCHOCIENTOS', 'NOVECIENTOS']
    
    if numero == 0:
        return 'CERO'
    
    def convertir_tres_digitos(num, es_miles=False):
        if num == 0:
            return ''
        if num == 100:
            return 'CIEN'
        
        resultado = []
        num_str = str(num).zfill(3)
        
        centena = int(num_str[0])
        if centena > 0:
            if centena == 1 and int(num_str[1:]) == 0:
                resultado.append('CIEN')
                return ' '.join(resultado)
            else:
                resultado.append(centenas[centena])
        
        resto = int(num_str[1:])
        if resto > 0:
            if resto < 10:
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
                    if es_miles and unidad == 1:
                        resultado.append(decenas[decena] + ' Y UN')
                    else:
                        resultado.append(decenas[decena] + ' Y ' + unidades[unidad])
        
        return ' '.join(resultado)
    
    numero_int = int(numero)
    resultado = []
    
    if numero_int >= 1000:
        miles = numero_int // 1000
        resto = numero_int % 1000
        
        if miles == 1:
            resultado.append('MIL')
        else:
            texto_miles = convertir_tres_digitos(miles, es_miles=True)
            if texto_miles:
                resultado.append(texto_miles + ' MIL')
        
        if resto > 0:
            texto_resto = convertir_tres_digitos(resto, es_miles=False)
            if texto_resto:
                resultado.append(texto_resto)
    else:
        texto = convertir_tres_digitos(numero_int, es_miles=False)
        if texto:
            resultado.append(texto)
    
    texto_final = ' '.join(resultado)
    if not texto_final:
        texto_final = 'CERO'
    return texto_final + ' PESOS M/CTE'

# Inicializar variables de sesión para coordenadas
if 'coordenadas' not in st.session_state:
    st.session_state.coordenadas = {
        'me_adeuda': {'x': 158.42 + 105 + 70, 'y': 471.11 - 12 - 6 - 6 + 4 + 4 + 12 + 6 - 24 - 6 - 12 + 6},
        'valor_letras': {'x': 218.42 - 35 - 105 + 70 + 21 + 21 - 7, 'y': 461.97 - 12 - 6 - 6 + 4 + 6 - 24 - 6},
        'valor_pagar': {'x': 389.47 + 28 + 28 + 14 + 14 + 14 + 14, 'y': 376.50 - 12 - 12 - 6 + 3 + 4 - 12 - 6 - 24},
    }

# Inicializar campos personalizados
if 'campos_personalizados' not in st.session_state:
    st.session_state.campos_personalizados = []

# Sidebar para configuración
with st.sidebar:
    st.header("⚙️ Configuración")
    
    # Selector de modo
    modo = st.radio(
        "Modo de trabajo:",
        ["📝 Hoja en Blanco (Foliar)", "📄 PDF Escaneado", "⚙️ Modo Personalizado"],
        help="Hoja en Blanco: Crea PDFs en blanco con solo los valores. PDF Escaneado: Usa una plantilla PDF como base. Modo Personalizado: Define tus propios campos y columnas."
    )
    
    if modo == "📝 Hoja en Blanco (Foliar)":
        st.info("📝 Crea PDFs en blanco con solo los 3 campos de valores.")
    elif modo == "📄 PDF Escaneado":
        st.info("📄 Usa una plantilla PDF como base y coloca los valores encima.")
    else:
        st.info("⚙️ Define tus propios campos, selecciona columnas del Excel y ajusta coordenadas.")
    
    st.divider()
    
    # Mostrar controles según el modo
    if modo == "⚙️ Modo Personalizado":
        st.subheader("📋 Configuración de Campos")
        
        # Agregar nuevo campo
        if st.button("➕ Agregar Campo", use_container_width=True):
            nuevo_campo = {
                'id': len(st.session_state.campos_personalizados),
                'nombre': f"Campo {len(st.session_state.campos_personalizados) + 1}",
                'columna': None,
                'tipo': 'texto',
                'x': 100.0,
                'y': 400.0,
                'fuente_tamaño': 11
            }
            st.session_state.campos_personalizados.append(nuevo_campo)
            st.rerun()
        
        # Mostrar campos existentes
        if len(st.session_state.campos_personalizados) > 0:
            st.divider()
            for idx, campo in enumerate(st.session_state.campos_personalizados):
                with st.expander(f"📝 {campo['nombre']}", expanded=True):
                    # Nombre del campo
                    campo['nombre'] = st.text_input(
                        "Nombre del campo:",
                        value=campo['nombre'],
                        key=f"nombre_{idx}"
                    )
                    
                    # Tipo de dato
                    campo['tipo'] = st.selectbox(
                        "Tipo de dato:",
                        ['texto', 'número', 'número a letras', 'moneda'],
                        index=['texto', 'número', 'número a letras', 'moneda'].index(campo['tipo']),
                        key=f"tipo_{idx}"
                    )
                    
                    # Coordenadas
                    col_x, col_y = st.columns(2)
                    with col_x:
                        campo['x'] = st.number_input(
                            "Coordenada X:",
                            value=float(campo['x']),
                            step=1.0,
                            key=f"x_{idx}"
                        )
                    with col_y:
                        campo['y'] = st.number_input(
                            "Coordenada Y:",
                            value=float(campo['y']),
                            step=1.0,
                            key=f"y_{idx}"
                        )
                    
                    # Tamaño de fuente
                    campo['fuente_tamaño'] = st.slider(
                        "Tamaño de fuente:",
                        min_value=6,
                        max_value=20,
                        value=int(campo['fuente_tamaño']),
                        key=f"fuente_{idx}"
                    )
                    
                    # Botón para eliminar
                    if st.button("🗑️ Eliminar", key=f"eliminar_{idx}", use_container_width=True):
                        st.session_state.campos_personalizados.pop(idx)
                        st.rerun()
        
        if len(st.session_state.campos_personalizados) == 0:
            st.info("👆 Haz clic en 'Agregar Campo' para comenzar")
    
    else:
        # Modos estándar: mostrar controles de coordenadas
        st.subheader("📐 Ajuste de Coordenadas")
        
        # Controles para cada campo
        campos_info = {
            "Me adeuda la suma de": {
                "key": "me_adeuda",
                "icon": "💰"
            },
            "Valor en Letras": {
                "key": "valor_letras",
                "icon": "📝"
            },
            "VALOR A PAGAR": {
                "key": "valor_pagar",
                "icon": "💵"
            }
        }
        
        for nombre_campo, info in campos_info.items():
            st.markdown(f"### {info['icon']} {nombre_campo}")
            campo_key = info['key']
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("⬆️", key=f"up_{campo_key}", help="Subir"):
                    st.session_state.coordenadas[campo_key]['y'] += 6
                    st.rerun()
                
                if st.button("⬇️", key=f"down_{campo_key}", help="Bajar"):
                    st.session_state.coordenadas[campo_key]['y'] -= 6
                    st.rerun()
            
            with col2:
                if st.button("⬅️", key=f"left_{campo_key}", help="Izquierda"):
                    st.session_state.coordenadas[campo_key]['x'] -= 7
                    st.rerun()
                
                if st.button("➡️", key=f"right_{campo_key}", help="Derecha"):
                    st.session_state.coordenadas[campo_key]['x'] += 7
                    st.rerun()
            
            # Mostrar coordenadas actuales
            st.caption(f"X: {st.session_state.coordenadas[campo_key]['x']:.2f} | Y: {st.session_state.coordenadas[campo_key]['y']:.2f}")
            st.divider()
        
        # Botón para resetear coordenadas
        if st.button("🔄 Resetear Todas las Coordenadas", type="secondary", use_container_width=True):
            st.session_state.coordenadas = {
                'me_adeuda': {'x': 158.42 + 105 + 70, 'y': 471.11 - 12 - 6 - 6 + 4 + 4 + 12 + 6 - 24 - 6 - 12 + 6},
                'valor_letras': {'x': 218.42 - 35 - 105 + 70 + 21 + 21 - 7, 'y': 461.97 - 12 - 6 - 6 + 4 + 6 - 24 - 6},
                'valor_pagar': {'x': 389.47 + 28 + 28 + 14 + 14 + 14 + 14, 'y': 376.50 - 12 - 12 - 6 + 3 + 4 - 12 - 6 - 24},
            }
            st.rerun()

# Área principal
col1, col2 = st.columns(2)

with col1:
    st.subheader("📤 Cargar Archivos")
    
    # Cargar Excel
    excel_file = st.file_uploader(
        "Cargar archivo Excel (.xlsx)",
        type=['xlsx'],
        help="Archivo Excel con columnas: Nombre, Cedula, Valor a Pagar"
    )
    
    # Cargar PDF (si modo escaneado o personalizado)
    pdf_file = None
    if modo == "📄 PDF Escaneado" or modo == "⚙️ Modo Personalizado":
        pdf_file = st.file_uploader(
            "Cargar PDF (.pdf)",
            type=['pdf'],
            help="PDF plantilla (opcional en modo personalizado)"
        )

with col2:
    st.subheader("ℹ️ Información de Archivos")
    
    if excel_file is not None:
        try:
            df = pd.read_excel(excel_file)
            st.success(f"✅ Excel cargado correctamente")
            st.metric("Total de registros", len(df))
            st.write(f"**Columnas encontradas:**")
            for col in df.columns:
                st.write(f"- {col}")
            
            # Mostrar vista previa
            with st.expander("👁️ Vista previa de datos (primeras 5 filas)"):
                st.dataframe(df.head(), use_container_width=True)
        except Exception as e:
            st.error(f"❌ Error al leer Excel: {str(e)}")
            df = None
    else:
        st.info("📋 Esperando archivo Excel...\n\nEl archivo debe contener las columnas:\n- Nombre\n- Cedula\n- Valor a Pagar")
        df = None
    
    if modo == "📄 PDF Escaneado" or modo == "⚙️ Modo Personalizado":
        if pdf_file is not None:
            try:
                pdf_file.seek(0)  # Resetear posición
                reader = PdfReader(pdf_file)
                st.success(f"✅ PDF cargado: {len(reader.pages)} páginas")
                if df is not None:
                    if len(reader.pages) < len(df):
                        st.warning(f"⚠️ El PDF tiene {len(reader.pages)} páginas pero hay {len(df)} registros. Se repetirá la última página si es necesario.")
                    elif len(reader.pages) > len(df):
                        st.info(f"ℹ️ El PDF tiene {len(reader.pages)} páginas. Se usarán las primeras {len(df)} páginas.")
            except Exception as e:
                st.error(f"❌ Error al leer PDF: {str(e)}")
        else:
            if modo == "📄 PDF Escaneado":
                st.info("📄 Esperando archivo PDF...")
            else:
                st.info("📄 PDF opcional. Si no se carga, se creará hoja en blanco.")
    
    # Mostrar columnas disponibles para modo personalizado
    if modo == "⚙️ Modo Personalizado" and df is not None:
        st.divider()
        st.subheader("📊 Columnas Disponibles en Excel")
        st.write("Selecciona las columnas para cada campo en la barra lateral.")
        st.dataframe(df.head(3), use_container_width=True)
        
        # Actualizar campos personalizados con selección de columnas
        if len(st.session_state.campos_personalizados) > 0:
            st.divider()
            st.subheader("🔗 Asignar Columnas a Campos")
            columnas_disponibles = [''] + list(df.columns)
            
            for idx, campo in enumerate(st.session_state.campos_personalizados):
                campo['columna'] = st.selectbox(
                    f"Columna para '{campo['nombre']}':",
                    columnas_disponibles,
                    index=columnas_disponibles.index(campo.get('columna', '')) if campo.get('columna') in columnas_disponibles else 0,
                    key=f"columna_{idx}"
                )

# Procesar y generar PDF
if st.button("🚀 Generar PDF", type="primary", use_container_width=True):
    if df is None:
        st.error("❌ Por favor, carga el archivo Excel primero")
    elif modo == "📄 PDF Escaneado" and pdf_file is None:
        st.error("❌ Por favor, carga el archivo PDF primero")
    elif modo == "⚙️ Modo Personalizado":
        if len(st.session_state.campos_personalizados) == 0:
            st.error("❌ Por favor, agrega al menos un campo en la barra lateral")
        else:
            # Verificar que todos los campos tengan columna asignada
            campos_sin_columna = [c['nombre'] for c in st.session_state.campos_personalizados if not c.get('columna')]
            if campos_sin_columna:
                st.error(f"❌ Los siguientes campos no tienen columna asignada: {', '.join(campos_sin_columna)}")
            else:
                # Continuar con la generación - el código continúa abajo
                pass
    
    # Generar PDF si todas las validaciones pasaron
    if (df is not None and 
        (modo != "📄 PDF Escaneado" or pdf_file is not None) and
        (modo != "⚙️ Modo Personalizado" or 
         (len(st.session_state.campos_personalizados) > 0 and 
          all(c.get('columna') for c in st.session_state.campos_personalizados)))):
        with st.spinner("Generando PDF... Esto puede tomar unos momentos..."):
            try:
                # Crear PDF
                writer = PdfWriter()
                
                # Leer PDF plantilla si es modo escaneado o personalizado con PDF
                reader_plantilla = None
                total_paginas_plantilla = 0
                if modo == "📄 PDF Escaneado" or (modo == "⚙️ Modo Personalizado" and pdf_file is not None):
                    pdf_file.seek(0)  # Resetear posición del archivo
                    reader_plantilla = PdfReader(pdf_file)
                    total_paginas_plantilla = len(reader_plantilla.pages)
                
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                for idx, row in df.iterrows():
                    # Obtener página base si es modo escaneado o personalizado con PDF
                    if modo == "📄 PDF Escaneado" or (modo == "⚙️ Modo Personalizado" and pdf_file is not None):
                        pagina_idx = min(idx, total_paginas_plantilla - 1)
                        pagina_base = reader_plantilla.pages[pagina_idx]
                    
                    # Crear overlay con valores
                    packet = io.BytesIO()
                    can = canvas.Canvas(packet, pagesize=A4)
                    can.setFont("Helvetica-Bold", 11)
                    can.setFillColor(black)
                    
                    if modo == "⚙️ Modo Personalizado":
                        # Modo personalizado: usar campos definidos por el usuario
                        for campo in st.session_state.campos_personalizados:
                            columna = campo.get('columna')
                            if columna and columna in df.columns:
                                valor = row[columna]
                                
                                # Formatear según el tipo
                                if campo['tipo'] == 'texto':
                                    texto = str(valor) if pd.notna(valor) else ''
                                elif campo['tipo'] == 'número':
                                    try:
                                        num = float(valor) if pd.notna(valor) else 0
                                        texto = f"{num:,.0f}"
                                    except:
                                        texto = str(valor) if pd.notna(valor) else ''
                                elif campo['tipo'] == 'moneda':
                                    try:
                                        num = float(valor) if pd.notna(valor) else 0
                                        texto = f"${num:,.0f}"
                                    except:
                                        texto = str(valor) if pd.notna(valor) else ''
                                elif campo['tipo'] == 'número a letras':
                                    try:
                                        num = int(float(valor)) if pd.notna(valor) else 0
                                        texto = numero_a_letras(num)
                                        if len(texto) > 80:
                                            texto = texto[:77] + "..."
                                    except:
                                        texto = str(valor) if pd.notna(valor) else ''
                                else:
                                    texto = str(valor) if pd.notna(valor) else ''
                                
                                # Colocar texto en las coordenadas especificadas
                                can.setFont("Helvetica-Bold", campo['fuente_tamaño'])
                                can.drawString(campo['x'], campo['y'], texto)
                    else:
                        # Modos estándar: usar los 3 campos predefinidos
                        valor_pagar = row['Valor a Pagar']
                        nombre = row['Nombre']
                        
                        # Formatear valores
                        valor_numerico = f"${valor_pagar:,}"
                        valor_letras = numero_a_letras(valor_pagar)
                        
                        if len(valor_letras) > 80:
                            valor_letras = valor_letras[:77] + "..."
                        
                        # Colocar los 3 campos
                        can.drawString(
                            st.session_state.coordenadas['me_adeuda']['x'],
                            st.session_state.coordenadas['me_adeuda']['y'],
                            valor_numerico
                        )
                        
                        can.setFont("Helvetica-Bold", 9)
                        can.drawString(
                            st.session_state.coordenadas['valor_letras']['x'],
                            st.session_state.coordenadas['valor_letras']['y'],
                            valor_letras
                        )
                        
                        can.setFont("Helvetica-Bold", 11)
                        can.drawString(
                            st.session_state.coordenadas['valor_pagar']['x'],
                            st.session_state.coordenadas['valor_pagar']['y'],
                            valor_numerico
                        )
                    
                    can.save()
                    packet.seek(0)
                    
                    overlay_reader = PdfReader(packet)
                    overlay_page = overlay_reader.pages[0]
                    
                    # Fusionar o crear página según el modo
                    if modo == "📄 PDF Escaneado" or (modo == "⚙️ Modo Personalizado" and pdf_file is not None):
                        # Modo escaneado/personalizado con PDF: fusionar overlay con página de plantilla
                        pagina_base.merge_page(overlay_page)
                        writer.add_page(pagina_base)
                    else:
                        # Modo hoja en blanco/personalizado sin PDF: solo usar el overlay
                        writer.add_page(overlay_page)
                    
                    # Actualizar progreso
                    progress = (idx + 1) / len(df)
                    progress_bar.progress(progress)
                    nombre_display = row.get('Nombre', f'Registro {idx + 1}') if 'Nombre' in df.columns else f'Registro {idx + 1}'
                    status_text.text(f"Procesando página {idx + 1}/{len(df)}: {str(nombre_display)[:30]}...")
                
                # Guardar PDF
                output = io.BytesIO()
                writer.write(output)
                output.seek(0)
                
                st.success(f"✅ PDF generado exitosamente con {len(df)} páginas")
                
                # Botón de descarga
                st.download_button(
                    label="📥 Descargar PDF",
                    data=output.getvalue(),
                    file_name="pdf_multiple_paginas.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
                
                progress_bar.empty()
                status_text.empty()
                
            except Exception as e:
                st.error(f"❌ Error al generar PDF: {str(e)}")
                import traceback
                st.code(traceback.format_exc())

# Información adicional
with st.expander("ℹ️ Información sobre la aplicación"):
    st.markdown("""
    ### Características:
    - ✅ Carga de archivos Excel y PDF
    - ✅ Ajuste de coordenadas en tiempo real
    - ✅ Tres modos de trabajo:
      - **Hoja en Blanco**: Crea PDFs en blanco con solo los valores (para foliar)
      - **PDF Escaneado**: Usa una plantilla PDF como base y coloca los valores encima
      - **Modo Personalizado**: Define tus propios campos, selecciona columnas del Excel y ajusta coordenadas
    - ✅ Vista previa de coordenadas actuales
    - ✅ Generación de PDFs múltiples automática
    
    ### Instrucciones:
    
    **Modos Estándar (Hoja en Blanco / PDF Escaneado):**
    1. Selecciona el modo de trabajo
    2. Carga el archivo Excel con las columnas: **Nombre**, **Cedula**, **Valor a Pagar**
    3. Si usas modo PDF Escaneado, carga también el PDF plantilla
    4. Ajusta las coordenadas de los 3 campos usando los botones en la barra lateral
    5. Haz clic en "Generar PDF"
    6. Descarga el PDF generado
    
    **Modo Personalizado:**
    1. Selecciona "Modo Personalizado"
    2. Carga el archivo Excel (cualquier estructura)
    3. En la barra lateral, haz clic en "Agregar Campo" para crear campos personalizados
    4. Para cada campo:
       - Define el nombre del campo
       - Selecciona el tipo de dato (texto, número, moneda, número a letras)
       - Ajusta las coordenadas X, Y
       - Selecciona el tamaño de fuente
       - Asigna una columna del Excel
    5. El PDF es opcional (si no se carga, se creará hoja en blanco)
    6. Haz clic en "Generar PDF"
    7. Descarga el PDF generado
    
    ### Campos generados:
    - **Me adeuda la suma de**: Muestra el valor numérico formateado (ej: $100,000)
    - **Valor en Letras**: Muestra el valor convertido a letras en español (ej: CIEN MIL PESOS M/CTE)
    - **VALOR A PAGAR**: Muestra el valor numérico formateado
    
    ### Ajuste de coordenadas:
    - Usa los botones ⬆️ ⬇️ ⬅️ ➡️ para mover cada campo
    - Cada clic mueve el campo: 6 puntos verticalmente, 7 puntos horizontalmente
    - Las coordenadas se actualizan en tiempo real
    - Puedes resetear todas las coordenadas a los valores predeterminados
    """)

