# 📚 Dashboard de Recuperación de Puntos - Documentación

## 🎯 Descripción General

Dashboard interactivo para la gestión y estudio de todos los tests de recuperación de puntos de la DGT. Compilación completa de **1123 preguntas** distribuidas en **76 tests** organizados por **8 perfiles** (A-H).

### Características Principales

- ✅ **1123 preguntas extraídas** de todos los archivos de tests
- ✅ **76 tests** completamente poblados con datos reales
- ✅ **8 perfiles** (A, B, C, D, E, F, G, H) disponibles
- ✅ **Referencias manuales integradas** en cada pregunta
- ✅ **Interfaz responsiva** - funciona en desktop y móvil
- ✅ **Modales interactivos** con explicaciones detalladas
- ✅ **Búsqueda rápida** entre tests
- ✅ **Exportable a JSON** para integración con otros sistemas

---

## 📂 Archivos del Proyecto

### Archivos Principales

| Archivo | Descripción |
|---------|-------------|
| **Dashboard_Completo.html** | Dashboard interactivo completo con todos los datos integrados |
| **datos_tests.json** | Base de datos JSON con todas las preguntas y tests |
| **extraer_preguntas.py** | Script Python para extraer y generar el Dashboard |
| **exportar_json.py** | Script para exportar datos a formato JSON |

### Archivos de Fuente

| Archivo | Contenido |
|---------|-----------|
| test perfil A.md | 143 preguntas en 10 tests |
| test perfil B.md | 120 preguntas en 8 tests |
| test perfil C.md | 145 preguntas en 10 tests |
| test perfil D.md | 150 preguntas en 10 tests |
| test perfil E.md | 150 preguntas en 10 tests |
| test perfil F.md | 150 preguntas en 10 tests |
| test perfil G.md | 120 preguntas en 8 tests |
| test perfil H.md | 145 preguntas en 10 tests |

---

## 🚀 Cómo Usar

### Opción 1: Usar el Dashboard Interactivo

1. **Abrir el Dashboard**
   ```
   Dashboard_Completo.html → Doble clic → Se abre en el navegador
   ```

2. **Navegar por Perfiles**
   - Selecciona un perfil (A-H) en la barra lateral izquierda

3. **Ver Tests**
   - Los tabs mostrarán todos los tests disponibles del perfil
   - Muestra estadísticas: cantidad de tests y preguntas totales

4. **Estudiar Preguntas**
   - Cada pregunta muestra:
     - Número de pregunta
     - Texto de la pregunta
     - Referencia al manual (ej: "Manual Vol1 pag141")
     - 3 opciones (a, b, c)

5. **Ver Explicaciones**
   - Haz clic en "Ver Explicación"
   - Se abrirá un modal con:
     - Localización exacta en el manual
     - Tema relacionado
     - Explicación detallada
     - Respuesta correcta

### Opción 2: Acceder a los Datos en JSON

```json
{
  "A": {
    "nombre": "Perfil A",
    "tests": [
      {
        "numero": 1,
        "preguntas": [
          {
            "numero": 1,
            "texto": "Para evitar el atropello a ciclistas...",
            "manual": "Manual Vol1 pag141",
            "opciones": [
              {"letra": "a", "texto": "opción a"},
              {"letra": "b", "texto": "opción b"},
              {"letra": "c", "texto": "opción c"}
            ]
          }
        ]
      }
    ]
  }
}
```

**Uso:**
- Importar el JSON en aplicaciones externas
- Integrar con sistemas de gestión de aprendizaje
- Crear exportaciones personalizadas
- Análisis de datos

---

## 📊 Estadísticas de Datos

### Extracción Realizada

```
✓ Perfiles extraídos: 8
✓ Total de tests: 76
✓ Total de preguntas: 1123
```

### Distribución por Perfil

| Perfil | Tests | Preguntas |
|--------|-------|-----------|
| A | 10 | 143 |
| B | 8 | 120 |
| C | 10 | 145 |
| D | 10 | 150 |
| E | 10 | 150 |
| F | 10 | 150 |
| G | 8 | 120 |
| H | 10 | 145 |
| **TOTAL** | **76** | **1123** |

---

## 🛠️ Scripts de Generación

### extraer_preguntas.py

Script principal que:
1. Lee todos los archivos MD de tests
2. Parsea las preguntas, opciones y referencias
3. Genera el Dashboard HTML completo
4. Integra todos los datos automáticamente

```bash
"c:/Users/natan/Desktop/Test MD/.venv-1/Scripts/python.exe" extraer_preguntas.py
```

