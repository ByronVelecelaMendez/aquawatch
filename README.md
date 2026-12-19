# AquaWatch

**Motor funcional de monitoreo y alertas para piscinas camaroneras**

Proyecto integrador de la asignatura **Programación Funcional**, Unidad 5.
Universidad Estatal Península de Santa Elena (UPSE), Facultad de Sistemas y Telecomunicaciones.
Periodo académico 2026-2.

---

## Contenido

1. [Descripción](#descripción)
2. [Arquitectura](#arquitectura)
3. [Estructura del proyecto](#estructura-del-proyecto)
4. [Datos de entrada](#datos-de-entrada)
5. [Instalación](#instalación)
6. [Uso](#uso)
7. [Manejo de errores](#manejo-de-errores)
8. [Avance del proyecto](#avance-del-proyecto)
9. [Autor](#autor)

---

## Descripción

AquaWatch procesa lecturas de calidad del agua de varias piscinas camaroneras (temperatura, salinidad, pH y oxígeno disuelto), detecta valores fuera de rango y genera **alertas tempranas** y un **reporte resumen por piscina**.

En la provincia de Santa Elena, una caída de oxígeno disuelto durante la madrugada puede causar mortalidad masiva en pocas horas. Detectarla a tiempo protege la producción.

Los datos son simulados: un generador produce **50.000 lecturas** de 4 piscinas, con errores intencionales para probar el manejo funcional de fallos.

---

## Arquitectura

El sistema sigue el patrón **Functional Core / Imperative Shell**, basado en el enfoque de *Grokking Simplicity*:

| Categoría | Qué es | Dónde está |
|---|---|---|
| Datos | Estructuras inmutables (`@dataclass(frozen=True)`) | `src/core/tipos.py` |
| Cálculos | Funciones puras, sin I/O ni estado compartido | `src/core/` |
| Acciones | Efectos secundarios: archivos, consola, asyncio | `src/shell/` |

```mermaid
flowchart LR
    A[Archivos CSV] --> B[Ingesta asíncrona]
    subgraph CORE [Núcleo funcional]
        C[Parsear] --> D[Validar] --> E[Clasificar] --> F[Resumir] --> G[Formatear]
        C -. Err .-> X[Errores tipados]
        D -. Err .-> X
        X -. inválidas .-> F
    end
    B --> C
    G --> H[Consola: alertas]
    G --> I[Reporte por piscina]
```

---

## Estructura del proyecto

```
aquawatch/
├── src/
│   ├── core/                  # Núcleo funcional (puro, sin I/O)
│   │   ├── tipos.py           # Datos inmutables, Option, Result (Ok/Err), errores
│   │   ├── config.py          # Umbrales de calidad del agua
│   │   ├── parseo.py          # Texto -> Result[Lectura, Error]
│   │   ├── validacion.py      # Rechazo de valores físicamente imposibles
│   │   ├── reglas.py          # Closures y match/case para clasificar
│   │   ├── agregacion.py      # Resumen por piscina con reduce
│   │   ├── formato.py         # Alertas y reportes como texto
│   │   └── pipeline.py        # Composición lazy con generadores
│   ├── shell/                 # Capa imperativa (efectos secundarios)
│   │   ├── lectura.py         # Lectura asíncrona de archivos
│   │   ├── salida.py          # Consola y archivos de reporte
│   │   └── main.py            # Punto de entrada
│   └── utils/
│       └── decoradores.py     # @log_tiempo, @retry
├── data/
│   ├── muestra.csv            # 10 registros de ejemplo
│   └── generador.py           # Genera 50.000 lecturas simuladas
├── tests/
│   └── test_tipos.py          # Pruebas unitarias
├── docs/                      # Entregables en PDF
├── requirements.txt           # pytest, pytest-cov, hypothesis
├── .gitignore
└── README.md
```

---

## Datos de entrada

Archivo CSV con una lectura cada 5 minutos por piscina:

| Campo | Tipo | Unidad |
|---|---|---|
| `timestamp` | Fecha ISO 8601 | — |
| `sensor_id` | Texto | — |
| `piscina` | Texto | — |
| `temperatura` | Decimal | °C |
| `salinidad` | Decimal | ppt |
| `ph` | Decimal | — |
| `oxigeno` | Decimal | mg/L |

Ejemplo (`data/muestra.csv`):

```csv
timestamp,sensor_id,piscina,temperatura,salinidad,ph,oxigeno
2026-12-01T06:00:00,S01,P1,27.5,18.2,7.8,5.1
2026-12-01T06:15:00,S03,P3,27.2,17.5,7.9,2.6
2026-12-01T06:15:00,S01,P1,abc,18.5,7.7,4.7
```

Umbrales de referencia para camarón *L. vannamei* (configurables en `src/core/config.py`):

| Variable | Rango normal | Crítico |
|---|---|---|
| Temperatura (°C) | 26 – 32 | < 24 o > 33 |
| Salinidad (ppt) | 15 – 25 | < 5 o > 40 |
| pH | 7.0 – 8.5 | < 6.5 o > 9.0 |
| Oxígeno disuelto (mg/L) | > 4.0 | < 3.0 |

---

## Instalación

Requisito: **Python 3.10 o superior**.

```bash
git clone https://github.com/ByronVelecelaMendez/aquawatch.git
cd aquawatch
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux / macOS
pip install -r requirements.txt
```

---

## Uso

| Comando | Qué hace |
|---|---|
| `python -m data.generador` | Genera los 4 archivos CSV simulados (50.000 lecturas) |
| `python -m src.shell.main` | Ejecuta el sistema |
| `python -m pytest` | Ejecuta las pruebas |
| `python -m pytest --cov=src` | Ejecuta las pruebas y muestra el porcentaje de cobertura |

---

## Manejo de errores

El núcleo funcional no lanza excepciones: los fallos se devuelven como valores.

| Situación | Ejemplo | Modelo |
|---|---|---|
| Campo vacío | `salinidad=""` | `Option` → `None` |
| Valor no numérico | `temperatura="abc"` | `Result` → `ErrorParseo` |
| Columnas incorrectas | 5 columnas en vez de 7 | `Result` → `ErrorFormato` |
| Valor imposible | `oxigeno=-1.0` | `Result` → `ErrorFisico` |

---

## Avance del proyecto

- [x] **Entrega 1:** especificación, arquitectura funcional, tipos inmutables y repositorio
- [ ] **Entrega 2:** núcleo funcional (parseo, reglas, pipeline lazy, decoradores)
- [ ] **Entrega 3:** concurrencia con asyncio, pruebas funcionales y comparativa de rendimiento
- [ ] **Entrega 4:** memoria técnica final y reflexión crítica

---

## Autor

**Byron Andrés Velecela Méndez**
Carrera de Software, UPSE

Docente: Carlos Eduardo Muñoz Mendoza