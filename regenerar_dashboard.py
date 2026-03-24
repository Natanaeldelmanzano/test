#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Generador mejorado de Dashboard con JSON externo
"""

import os
import json
from pathlib import Path

WORKSPACE = r"C:\Users\natan\Desktop\Test MD"

def generar_dashboard_mejorado():
    """Genera un Dashboard que carga datos del JSON externo"""
    
    html_content = '''<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Recuperación de Puntos - Dashboard de Tests</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.0/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            min-height: 100vh;
        }

        .header {
            background: rgba(255, 255, 255, 0.95);
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            border-bottom: 4px solid #667eea;
        }

        .header h1 {
            color: #667eea;
            font-weight: 700;
            margin-bottom: 5px;
        }

        .header-subtitle {
            color: #666;
            font-size: 0.95rem;
            margin-bottom: 10px;
        }

        .header-author {
            color: #999;
            font-size: 0.85rem;
            font-style: italic;
        }

        .container-main {
            display: flex;
            gap: 20px;
            padding: 20px;
            max-width: 1400px;
            margin: 0 auto;
            min-height: calc(100vh - 180px);
        }

        .sidebar {
            flex: 0 0 250px;
            background: rgba(255, 255, 255, 0.95);
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
            height: fit-content;
            position: sticky;
            top: 20px;
        }

        .sidebar h3 {
            color: #667eea;
            font-weight: 700;
            margin-bottom: 20px;
            font-size: 1.1rem;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .perfil-btn {
            width: 100%;
            padding: 12px 15px;
            margin-bottom: 10px;
            border: 2px solid #e0e0e0;
            background: #f8f9fa;
            color: #333;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-weight: 500;
            text-align: left;
        }

        .perfil-btn:hover {
            background: #667eea;
            color: white;
            border-color: #667eea;
            transform: translateX(5px);
        }

        .perfil-btn.active {
            background: #667eea;
            color: white;
            border-color: #667eea;
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
        }

        .main-content {
            flex: 1;
            background: rgba(255, 255, 255, 0.95);
            border-radius: 10px;
            padding: 30px;
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
            overflow-y: auto;
            max-height: calc(100vh - 180px);
        }

        .test-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 30px;
        }

        .test-header h2 {
            font-weight: 700;
            margin-bottom: 5px;
        }

        .test-info {
            font-size: 0.95rem;
            opacity: 0.9;
        }

        .preguntas-container {
            display: grid;
            gap: 20px;
        }

        .pregunta-card {
            border: 2px solid #e0e0e0;
            border-radius: 10px;
            padding: 20px;
            background: #f8f9fa;
            transition: all 0.3s ease;
        }

        .pregunta-card:hover {
            border-color: #667eea;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.15);
        }

        .pregunta-numero {
            display: inline-block;
            background: #667eea;
            color: white;
            width: 35px;
            height: 35px;
            border-radius: 50%;
            text-align: center;
            line-height: 35px;
            font-weight: 700;
            margin-right: 15px;
            flex-shrink: 0;
        }

        .pregunta-texto {
            font-weight: 600;
            color: #333;
            margin-bottom: 15px;
            display: flex;
            align-items: flex-start;
            gap: 10px;
            flex-wrap: wrap;
        }

        .manual-ref {
            background: #fff3cd;
            color: #856404;
            padding: 5px 10px;
            border-radius: 5px;
            font-size: 0.85rem;
            font-weight: 600;
            margin-top: 5px;
        }

        .opciones {
            margin-left: 50px;
            margin-bottom: 15px;
        }

        .opcion {
            padding: 10px 15px;
            margin-bottom: 8px;
            background: white;
            border: 1px solid #ddd;
            border-radius: 6px;
            cursor: pointer;
            transition: all 0.2s ease;
            font-size: 0.95rem;
        }

        .opcion:hover {
            background: #f0f0f0;
            border-color: #667eea;
        }

        .btn-explicacion {
            background: #667eea;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 6px;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .btn-explicacion:hover {
            background: #764ba2;
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
        }

        .modal {
            display: none;
            position: fixed;
            z-index: 1000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            background-color: rgba(0, 0, 0, 0.5);
            animation: fadeIn 0.3s ease;
        }

        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }

        .modal-content {
            background: white;
            margin: 5% auto;
            padding: 0;
            border-radius: 12px;
            width: 90%;
            max-width: 700px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
            animation: slideIn 0.3s ease;
            max-height: 80vh;
            overflow-y: auto;
        }

        @keyframes slideIn {
            from {
                transform: translateY(-50px);
                opacity: 0;
            }
            to {
                transform: translateY(0);
                opacity: 1;
            }
        }

        .modal-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 25px;
            border-radius: 12px 12px 0 0;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .modal-header h2 {
            margin: 0;
            font-weight: 700;
            font-size: 1.3rem;
        }

        .close-btn {
            font-size: 28px;
            font-weight: bold;
            cursor: pointer;
            color: white;
            background: none;
            border: none;
            transition: all 0.2s ease;
        }

        .close-btn:hover {
            transform: rotate(90deg);
        }

        .modal-body {
            padding: 25px;
        }

        .modal-body h3 {
            color: #667eea;
            font-weight: 700;
            margin-top: 20px;
            margin-bottom: 10px;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .modal-body h3:first-child {
            margin-top: 0;
        }

        .manual-location {
            background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
            border-left: 4px solid #667eea;
            padding: 15px;
            border-radius: 6px;
            margin-bottom: 15px;
            font-weight: 600;
            color: #333;
        }

        .explicacion-text {
            background: #f8f9fa;
            padding: 15px;
            border-radius: 6px;
            line-height: 1.6;
            color: #555;
            border-left: 4px solid #28a745;
        }

        .test-tabs {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
            border-bottom: 2px solid #e0e0e0;
            overflow-x: auto;
            padding-bottom: 10px;
        }

        .test-tab {
            padding: 10px 20px;
            border: none;
            background: transparent;
            cursor: pointer;
            font-weight: 600;
            color: #666;
            border-bottom: 3px solid transparent;
            transition: all 0.3s ease;
            white-space: nowrap;
        }

        .test-tab:hover {
            color: #667eea;
        }

        .test-tab.active {
            color: #667eea;
            border-bottom-color: #667eea;
        }

        .footer {
            background: rgba(255, 255, 255, 0.95);
            padding: 20px;
            text-align: center;
            color: #666;
            font-size: 0.9rem;
        }

        .loading {
            text-align: center;
            padding: 40px;
            color: #666;
        }

        .loading-spinner {
            border: 4px solid #f3f3f3;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 20px auto;
        }

        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        .error-message {
            background: #f8d7da;
            color: #721c24;
            padding: 20px;
            border-radius: 8px;
            margin: 20px;
        }

        .stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            margin-bottom: 25px;
        }

        .stat-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
        }

        .stat-card .number {
            font-size: 2rem;
            font-weight: 700;
            display: block;
        }

        .stat-card .label {
            font-size: 0.85rem;
            opacity: 0.9;
        }

        .badge-perfil {
            display: inline-block;
            background: #667eea;
            color: white;
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 0.85rem;
            font-weight: 600;
            margin-bottom: 15px;
        }

        @media (max-width: 768px) {
            .container-main {
                flex-direction: column;
            }

            .sidebar {
                flex: 1;
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(100px, 1fr));
                position: static;
                gap: 10px;
                height: auto;
            }

            .main-content {
                max-height: none;
            }
        }
    </style>
</head>
<body>
    <!-- Header -->
    <div class="header">
        <h1><i class="fas fa-graduation-cap"></i> Recuperación de Puntos</h1>
        <div class="header-subtitle">Dashboard de Tests - Preparación para Examen DGT</div>
        <div class="header-author">
            <i class="fas fa-user-circle"></i> Creado por <strong>Natanael Manzano</strong> | 
            Según estudio de metodología más eficiente respecto a los exámenes reales de la DGT
        </div>
    </div>

    <!-- Main Container -->
    <div class="container-main">
        <!-- Sidebar - Selección de Perfiles -->
        <div class="sidebar">
            <h3><i class="fas fa-layer-group"></i> Perfiles</h3>
            <button class="perfil-btn active" onclick="cambiarPerfil(event, 'A')">Perfil A</button>
            <button class="perfil-btn" onclick="cambiarPerfil(event, 'B')">Perfil B</button>
            <button class="perfil-btn" onclick="cambiarPerfil(event, 'C')">Perfil C</button>
            <button class="perfil-btn" onclick="cambiarPerfil(event, 'D')">Perfil D</button>
            <button class="perfil-btn" onclick="cambiarPerfil(event, 'E')">Perfil E</button>
            <button class="perfil-btn" onclick="cambiarPerfil(event, 'F')">Perfil F</button>
            <button class="perfil-btn" onclick="cambiarPerfil(event, 'G')">Perfil G</button>
            <button class="perfil-btn" onclick="cambiarPerfil(event, 'H')">Perfil H</button>
        </div>

        <!-- Main Content Area -->
        <div class="main-content">
            <div id="contenido-principal">
                <div class="loading">
                    <div class="loading-spinner"></div>
                    <p>Cargando datos...</p>
                </div>
            </div>
        </div>
    </div>

    <!-- Modal para Explicación -->
    <div id="modalExplicacion" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <h2 id="modalTitulo">Explicación de la Pregunta</h2>
                <button class="close-btn" onclick="cerrarModal()">&times;</button>
            </div>
            <div class="modal-body">
                <div class="manual-location" id="manualLocation"></div>
                <h3><i class="fas fa-book"></i> Localización en el Manual</h3>
                <div id="localizacion"></div>
                <h3><i class="fas fa-lightbulb"></i> Explicación</h3>
                <div class="explicacion-text" id="explicacionText"></div>
            </div>
        </div>
    </div>

    <!-- Footer -->
    <div class="footer">
        <p>&copy; 2026 Centro de Reeducación Vial. Programa INCOVIA - Sensibilización y Reeducación Vial.</p>
    </div>

    <script>
        // Variables globales
        let testData = null;
        let perfilActual = 'A';
        let testActual = 0;

        // Cargar JSON al abrir la página
        document.addEventListener('DOMContentLoaded', function() {
            cargarDatos();
        });

        function cargarDatos() {
            console.log('Iniciando carga de datos...');
            
            fetch('datos_tests.json')
                .then(response => {
                    if (!response.ok) {
                        throw new Error(`Error HTTP: ${response.status}`);
                    }
                    return response.json();
                })
                .then(data => {
                    console.log('Datos cargados correctamente:', data);
                    testData = data;
                    renderizarContenido();
                })
                .catch(error => {
                    console.error('Error al cargar datos:', error);
                    document.getElementById('contenido-principal').innerHTML = `
                        <div class="error-message">
                            <h3>Error al cargar los datos</h3>
                            <p>${error.message}</p>
                            <p>Asegúrate de que el archivo "datos_tests.json" esté en la misma carpeta que este Dashboard.</p>
                        </div>
                    `;
                });
        }

        function cambiarPerfil(event, perfil) {
            perfilActual = perfil;
            testActual = 0;
            
            // Actualizar botones activos
            document.querySelectorAll('.perfil-btn').forEach(btn => {
                btn.classList.remove('active');
            });
            event.target.classList.add('active');
            
            renderizarContenido();
        }

        function renderizarContenido() {
            if (!testData) {
                return;
            }

            const perfil = testData[perfilActual];
            const contenedor = document.getElementById('contenido-principal');
            
            if (!perfil || !perfil.tests) {
                contenedor.innerHTML = '<div class="error-message">No hay datos para este perfil</div>';
                return;
            }

            let html = `<div class="badge-perfil">📌 ${perfil.nombre}</div>`;
            
            // Stats
            const totalTests = perfil.tests.length;
            const totalPreguntas = perfil.tests.reduce((acc, t) => acc + (t.preguntas ? t.preguntas.length : 0), 0);
            
            html += `
                <div class="stats">
                    <div class="stat-card">
                        <span class="number">${totalTests}</span>
                        <span class="label">Tests Disponibles</span>
                    </div>
                    <div class="stat-card">
                        <span class="number">${totalPreguntas}</span>
                        <span class="label">Total de Preguntas</span>
                    </div>
                </div>
            `;
            
            // Tabs de tests
            if (perfil.tests.length > 0) {
                html += '<div class="test-tabs">';
                perfil.tests.forEach((test, index) => {
                    if (test && test.preguntas && test.preguntas.length > 0) {
                        const numTest = test.numero || (index + 1);
                        html += `<button class="test-tab ${index === testActual ? 'active' : ''}" onclick="cambiarTest(${index})">
                            Test ${numTest}
                        </button>`;
                    }
                });
                html += '</div>';
            }
            
            // Contenido del test seleccionado
            const testSeleccionado = perfil.tests[testActual];
            
            if (testSeleccionado && testSeleccionado.preguntas && testSeleccionado.preguntas.length > 0) {
                const numTest = testSeleccionado.numero || (testActual + 1);
                
                html += `
                    <div class="test-header">
                        <h2>Test ${numTest} - ${perfil.nombre}</h2>
                        <div class="test-info">
                            <i class="fas fa-list"></i> ${testSeleccionado.preguntas.length} Preguntas | 
                            <i class="fas fa-book"></i> Referencias a Manuales Incluidas
                        </div>
                    </div>
                `;
                
                // Preguntas
                html += '<div class="preguntas-container">';
                testSeleccionado.preguntas.forEach((pregunta, idx) => {
                    if (pregunta) {
                        let opcionesHtml = '';
                        
                        if (pregunta.opciones && pregunta.opciones.length > 0) {
                            pregunta.opciones.forEach((opcion, optIdx) => {
                                const opcionTexto = typeof opcion === 'string' ? opcion : (opcion.texto || '');
                                const letraOpcion = typeof opcion === 'string' ? String.fromCharCode(97 + optIdx) : (opcion.letra || String.fromCharCode(97 + optIdx));
                                opcionesHtml += `<div class="opcion">
                                    <strong>${letraOpcion}</strong>) ${opcionTexto}
                                </div>`;
                            });
                        }
                        
                        const manualRef = pregunta.manual || 'Sin referencia';
                        
                        html += `
                            <div class="pregunta-card">
                                <div class="pregunta-texto">
                                    <span class="pregunta-numero">${pregunta.numero || (idx + 1)}</span>
                                    <div>
                                        <div>${pregunta.texto}</div>
                                        <div class="manual-ref"><i class="fas fa-bookmark"></i> ${manualRef}</div>
                                    </div>
                                </div>
                                <div class="opciones">${opcionesHtml}</div>
                                <button class="btn-explicacion" onclick="mostrarExplicacion('${JSON.stringify(pregunta).replace(/'/g, "\\'")}', false)">
                                    <i class="fas fa-lightbulb"></i> Ver Referencia
                                </button>
                            </div>
                        `;
                    }
                });
                html += '</div>';
            } else {
                html += '<div class="error-message">Este test no tiene preguntas disponibles</div>';
            }
            
            contenedor.innerHTML = html;
            document.querySelector('.main-content').scrollTop = 0;
        }

        function cambiarTest(index) {
            testActual = index;
            
            // Actualizar tabs activos
            document.querySelectorAll('.test-tab').forEach(tab => {
                tab.classList.remove('active');
            });
            document.querySelectorAll('.test-tab')[index].classList.add('active');
            
            renderizarContenido();
        }

        function mostrarExplicacion(preguntaStr) {
            try {
                const pregunta = JSON.parse(preguntaStr);
                const numPregunta = pregunta.numero || 'X';
                const manual = pregunta.manual || 'No especificado';
                
                document.getElementById('modalTitulo').innerHTML = `Pregunta ${numPregunta}`;
                document.getElementById('manualLocation').innerHTML = `
                    <strong><i class="fas fa-map-marker-alt"></i> ${manual}</strong>
                `;
                document.getElementById('localizacion').innerHTML = `
                    <p><strong>Manual:</strong> ${manual}</p>
                `;
                document.getElementById('explicacionText').innerHTML = `
                    <p><strong>Referencia:</strong> Esta pregunta hace referencia a:</p>
                    <p>${manual}</p>
                    <p style="margin-top: 10px; color: #999; font-size: 0.9em;">
                        <em>Para más información, consulta el manual especificado anteriormente.</em>
                    </p>
                `;
                
                document.getElementById('modalExplicacion').style.display = 'block';
                document.body.style.overflow = 'hidden';
            } catch (error) {
                console.error('Error al mostrar explicación:', error);
                alert('Error al mostrar la explicación');
            }
        }

        function cerrarModal() {
            document.getElementById('modalExplicacion').style.display = 'none';
            document.body.style.overflow = 'auto';
        }

        // Cerrar modal al hacer clic fuera
        window.onclick = function(event) {
            const modal = document.getElementById('modalExplicacion');
            if (event.target === modal) {
                cerrarModal();
            }
        }
    </script>
</body>
</html>'''
    
    # Escribir el archivo
    output_file = os.path.join(WORKSPACE, 'Dashboard_Completo.html')
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ Dashboard mejorado generado: {output_file}")
    print(f"✅ El Dashboard cargará datos del JSON externo: datos_tests.json")
    print(f"✅ Más rápido y confiable")

if __name__ == '__main__':
    generar_dashboard_mejorado()
