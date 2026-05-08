#  Gastos Hormiga 

---

## 📁 Estructura del Proyecto

```
gastos_hormiga/
├── data/
│   ├── raw/                  # Datos originales (sucios)
│   │   ├── gastos.csv
│   │   └── categorias.csv
│   └── procesados/           # Datos limpios (generados por main.py)
│       ├── gastos_limpio.csv
│       └── categorias_limpio.csv
├── analisis.py               # Preguntas de análisis
├── carga.py                  # Carga de archivos CSV
├── limpieza.py               # Limpieza y preparación de datos
├── main.py                   # Script principal (pipeline completo)
├── merge.py                  # Combinación de DataFrames
├── persistencia.py           # Guardado de datos procesados
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Configuración del Entorno

### 1. Clonar el repositorio

```bash
git clone https://github.com/<tu-usuario>/gastos-hormiga.git
cd gastos-hormiga
```

### 2. Crear y activar el entorno virtual

```bash
# Crear el entorno virtual
python -m venv .venv

# Activar en Windows
.venv\Scripts\activate

# Activar en Mac/Linux
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## ▶️ Ejecutar el análisis

```bash
python main.py
```

Este comando ejecuta el pipeline completo:
1. **Carga** los CSVs crudos desde `data/raw/`
2. **Limpia** los datos (nulos, duplicados, montos inválidos, texto inconsistente)
3. **Guarda** los datos limpios en `data/procesados/`
4. **Combina** gastos con categorías (merge)
5. **Imprime** en consola las respuestas a las 3 preguntas de análisis

---

## 📊 Preguntas que responde `analisis.py`

| # | Pregunta | Técnica |
|---|----------|---------|
| 1 | ¿Cuál es el gasto que más se repite? | `value_counts()` — Frecuencia |
| 2 | ¿Cuánto se gastó en total por categoría? | `groupby + sum()` — Agregación |
| 3 | ¿Cuántos gastos se pagaron en efectivo? | Filtrado + `len()` — Conteo |

---

## 🧠 Conceptos clave

**¿Qué es un DataFrame?**
Un DataFrame es una estructura de datos tabular de dos dimensiones (filas y columnas) proporcionada por la librería Pandas. Es similar a una hoja de cálculo de Excel, pero manejada desde código Python, lo que permite automatizar transformaciones, filtrados y análisis de manera eficiente.

**¿Por qué usamos entornos virtuales?**
Un entorno virtual (`venv`) aísla las dependencias del proyecto del sistema operativo. Esto evita conflictos entre versiones de librerías de distintos proyectos y garantiza que cualquier persona que clone el repositorio pueda reproducir exactamente el mismo entorno con `pip install -r requirements.txt`.