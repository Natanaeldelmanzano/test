#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import csv
import re
from pathlib import Path

# Leer matriz consolidada
matriz = {}
with open('MATRIZ_CONSOLIDADA_TODOS_TESTS.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row['Test'] == 'A':
            key = int(row['NumPregunta'])
            matriz[key] = (row['Manual'], row['Página'])

# Leer archivo original
with open('test perfil A.md', 'r', encoding='utf-8') as f:
    contenido = f.read()

# Procesar Test nº 2: preguntas 1-30 (corresponden a matriz 31-60)
# Procesar Test nº 3: preguntas 1-30 (corresponden a matriz 61-90)

# Para Test nº 2: Preguntas 31-60 de la matriz
test2_section = re.search(r'perfil Atest nº 2.*?test nº 2\s*\n(.*?)(?=\nperfil Atest nº 3)', contenido, re.DOTALL)
if test2_section:
    test2_content = test2_section.group(1)
    
    # Buscar y reemplazar preguntas numeradas sin referencia
    for i in range(1, 31):
        matrix_num = 30 + i
        if matrix_num in matriz:
            manual, pag = matriz[matrix_num]
            # Buscar patrón "N. Pregunta..." sin referencia
            pattern = f'^{i}\\. ([^\\n]*?)(?!Manual)\\n'
            replacement = f'{i}. {chr(92)}1 Manual {manual} pag{pag}\n'
            test2_content = re.sub(pattern, replacement, test2_content, flags=re.MULTILINE)
    
    contenido = contenido.replace(test2_section.group(1), test2_content)

# Para Test nº 3: Preguntas 61-90 de la matriz (si existen)
test3_section = re.search(r'perfil Atest nº 3.*?test nº 3\s*\n(.*?)(?=\nperfil Atest nº 4|$)', contenido, re.DOTALL)
if test3_section:
    test3_content = test3_section.group(1)
    
    # Buscar y reemplazar preguntas numeradas sin referencia
    test3_lines = test3_content.split('\n')
    q_count = 1
    for i, line in enumerate(test3_lines):
        match = re.match(r'^(\d+)\. ', line)
        if match and q_count <= 30:
            matrix_num = 60 + q_count
            if matrix_num in matriz:
                manual, pag = matriz[matrix_num]
                # Reemplazar la línea
                test3_lines[i] = re.sub(r'^(\d+)\. ([^\n]*)$', f'\\1. \\2 Manual {manual} pag{pag}', line)
            q_count += 1
    
    test3_content = '\n'.join(test3_lines)
    contenido = contenido.replace(test3_section.group(1), test3_content)

# Escribir archivo actualizado
with open('test perfil A.md', 'w', encoding='utf-8') as f:
    f.write(contenido)

print("Archivo completado y guardado: test perfil A.md")
