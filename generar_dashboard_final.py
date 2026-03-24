#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Generador de Dashboard mejorado con botones funcionales
"""

import os

WORKSPACE = r"C:\Users\natan\Desktop\Test MD"

def generar_dashboard_final():
    """Genera Dashboard completamente funcional"""
    
    html = '''<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Recuperación de Puntos - Dashboard de Tests</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.0/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; min-height: 100vh; }
        .header { background: rgba(255, 255, 255, 0.95); padding: 20px; box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1); border-bottom: 4px solid #667eea; }
        .header h1 { color: #667eea; font-weight: 700; margin-bottom: 5px; }
        .header-subtitle { color: #666; font-size: 0.95rem; margin-bottom: 10px; }
        .header-author { color: #999; font-size: 0.85rem; font-style: italic; }
        .container-main { display: flex; gap: 20px; padding: 20px; max-width: 1400px; margin: 0 auto; min-height: calc(100vh - 180px); }
        .sidebar { flex: 0 0 250px; background: rgba(255, 255, 255, 0.95); border-radius: 10px; padding: 20px; box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12); height: fit-content; position: sticky; top: 20px; }
        .sidebar h3 { color: #667eea; font-weight: 700; margin-bottom: 20px; font-size: 1.1rem; display: flex; align-items: center; gap: 10px; }
        .perfil-btn { width: 100%; padding: 12px 15px; margin-bottom: 10px; border: 2px solid #e0e0e0; background: #f8f9fa; color: #333; border-radius: 8px; cursor: pointer; transition: all 0.3s ease; font-weight: 500; }
        .perfil-btn:hover { background: #667eea; color: white; border-color: #667eea; transform: translateX(5px); }
        .perfil-btn.active { background: #667eea; color: white; border-color: #667eea; box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4); }
        .main-content { flex: 1; background: rgba(255, 255, 255, 0.95); border-radius: 10px; padding: 30px; box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12); overflow-y: auto; max-height: calc(100vh - 180px); }
        .test-header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; margin-bottom: 30px; }
        .test-header h2 { font-weight: 700; margin-bottom: 5px; }
        .test-info { font-size: 0.95rem; opacity: 0.9; }
        .preguntas-container { display: grid; gap: 20px; }
        .pregunta-card { border: 2px solid #e0e0e0; border-radius: 10px; padding: 20px; background: #f8f9fa; transition: all 0.3s ease; }
        .pregunta-card:hover { border-color: #667eea; box-shadow: 0 4px 15px rgba(102, 126, 234, 0.15); }
        .pregunta-numero { display: inline-block; background: #667eea; color: white; width: 35px; height: 35px; border-radius: 50%; text-align: center; line-height: 35px; font-weight: 700; margin-right: 15px; flex-shrink: 0; }
        .pregunta-texto { font-weight: 600; color: #333; margin-bottom: 15px; display: flex; align-items: flex-start; gap: 10px; flex-wrap: wrap; }
        .manual-ref { background: #fff3cd; color: #856404; padding: 5px 10px; border-radius: 5px; font-size: 0.85rem; font-weight: 600; margin-top: 5px; }
        .opciones { margin-left: 50px; margin-bottom: 15px; }
        .opcion { padding: 10px 15px; margin-bottom: 8px; background: white; border: 1px solid #ddd; border-radius: 6px; font-size: 0.95rem; }
        .btn-explicacion { background: #667eea; color: white; border: none; padding: 10px 20px; border-radius: 6px; cursor: pointer; font-weight: 600; transition: all 0.3s ease; display: flex; align-items: center; gap: 8px; }
        .btn-explicacion:hover { background: #764ba2; transform: translateY(-2px); box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4); }
        .modal { display: none; position: fixed; z-index: 1000; left: 0; top: 0; width: 100%; height: 100%; background-color: rgba(0, 0, 0, 0.5); animation: fadeIn 0.3s ease; }
        @keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }
        .modal-content { background: white; margin: 5% auto; padding: 0; border-radius: 12px; width: 90%; max-width: 700px; box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3); animation: slideIn 0.3s ease; max-height: 80vh; overflow-y: auto; }
        @keyframes slideIn { from { transform: translateY(-50px); opacity: 0; } to { transform: translateY(0); opacity: 1; } }
        .modal-header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 25px; border-radius: 12px 12px 0 0; display: flex; justify-content: space-between; align-items: center; }
        .modal-header h2 { margin: 0; font-weight: 700; font-size: 1.3rem; }
        .close-btn { font-size: 28px; font-weight: bold; cursor: pointer; color: white; background: none; border: none; transition: all 0.2s ease; }
        .close-btn:hover { transform: rotate(90deg); }
        .modal-body { padding: 25px; }
        .modal-body h3 { color: #667eea; font-weight: 700; margin-top: 20px; margin-bottom: 10px; display: flex; align-items: center; gap: 10px; }
        .modal-body h3:first-child { margin-top: 0; }
        .manual-location { background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%); border-left: 4px solid #667eea; padding: 15px; border-radius: 6px; margin-bottom: 15px; font-weight: 600; color: #333; }
        .explicacion-text { background: #f8f9fa; padding: 15px; border-radius: 6px; line-height: 1.6; color: #555; border-left: 4px solid #28a745; }
        .test-tabs { display: flex; gap: 10px; margin-bottom: 20px; border-bottom: 2px solid #e0e0e0; overflow-x: auto; padding-bottom: 10px; }
        .test-tab { padding: 10px 20px; border: none; background: transparent; cursor: pointer; font-weight: 600; color: #666; border-bottom: 3px solid transparent; transition: all 0.3s ease; white-space: nowrap; }
        .test-tab:hover { color: #667eea; }
        .test-tab.active { color: #667eea; border-bottom-color: #667eea; }
        .footer { background: rgba(255, 255, 255, 0.95); padding: 20px; text-align: center; color: #666; font-size: 0.9rem; }
        .loading { text-align: center; padding: 40px; color: #666; }
        .loading-spinner { border: 4px solid #f3f3f3; border-top: 4px solid #667eea; border-radius: 50%; width: 40px; height: 40px; animation: spin 1s linear infinite; margin: 20px auto; }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
        .error-message { background: #f8d7da; color: #721c24; padding: 20px; border-radius: 8px; margin: 20px; }
        .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 15px; margin-bottom: 25px; }
        .stat-card { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; text-align: center; }
        .stat-card .number { font-size: 2rem; font-weight: 700; display: block; }
        .stat-card .label { font-size: 0.85rem; opacity: 0.9; }
        .badge-perfil { display: inline-block; background: #667eea; color: white; padding: 5px 12px; border-radius: 20px; font-size: 0.85rem; font-weight: 600; margin-bottom: 15px; }
        @media (max-width: 768px) {
            .container-main { flex-direction: column; }
            .sidebar { flex: 1; display: grid; grid-template-columns: repeat(auto-fit, minmax(100px, 1fr)); position: static; gap: 10px; height: auto; }
            .main-content { max-height: none; }
        }
    </style>
</head>
<body>
    <div class="header">
        <h1><i class="fas fa-graduation-cap"></i> Recuperación de Puntos</h1>
        <div class="header-subtitle">Dashboard de Tests - Preparación para Examen DGT</div>
        <div class="header-author">
            <i class="fas fa-user-circle"></i> Creado por <strong>Natanael Manzano</strong> | 
            Según estudio de metodología más eficiente respecto a los exámenes reales de la DGT
        </div>
    </div>

    <div class="container-main">
        <div class="sidebar">
            <h3><i class="fas fa-layer-group"></i> Perfiles</h3>
            <button class="perfil-btn active" onclick="cambiarPerfil('A')">Perfil A</button>
            <button class="perfil-btn" onclick="cambiarPerfil('B')">Perfil B</button>
            <button class="perfil-btn" onclick="cambiarPerfil('C')">Perfil C</button>
            <button class="perfil-btn" onclick="cambiarPerfil('D')">Perfil D</button>
            <button class="perfil-btn" onclick="cambiarPerfil('E')">Perfil E</button>
            <button class="perfil-btn" onclick="cambiarPerfil('F')">Perfil F</button>
            <button class="perfil-btn" onclick="cambiarPerfil('G')">Perfil G</button>
            <button class="perfil-btn" onclick="cambiarPerfil('H')">Perfil H</button>
        </div>

        <div class="main-content">
            <div id="contenido-principal">
                <div class="loading">
                    <div class="loading-spinner"></div>
                    <p>Cargando datos...</p>
                </div>
            </div>
        </div>
    </div>

    <div id="modalExplicacion" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <h2 id="modalTitulo">Referencia de la Pregunta</h2>
                <button class="close-btn" onclick="cerrarModal()">&times;</button>
            </div>
            <div class="modal-body">
                <div class="manual-location" id="manualLocation"></div>
                <h3><i class="fas fa-book"></i> Información del Manual</h3>
                <div id="localizacion"></div>
                <h3><i class="fas fa-lightbulb"></i> Detalles</h3>
                <div class="explicacion-text" id="explicacionText"></div>
            </div>
        </div>
    </div>

    <div class="footer">
        <p>&copy; 2026 Centro de Reeducación Vial. Programa INCOVIA - Sensibilización y Reeducación Vial.</p>
    </div>

    <script>
        let testData = null;
        let perfilActual = 'A';
        let testActual = 0;

        document.addEventListener('DOMContentLoaded', function() {
            cargarDatos();
        });

        function cargarDatos() {
            console.log('Cargando datos...');
            fetch('datos_tests.json')
                .then(r => r.json())
                .then(data => {
                    testData = data;
                    console.log('Datos cargados. Perfiles:', Object.keys(data));
                    renderizarContenido();
                })
                .catch(e => {
                    console.error('Error:', e);
                    document.getElementById('contenido-principal').innerHTML = 
                        `<div class="error-message">Error al cargar datos: ${e.message}</div>`;
                });
        }

        function cambiarPerfil(perfil) {
            document.querySelectorAll('.perfil-btn').forEach(b => b.classList.remove('active'));
            event.target.classList.add('active');
            perfilActual = perfil;
            testActual = 0;
            renderizarContenido();
        }

        function renderizarContenido() {
            if (!testData) return;
            const perfil = testData[perfilActual];
            if (!perfil) return;

            let html = `<div class="badge-perfil">📌 ${perfil.nombre}</div>`;
            let totalTests = perfil.tests.length;
            let totalPreguntas = perfil.tests.reduce((a, t) => a + (t.preguntas?.length || 0), 0);
            
            html += `<div class="stats">
                <div class="stat-card"><span class="number">${totalTests}</span><span class="label">Tests</span></div>
                <div class="stat-card"><span class="number">${totalPreguntas}</span><span class="label">Preguntas</span></div>
            </div>`;

            // Tabs
            if (totalTests > 0) {
                html += '<div class="test-tabs">';
                perfil.tests.forEach((t, i) => {
                    if (t.preguntas?.length > 0) {
                        html += `<button class="test-tab ${i===testActual?'active':''}" onclick="testActual=${i};renderizarContenido()">
                            Test ${t.numero || i+1}
                        </button>`;
                    }
                });
                html += '</div>';
            }

            const test = perfil.tests[testActual];
            if (!test?.preguntas?.length) {
                html += '<div class="error-message">Sin preguntas disponibles</div>';
                document.getElementById('contenido-principal').innerHTML = html;
                return;
            }

            const numTest = test.numero || testActual + 1;
            html += `<div class="test-header">
                <h2>Test ${numTest} - ${perfil.nombre}</h2>
                <div class="test-info"><i class="fas fa-list"></i> ${test.preguntas.length} Preguntas</div>
            </div>`;

            html += '<div class="preguntas-container">';
            test.preguntas.forEach((p, i) => {
                if (!p) return;
                let opciones = '';
                if (p.opciones?.length) {
                    p.opciones.forEach((o, j) => {
                        const txt = typeof o === 'string' ? o : o.texto;
                        const letra = typeof o === 'string' ? String.fromCharCode(97+j) : o.letra;
                        opciones += `<div class="opcion"><strong>${letra}</strong>) ${txt}</div>`;
                    });
                }
                html += `<div class="pregunta-card">
                    <div class="pregunta-texto">
                        <span class="pregunta-numero">${p.numero || i+1}</span>
                        <div>
                            <div>${p.texto}</div>
                            <div class="manual-ref"><i class="fas fa-bookmark"></i> ${p.manual}</div>
                        </div>
                    </div>
                    <div class="opciones">${opciones}</div>
                    <button class="btn-explicacion" onclick="mostrarExplicacion(${i}, '${perfilActual}')">
                        <i class="fas fa-lightbulb"></i> Ver Referencia
                    </button>
                </div>`;
            });
            html += '</div>';
            
            document.getElementById('contenido-principal').innerHTML = html;
            document.querySelector('.main-content').scrollTop = 0;
        }

        function mostrarExplicacion(index, perfil) {
            const pregunta = testData[perfil].tests[testActual].preguntas[index];
            if (!pregunta) return;

            document.getElementById('modalTitulo').textContent = `Pregunta ${pregunta.numero || index+1}`;
            document.getElementById('manualLocation').innerHTML = 
                `<strong><i class="fas fa-map-marker-alt"></i> ${pregunta.manual}</strong>`;
            document.getElementById('localizacion').innerHTML = `
                <p><strong>Pregunta:</strong> ${pregunta.texto}</p>
                <p><strong>Manual:</strong> ${pregunta.manual}</p>
            `;
            document.getElementById('explicacionText').innerHTML = `
                <p>Esta pregunta corresponde a los conocimientos especificados en:</p>
                <p><strong>${pregunta.manual}</strong></p>
                <p style="margin-top: 15px; color:#666; font-size:0.9em;">
                    Consulta la referencia del manual para obtener información detallada sobre este tema.
                </p>
            `;
            
            document.getElementById('modalExplicacion').style.display = 'block';
            document.body.style.overflow = 'hidden';
        }

        function cerrarModal() {
            document.getElementById('modalExplicacion').style.display = 'none';
            document.body.style.overflow = 'auto';
        }

        window.onclick = function(e) {
            const m = document.getElementById('modalExplicacion');
            if (e.target === m) cerrarModal();
        }
    </script>
</body>
</html>'''
    
    output = os.path.join(WORKSPACE, 'Dashboard_Completo.html')
    with open(output, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"✅ Dashboard final generado: {output}")

if __name__ == '__main__':
    generar_dashboard_final()
