# 🎓 Dashboard Recuperación de Puntos DGT

Plataforma interactiva para la preparación de exámenes de recuperación de puntos de la Dirección General de Tráfico (DGT) de España.

## 🎯 Características

- 📊 **1123 preguntas** completamente integradas
- 🗂️ **8 perfiles** (A-H) con tests estructurados
- 📚 **Referencias manuales** detalladas en cada pregunta
- 🎨 **Interfaz moderna y responsiva** (desktop/tablet/móvil)
- 💻 **Sin servidor necesario** - Funciona completamente en el navegador
- 🔍 **Modal de referencias** con información del manual
- ⚡ **Rápido y eficiente** - Carga todo localmente

## 📦 Estructura del Proyecto

```
dashboard-recuperacion-puntos/
├── Dashboard_Completo.html       # Dashboard principal interactivo
├── datos_tests.json               # Base de datos JSON con 1123 preguntas
├── extraer_preguntas.py          # Script de extracción automática
├── extraer_mejorado.py           # Extractor con debugging
├── servidor_dashboard.py         # Servidor development
├── test perfil A-H.md            # Archivos fuente con preguntas
├── Manual Vol1-3.md              # Manuales de referencia
├── README.md                      # Documentación completa
├── ACCESO_RAPIDO.txt             # Guía rápida
└── .gitignore                    # Configuración de Git
```

## 🚀 Inicio Rápido

### Opción 1: Usar Directamente (Recomendado)

1. Clona el repositorio:
```bash
git clone https://github.com/test-recuperacion-puntos/DGT-Tests-Dashboard.git
cd DGT-Tests-Dashboard
```

2. Abre el Dashboard:
```bash
# En Windows
start Dashboard_Completo.html

# En macOS
open Dashboard_Completo.html

# En Linux
xdg-open Dashboard_Completo.html
```

3. ¡Hecho! El Dashboard se abrirá en tu navegador

### Opción 2: Usar Servidor Local

```bash
python servidor_dashboard.py
```

Accede a: `http://localhost:8888`

## 📖 Cómo Usar

1. **Selecciona un Perfil**: A-H en la barra lateral
2. **Elige un Test**: Usa los tabs superiores
3. **Visualiza Preguntas**: Con 3 opciones cada una
4. **Consulta Referencias**: Haz clic en "Ver Referencia"
5. **Estudia**: Lee la información del manual

## 📊 Contenido

### Distribución de Tests

| Perfil | Tests | Preguntas |
|--------|-------|-----------|
| A | 5 | 143 |
| B | 4 | 120 |
| C | 5 | 145 |
| D | 5 | 150 |
| E | 5 | 150 |
| F | 5 | 150 |
| G | 4 | 120 |
| H | 5 | 145 |
| **Total** | **38** | **1123** |

### Manuales Incluidos

- **Manual Vol1**: Accidentes, Dinámica, Conducción, Aptitudes, Riesgo
- **Manual Vol2**: Velocidad, Alcohol, Drogas, Sueño, Fatiga, Estrés
- **Manual Vol3**: Seguridad Activa/Pasiva, Conducción Preventiva, Respuesta ante Accidentes

## 🛠️ Desarrollo

### Requisitos

- Python 3.8+
- Navegador moderno (Chrome, Firefox, Safari, Edge)
- Git

### Regenerar JSON desde Archivos MD

```bash
python extraer_mejorado.py
```

Esto actualizará `datos_tests.json` con los últimos cambios.

### Regenerar Dashboard

```bash
python generar_dashboard_final.py
```

## 📱 Compatibilidad

✅ **Dispositivos**: PC, Tablet, Móvil  
✅ **Navegadores**: Chrome, Firefox, Safari, Edge  
✅ **Sistemas**: Windows, macOS, Linux  

## 📝 Referencias

**Autor**: Natanael Manzano

**Metodología**: Según estudio de metodología más eficiente respecto a los exámenes reales de la DGT

**Centro**: Centro de Reeducación Vial

**Programa**: INCOVIA - Sensibilización y Reeducación Vial

## 📄 Licencia

Este proyecto está diseñado para propósitos educativos y de preparación para exámenes de recuperación de puntos de la DGT.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Haz un Fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📞 Soporte

Para reportar problemas o sugerencias, abre un [issue](../../issues) en GitHub.

## 🎊 Estado del Proyecto

- ✅ Versión 1.0 - Producción
- ✅ 1123 preguntas completamente integradas
- ✅ Interfaz responsive funcional
- ✅ Servidor development incluido
- 🔄 Próximas mejoras: búsqueda avanzada, modo examen, estadísticas

---

**¡Suerte preparándote para el examen de recuperación de puntos!** 🎓

Hecho con ❤️ para los conductores de España
