#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Verificar que Test 3 tenga 30 preguntas con referencias
with open('test perfil A.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Buscar Test nº 3 y Test nº 4
test3_start = 0
test4_start = 0

for i, line in enumerate(lines):
    if 'test nº 3' in line:
        test3_start = i
    if test3_start > 0 and 'test nº 4' in line:
        test4_start = i
        break

# Contar preguntas en Test 3
test3_questions = []
for i in range(test3_start, test4_start if test4_start > 0 else len(lines)):
    line = lines[i].strip()
    if line and line[0].isdigit() and '. ' in line[:5]:
        test3_questions.append(line)

print(f"Test nº 3 tiene {len(test3_questions)} preguntas")
print("\nÚltimas 5 preguntas del Test nº 3:")
for q in test3_questions[-5:]:
    print(q[:100])
