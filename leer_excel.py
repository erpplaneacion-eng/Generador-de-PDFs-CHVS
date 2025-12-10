import pandas as pd
import openpyxl

excel_file = "Libro1.xlsx"

print("=" * 80)
print("LEYENDO ARCHIVO EXCEL: Libro1.xlsx")
print("=" * 80)

try:
    # Leer el archivo Excel
    df = pd.read_excel(excel_file)
    
    print(f"\n📊 Información del archivo:")
    print(f"   Filas: {len(df)}")
    print(f"   Columnas: {len(df.columns)}")
    print(f"\n📋 Nombres de columnas:")
    for i, col in enumerate(df.columns, 1):
        print(f"   {i}. {col}")
    
    print(f"\n📝 Primeras 5 filas de datos:")
    print(df.head().to_string())
    
    print(f"\n📝 Últimas 5 filas de datos:")
    print(df.tail().to_string())
    
    # Identificar qué columnas podrían ser los valores que necesitamos
    print(f"\n🔍 Análisis de columnas:")
    for col in df.columns:
        print(f"\n   Columna: '{col}'")
        print(f"   Tipo: {df[col].dtype}")
        print(f"   Valores únicos (primeros 5): {df[col].dropna().head().tolist()}")
    
except Exception as e:
    print(f"\n❌ Error al leer el archivo: {str(e)}")
    import traceback
    traceback.print_exc()

