#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Servidor web simple para servir el Dashboard en puerto 8888
Presiona Ctrl+C para detener
"""

import http.server
import socketserver
import os
import webbrowser
from pathlib import Path

PORT = 8888
WORKSPACE = r"C:\Users\natan\Desktop\Test MD"

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Agregar headers para evitar cache y permitir CORS
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

    def log_message(self, format, *args):
        # Log personalizado
        print(f"[SERVER] {self.address_string()} - {format % args}")

def main():
    # Cambiar al directorio del workspace
    os.chdir(WORKSPACE)
    
    print("=" * 70)
    print("  🚀 SERVIDOR WEB - DASHBOARD RECUPERACIÓN DE PUNTOS")
    print("=" * 70)
    print()
    
    # Crear el servidor
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print(f"✅ Servidor iniciado en Puerto: {PORT}")
        print()
        print(f"📍 Dirección de acceso:")
        print(f"   → http://localhost:{PORT}")
        print(f"   → http://127.0.0.1:{PORT}")
        print()
        print(f"📂 Sirviendo archivos desde:")
        print(f"   {WORKSPACE}")
        print()
        print("📊 Archivos disponibles:")
        print(f"   • Dashboard_Completo.html")
        print(f"   • datos_tests.json")
        print(f"   • Otros archivos en la carpeta")
        print()
        print("⏹️  Para detener el servidor: Presiona Ctrl+C")
        print()
        print("=" * 70)
        print()
        
        # Intentar abrir el navegador automáticamente
        try:
            webbrowser.open(f'http://localhost:{PORT}/Dashboard_Completo.html')
            print(f"🌐 Abriendo navegador en: http://localhost:{PORT}/Dashboard_Completo.html")
            print()
        except:
            print(f"⚠️  No se pudo abrir el navegador automáticamente")
            print(f"   Abre manualmente: http://localhost:{PORT}/Dashboard_Completo.html")
            print()
        
        print("Servidor en ejecución... (presiona Ctrl+C para detener)")
        print()
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print()
            print()
            print("=" * 70)
            print("  ⏹️  SERVIDOR DETENIDO")
            print("=" * 70)
            print()
            httpd.shutdown()

if __name__ == '__main__':
    main()