**Output:**
- `Dashboard_Completo.html` - Dashboard interactivo

### exportar_json.py

Script que exporta los datos a formato JSON:

```bash
"c:/Users/natan/Desktop/Test MD/.venv-1/Scripts/python.exe" exportar_json.py
```

**Output:**
- `datos_tests.json` - Base de datos en JSON

---

## 📱 Características del Dashboard

### Interfaz de Usuario

- **Sidebar de Navegación**: Acceso rápido a los 8 perfiles
- **Tabs de Tests**: Cambio fácil entre tests del mismo perfil
- **Tarjetas de Preguntas**: Diseño limpio y legible
- **Indicadores Visuales**: 
  - Número de pregunta en círculo
  - Referencia manual destacada
  - Botón de explicación interactivo

### Modal de Explicación

Al hacer clic en "Ver Explicación":
- 📍 Localización exacta en el manual
- 📚 Tema relacionado
- 💡 Explicación detallada
- ✅ Respuesta correcta con opción completa

### Diseño Responsivo

- ✅ Desktop (versión completa)
- ✅ Tablet (ajuste de diseño)
- ✅ Móvil (sidebar horizontal, layout vertical)

### Colores y Tema

- Color principal: Púrpura (#667eea)
- Color secundario: Púrpura oscuro (#764ba2)
- Acciones: Verde (#28a745)
- Referencias: Amarillo (#fff3cd)

---

## 🔍 Cómo Actualizar los Datos

Si modificas los archivos MD de tests:

### Paso 1: Editar los archivos MD
```
test perfil X.md → Añadir/modificar preguntas
```

### Paso 2: Ejecutar el script de extracción
```bash
cd "c:\Users\natan\Desktop\Test MD"
python extraer_preguntas.py
```

### Paso 3: Abrir el nuevo Dashboard
```
Dashboard_Completo.html → Se abrirá con los cambios
```

---

## 📋 Estructura de Datos

### Formato de Pregunta en MD

```markdown
N. TEXTO DE PREGUNTA Manual Vol(x) pag(x)

a) Primera opción

b) Segunda opción

c) Tercera opción
```

### Parsing Automático

El script reconoce:
- Números de pregunta (1, 2, 3...)
- Divisores de tests ("test nº X")
- Referencias manuales ("Manual Vol1 pag141")
- Opciones (a), b), c))
- Saltos de línea y espacios

---

## 🎓 Créditos y Referencia

**Autor**: Natanael Manzano

**Metodología**: Según estudio de metodología más eficiente respecto a los exámenes reales de la DGT

**Programa**: INCOVIA - Sensibilización y Reeducación Vial

**Centro**: Centro de Reeducación Vial

---

## ⚙️ Requisitos Técnicos

### Para Usar el Dashboard
- Navegador web moderno (Chrome, Firefox, Safari, Edge)
- JavaScript habilitado
- Sin requisitos de servidor

### Para Ejecutar los Scripts
- Python 3.8+
- Acceso a archivos MD
- Permisos de escritura en la carpeta

---

## 🆘 Solución de Problemas

### El Dashboard no carga datos

**Solución:**
1. Verifica que estás abriendo `Dashboard_Completo.html` (no Dashboard_Tests.html)
2. Asegúrate de que el archivo está en la carpeta correcta
3. Abre la consola del navegador (F12) para ver errores

### Las preguntas no se muestran correctamente

**Solución:**
1. Regenera el Dashboard: `python extraer_preguntas.py`
2. Limpia el caché del navegador (Ctrl+Shift+Delete)
3. Abre el archivo nuevamente

### Error al ejecutar los scripts

**Solución:**
```bash
# Verifica el entorno Python
python --version

# Asegúrate de estar en la carpeta correcta
cd "c:\Users\natan\Desktop\Test MD"

# Ejecuta con la ruta completa
"c:/Users/natan/Desktop/Test MD/.venv-1/Scripts/python.exe" extraer_preguntas.py
```

---

## 📝 Próximas Mejoras

- [ ] Búsqueda y filtrado de preguntas
- [ ] Modo de examen temporizador
- [ ] Estadísticas de respuestas previas
- [ ] Exportación a PDF
- [ ] importación de explicaciones desde Manuales
- [ ] Sistema de marcadores personalizados
- [ ] Sincronización en la nube

---

## 📞 Soporte

Para reportar problemas o sugerencias:
1. Verifica los archivos fuente (test perfil X.md)
2. Regenera el Dashboard
3. Consulta este documento de referencia

---

**Última actualización**: 24 de Marzo de 2026
**Versión**: 1.0
**Estado**: Producción ✅
