import csv
import re

# Leer la matriz CSV
matriz_datos = {}
with open('MATRIZ_CONSOLIDADA_TODOS_TESTS.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        test = row['Test'].strip()
        pregunta = int(row['NumPregunta'])
        vol = row['Manual'].strip()
        pag = row['Página'].strip()
        key = f"{test}_{pregunta}"
        matriz_datos[key] = f"Manual {vol} pag{pag}"

# Procesar cada test (B, C, D, E, F, G, H)
tests = ['B', 'C', 'D', 'E', 'F', 'G', 'H']

for test_letra in tests:
    filename = f'test perfil {test_letra}.md'
    
    # Leer archivo
    with open(filename, 'r', encoding='utf-8') as f:
        contenido = f.read()
    
    # Procesar línea por línea
    lineas = contenido.split('\n')
    resultado = []
    numero_pregunta = 0
    
    for linea in lineas:
        # Detectar líneas que regresan el contador a 1
        if f'perfil {test_letra}test nº' in linea:
            numero_pregunta = 0
            resultado.append(linea)
        # Detectar líneas de preguntas numeradas
        elif re.match(r'^\d+\. ', linea) and not 'test nº' in linea:
            match = re.match(r'^(\d+)\. (.+)$', linea)
            if match:
                numero_pregunta = int(match.group(1))
                pregunta_texto = match.group(2)
                
                # Limpiar referencias duplicadas si existen
                pregunta_limpia = re.sub(r'\s+Manual Vol\d+ pag\d+\s*Manual Vol\d+ pag\d+', '', pregunta_texto)
                pregunta_limpia = re.sub(r'\s+Manual Vol\d+ pag\d+$', '', pregunta_limpia)
                
                # Buscar referencia en matriz
                key = f"{test_letra}_{numero_pregunta}"
                referencia = matriz_datos.get(key, "")
                
                if referencia:
                    nueva_linea = f"{numero_pregunta}. {pregunta_limpia} {referencia}"
                    resultado.append(nueva_linea)
                else:
                    resultado.append(f"{numero_pregunta}. {pregunta_limpia}")
            else:
                resultado.append(linea)
        else:
            resultado.append(linea)
    
    # Guardar archivo actualizado
    contenido_nuevo = '\n'.join(resultado)
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(contenido_nuevo)
    
    print(f"✓ {filename} actualizado")

print("\nTodos los tests actualizados exitosamente!")
