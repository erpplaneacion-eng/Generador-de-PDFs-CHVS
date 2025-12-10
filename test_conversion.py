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
    return texto_final + ' PESOS M/CTE'

# Pruebas
print("Pruebas de conversión:")
print(f"491,079: {numero_a_letras(491079)}")
print(f"578,626: {numero_a_letras(578626)}")
print(f"69,861: {numero_a_letras(69861)}")
print(f"135,194: {numero_a_letras(135194)}")
print(f"209,584: {numero_a_letras(209584)}")
