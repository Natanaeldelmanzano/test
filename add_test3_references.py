#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re

# Mapeo manual de referencias para Test nº 3 basándose en temas
test3_references = {
    1: ("Vol3", "148"),  # Protocolo accidente
    2: ("Vol1", "131"),  # Infracciones atropellos
    3: ("Vol1", "58"),   # Lesiones motocicleta
    4: ("Vol3", "170"),  # Delito temeridad
    5: ("Vol1", "122"),  # Atropello vehículos dos ruedas
    6: ("Vol1", "144"),  # Siniestros conductores mayores
    7: ("Vol1", "52"),   # Lesiones turismo
    8: ("Vol1", "20"),   # ITV - inspección técnica
    9: ("Vol3", "166"),  # Regulaciones Ley Tráfico
    10: ("Vol3", "160"), # Hora de oro - mortalidad
    11: ("Vol3", "148"), # Mover accidentados - protocolo
    12: ("Vol3", "166"), # Circulación punto de vista social
    13: ("Vol1", "29"),  # Momentos del día accidentes
    14: ("Vol1", "55"),  # Zonas lesiones graves
    15: ("Vol1", "28"),  # Tipo de vía riesgo
    16: ("Vol1", "99"),  # Principio seguridad
    17: ("Vol1", "122"), # Personas discapacitadas grupo riesgo
    18: ("Vol1", "122"), # Grupos de riesgo características
    19: ("Vol1", "52"),  # Efecto submarino lesiones
    20: ("Vol1", "52"),  # Colisiones laterales
    21: ("Vol1", "25"),  # Incidentes en tráfico
    22: ("Vol1", "17"),  # Accidentes de tráfico problema salud
    23: ("Vol1", "59"),  # Cinturón de seguridad lesiones
    24: ("Vol3", "148"), # Protocolo accidente chaleco
    25: ("Vol1", "25"),  # Motocicletas accidentalidad
    26: ("Vol3", "160"), # e-Call dispositivo emergencia
    27: ("Vol1", "55"),  # Lesiones peatones atropellados
    28: ("Vol1", "52"),  # Vuelco gravedad lesiones
    29: ("Vol1", "29"),  # Accidentes jóvenes, causa muerte
    30: ("Vol3", "170"), # Responsabilidades conducción
}

# Leer archivo
with open('test perfil A.md', 'r', encoding='utf-8') as f:
    contenido = f.read()

# Buscar la sección de Test nº 3
match = re.search(r'(perfil Atest nº 3.*?test nº 3\s*\n)(.*?)(?=\nperfil Atest nº 4|$)', contenido, re.DOTALL)
if match:
    header = match.group(1)
    test3_content = match.group(2)
    
    # Procesar cada pregunta
    lines = test3_content.split('\n')
    q_count = 1
    processed_lines = []
    
    for line in lines:
        # Buscar líneas que empiezan con número de pregunta
        match_q = re.match(r'^(\d+)\. ([^\n]*)$', line)
        if match_q and q_count <= 30:
            q_num = int(match_q.group(1))
            q_text = match_q.group(2).strip()
            
            # Si esta pregunta tiene referencia asignada, agregar
            if q_num in test3_references:
                manual, pag = test3_references[q_num]
                new_line = f'{q_num}. {q_text} Manual {manual} pag{pag}'
                processed_lines.append(new_line)
            else:
                processed_lines.append(line)
            q_count += 1
        else:
            processed_lines.append(line)
    
    # Reconstruir contenido
    new_test3_content = '\n'.join(processed_lines)
    
    # Reemplazar en contenido original
    original_section = match.group(0)
    new_section = header + new_test3_content
    
    contenido = contenido.replace(original_section, new_section)

# Guardar archivo
with open('test perfil A.md', 'w', encoding='utf-8') as f:
    f.write(contenido)

print("Test nº 3 actualizado con referencias temáticas")
