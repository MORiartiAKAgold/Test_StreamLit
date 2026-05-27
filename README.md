# ✅ Lista de Tareas con Streamlit

Una pequeña aplicación de gestión de tareas construida con **Python + Streamlit**.

## 🚀 Características

- ➕ **Añadir tareas** con nombre y prioridad (Alta / Media / Baja)
- ✅ **Marcar tareas** como completadas o deshacer el estado
- 🗑️ **Eliminar tareas** individualmente
- 🧹 **Limpiar** todas las completadas de un golpe
- 📊 **Estadísticas** de tareas totales, completadas y pendientes
- 🔍 **Filtrar** por Todas / Pendientes / Completadas
- 💾 **Persistencia** automática en `tasks.json`
- 🎨 Diseño con colores por prioridad

## 🛠️ Instalación y uso

```bash
# 1. Clona el repositorio
git clone <url-del-repo>
cd <nombre-del-repo>

# 2. Instala las dependencias
pip install -r requirements.txt

# 3. Ejecuta la app
streamlit run app.py
```

La aplicación se abrirá automáticamente en `http://localhost:8501`.

## 📁 Estructura

```
.
├── app.py           # Código principal de la app
├── requirements.txt # Dependencias
├── tasks.json       # Tareas guardadas (generado automáticamente)
└── README.md
```
