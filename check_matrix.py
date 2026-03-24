#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import csv

# Contar preguntas del Test A en la matriz
count = 0
max_num = 0
with open('MATRIZ_CONSOLIDADA_TODOS_TESTS.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row['Test'] == 'A':
            count += 1
            max_num = max(max_num, int(row['NumPregunta']))

print(f"Total preguntas Test A en matriz: {count}")
print(f"Número máximo: {max_num}")

# Mostrar qué números faltan si hay huecos
with open('MATRIZ_CONSOLIDADA_TODOS_TESTS.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    test_a_nums = set()
    for row in reader:
        if row['Test'] == 'A':
            test_a_nums.add(int(row['NumPregunta']))

print(f"Números en Test A: {sorted(test_a_nums)}")
if len(test_a_nums) != max(test_a_nums):
    missing = set(range(1, max(test_a_nums)+1)) - test_a_nums
    print(f"Números faltantes: {sorted(missing)}")
