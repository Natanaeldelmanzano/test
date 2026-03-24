#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script para exportar todos los datos a JSON
para uso como data store o integración
"""

import os
import re
import json
from pathlib import Path

WORKSPACE = r"C:\Users\natan\Desktop\Test MD"
PERFILES = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']

class ExtractorJSON:
    def __init__(self, workspace):
        self.workspace = workspace
        self.data = {}
        
    def extraer_archivo(self, perfil):
        """Extrae todas las preguntas de un archivo de perfil"""
        archivo = os.path.join(self.workspace, f'test perfil {perfil}.md')
        
        if not os.path.exists(archivo):
            return None
            
        with open(archivo, 'r', encoding='utf-8') as f:
            content = f.read()
        
        tests = []
        current_test = None
        current_test_num = None
        current_pregunta = None
        current_opciones = []
        
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            line_clean = line.strip()
            
            # Detectar nuevo test
            test_match = re.search(r'test\s+nº\s+(\d+)', line, re.IGNORECASE)
            if test_match:
                # Guardar pregunta anterior
                if current_pregunta:
                    current_pregunta['opciones'] = current_opciones
                    current_test['preguntas'].append(current_pregunta)
                
                # Guardar test anterior
                if current_test:
                    tests.append(current_test)
                
                current_test_num = int(test_match.group(1))
                current_test = {'numero': current_test_num, 'preguntas': []}
                current_pregunta = None
                current_opciones = []
                continue
            
            # Detectar pregunta
            pregunta_match = re.match(r'^(\d+)\.\s+(.*?)\s+(Manual\s+Vol\d+.*?)$', line)
            if pregunta_match and current_test is not None:
                if current_pregunta:
                    current_pregunta['opciones'] = current_opciones
                    current_test['preguntas'].append(current_pregunta)
                
                num_pregunta = int(pregunta_match.group(1))
                texto = pregunta_match.group(2).strip()
                manual = pregunta_match.group(3).strip()
                
                current_pregunta = {
                    'numero': num_pregunta,
                    'texto': texto,
                    'manual': manual,
                    'opciones': []
                }
                current_opciones = []
                continue
            
            # Detectar opción
            if current_pregunta and re.match(r'^[a-z]\)', line_clean):
                opcion_match = re.match(r'([a-z])\)\s+(.*)', line_clean)
                if opcion_match:
                    letra = opcion_match.group(1)
                    texto = opcion_match.group(2).strip()
                    current_opciones.append({
                        'letra': letra,
                        'texto': texto
                    })
        
        # Guardar última pregunta y test
        if current_pregunta:
            current_pregunta['opciones'] = current_opciones
            current_test['preguntas'].append(current_pregunta)
        
        if current_test:
            tests.append(current_test)
        
        return tests
    
    def extraer_todos(self):
        """Extrae todos los datos"""
        for perfil in PERFILES:
            tests = self.extraer_archivo(perfil)
            if tests:
                self.data[perfil] = {
                    'nombre': f'Perfil {perfil}',
                    'tests': tests
                }
        return self.data
    
    def guardar_json(self, output_file):
        """Guarda los datos en JSON"""
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)
        print(f"✅ JSON guardado: {output_file}")

def main():
    extractor = ExtractorJSON(WORKSPACE)
    data = extractor.extraer_todos()
    
    # Guardar JSON
    output_file = os.path.join(WORKSPACE, 'datos_tests.json')
    extractor.guardar_json(output_file)
    
    # Imprimir estadísticas
    total_preguntas = sum(
        len(test['preguntas']) 
        for perfil in data.values() 
        for test in perfil['tests']
    )
    
    print(f"\n📊 Estadísticas:")
    print(f"   - Perfiles: {len(data)}")
    print(f"   - Tests totales: {sum(len(p['tests']) for p in data.values())}")
    print(f"   - Preguntas totales: {total_preguntas}")

if __name__ == '__main__':
    main()
